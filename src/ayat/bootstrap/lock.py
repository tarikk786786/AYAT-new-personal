"""Single instance process lock for AYAT."""

import os
import sys
from pathlib import Path
import psutil

def get_lock_path() -> Path:
    appdata = os.environ.get("LOCALAPPDATA")
    if appdata:
        base = Path(appdata) / "AYAT"
    else:
        base = Path.home() / ".ayat"
    base.mkdir(parents=True, exist_ok=True)
    return base / "ayat.lock"

class SingleInstanceLock:
    def __init__(self, lock_path: Path | str | None = None):
        self.lock_path = Path(lock_path) if lock_path else get_lock_path()
        self.locked = False

    def acquire(self) -> bool:
        if self.lock_path.exists():
            try:
                pid_str = self.lock_path.read_text(encoding="utf-8").strip()
                pid = int(pid_str)
                # Check if process is still running
                if psutil.pid_exists(pid):
                    proc = psutil.Process(pid)
                    if "python" in proc.name().lower() or "ayat" in proc.name().lower():
                        return False
            except (ValueError, psutil.NoSuchProcess):
                pass
            # Stale lock file, remove it
            try:
                self.lock_path.unlink()
            except OSError:
                pass

        try:
            self.lock_path.write_text(str(os.getpid()), encoding="utf-8")
            self.locked = True
            return True
        except OSError:
            return False

    def release(self):
        if self.locked and self.lock_path.exists():
            try:
                self.lock_path.unlink()
            except OSError:
                pass
            self.locked = False
