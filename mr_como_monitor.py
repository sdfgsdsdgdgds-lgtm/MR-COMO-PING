#!/usr/bin/env python3
"""
MR COMO – STABIL SYSTEM MONITOR
CPU • RAM • Disk • Network • Ping
"""

import os
import time
import shutil
import platform
import subprocess
from datetime import datetime

import psutil

REFRESH = 1.0
PING_HOST = "8.8.8.8"
TITLE = "MR COMO"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def bytes_fmt(n):
    for u in ["B", "KB", "MB", "GB", "TB"]:
        if n < 1024:
            return f"{n:.1f} {u}"
        n /= 1024
    return f"{n:.1f} PB"


def bar(percent, width=25):
    percent = max(0, min(100, percent))
    fill = int(width * percent / 100)
    return "█" * fill + "-" * (width - fill)


def get_ping(host):
    try:
        if os.name == "nt":
            cmd = ["ping", "-n", "1", "-w", "1000", host]
        else:
            cmd = ["ping", "-c", "1", "-W", "1", host]

        r = subprocess.run(cmd, capture_output=True, text=True)
        out = r.stdout + r.stderr

        for p in out.split():
            if "ms" in p:
                return p
        return "timeout"
    except Exception:
        return "error"


def main():
    while True:
        clear()
        width = shutil.get_terminal_size((100, 20)).columns

        print("=" * width)
        print(TITLE.center(width))
        print(datetime.now().strftime("%Y-%m-%d %H:%M:%S").center(width))
        print("=" * width)

        u = platform.uname()
        print(f"System: {u.system} {u.release}")

        cpu = psutil.cpu_percent(interval=0.2)
        print(f"CPU : {cpu:5.1f}% |{bar(cpu)}|")

        mem = psutil.virtual_memory()
        print(f"RAM : {mem.percent:5.1f}% |{bar(mem.percent)}| "
              f"{bytes_fmt(mem.used)} / {bytes_fmt(mem.total)}")

        disk = psutil.disk_usage(os.getcwd())
        print(f"Disk: {disk.percent:5.1f}% |{bar(disk.percent)}| "
              f"{bytes_fmt(disk.used)} / {bytes_fmt(disk.total)}")

        net = psutil.net_io_counters()
        print(f"Net : RX {bytes_fmt(net.bytes_recv)} | TX {bytes_fmt(net.bytes_sent)}")

        print(f"Ping {PING_HOST}: {get_ping(PING_HOST)}")

        print("=" * width)
        time.sleep(REFRESH)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        clear()
        print("MR COMO stängdes snyggt 😎")
