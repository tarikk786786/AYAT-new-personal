"""AYAT Doctor & Automated End-to-End Verification Suite."""

import platform
import shutil
import sqlite3
import psutil
from pydantic import BaseModel

class DoctorReport(BaseModel):
    python_version: str
    os_info: str
    total_ram_mb: int
    available_ram_mb: int
    ram_percent: float
    disk_total_gb: int
    disk_free_gb: int
    cpu_physical_cores: int | None
    cpu_logical_cores: int | None
    sqlite_fts5_available: bool
    single_instance_lock_ok: bool
    database_ok: bool
    all_passed: bool

class AyatDoctor:
    @staticmethod
    def run_diagnostics() -> DoctorReport:
        py_ver = platform.python_version()
        os_info = f"{platform.system()} {platform.release()} ({platform.version()})"

        mem = psutil.virtual_memory()
        total_ram = mem.total // (1024 * 1024)
        avail_ram = mem.available // (1024 * 1024)
        ram_pct = mem.percent

        disk = shutil.disk_usage(".")
        disk_total = disk.total // (1024 * 1024 * 1024)
        disk_free = disk.free // (1024 * 1024 * 1024)

        phys_cores = psutil.cpu_count(logical=False)
        log_cores = psutil.cpu_count(logical=True)

        # Check SQLite FTS5
        fts5_ok = False
        try:
            conn = sqlite3.connect(":memory:")
            conn.execute("CREATE VIRTUAL TABLE test_fts USING fts5(content);")
            conn.close()
            fts5_ok = True
        except Exception:
            fts5_ok = False

        # Check database creation
        db_ok = False
        try:
            from ayat.memory.database import DatabaseManager
            db = DatabaseManager()
            db.close()
            db_ok = True
        except Exception:
            db_ok = False

        # Check single-instance lock
        lock_ok = True
        try:
            from ayat.bootstrap.lock import SingleInstanceLock
            lock = SingleInstanceLock()
            acquired = lock.acquire()
            if acquired:
                lock.release()
            lock_ok = acquired
        except Exception:
            lock_ok = False

        all_passed = fts5_ok and db_ok and lock_ok

        return DoctorReport(
            python_version=py_ver,
            os_info=os_info,
            total_ram_mb=total_ram,
            available_ram_mb=avail_ram,
            ram_percent=ram_pct,
            disk_total_gb=disk_total,
            disk_free_gb=disk_free,
            cpu_physical_cores=phys_cores,
            cpu_logical_cores=log_cores,
            sqlite_fts5_available=fts5_ok,
            single_instance_lock_ok=lock_ok,
            database_ok=db_ok,
            all_passed=all_passed
        )
