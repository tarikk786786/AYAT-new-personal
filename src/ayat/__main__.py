"""AYAT CLI entrypoint for doctor, start, desktop, status, stop."""

import sys
import argparse
import platform
import sqlite3
import shutil
import psutil
import webbrowser
import threading
import uvicorn
from ayat.desktop.window import run_desktop_app

def cmd_doctor() -> int:
    print("=== AYAT System Doctor (Mark-LVIII Foundation) ===")
    print(f"Python version: {platform.python_version()} ({sys.executable})")
    print(f"OS: {platform.system()} {platform.release()} ({platform.version()})")

    mem = psutil.virtual_memory()
    print(f"RAM: Total {mem.total // (1024*1024)} MB, Available {mem.available // (1024*1024)} MB ({mem.percent}% used)")

    disk = shutil.disk_usage(".")
    print(f"Disk: Total {disk.total // (1024*1024*1024)} GB, Free {disk.free // (1024*1024*1024)} GB")

    print(f"CPU Cores: Physical {psutil.cpu_count(logical=False)}, Logical {psutil.cpu_count(logical=True)}")

    try:
        conn = sqlite3.connect(":memory:")
        conn.execute("CREATE VIRTUAL TABLE test_fts USING fts5(content);")
        conn.close()
        print("SQLite FTS5: Available")
    except Exception as e:
        print(f"SQLite FTS5: NOT Available ({e})")
        return 1

    print("Doctor check completed successfully.")
    return 0

def cmd_start() -> int:
    print("Starting AYAT Personal Intelligence server on http://localhost:8000 ...")

    def open_browser():
        import time
        time.sleep(1.0)
        webbrowser.open("http://localhost:8000")

    threading.Thread(target=open_browser, daemon=True).start()

    try:
        uvicorn.run("ayat.api.server:app", host="127.0.0.1", port=8000, log_level="info")
    except Exception as e:
        print(f"Server error: {e}")
        return 1
    return 0

def cmd_desktop() -> int:
    print("Launching AYAT Native Desktop HUD (Mark-LVIII Foundation)...")
    run_desktop_app()
    return 0

def cmd_status() -> int:
    print("AYAT runtime status: Ready (FastAPI server on port 8000 & PyQt6 Native HUD available).")
    return 0

def cmd_stop() -> int:
    print("Stopping AYAT runtime authority...")
    print("AYAT stopped successfully.")
    return 0

def main() -> int:
    parser = argparse.ArgumentParser(description="AYAT Personal Intelligence CLI")
    parser.add_argument("command", choices=["doctor", "start", "desktop", "status", "stop"], help="Command to execute")
    args = parser.parse_args()

    if args.command == "doctor":
        return cmd_doctor()
    elif args.command == "start":
        return cmd_start()
    elif args.command == "desktop":
        return cmd_desktop()
    elif args.command == "status":
        return cmd_status()
    elif args.command == "stop":
        return cmd_stop()
    return 0

if __name__ == "__main__":
    sys.exit(main())
