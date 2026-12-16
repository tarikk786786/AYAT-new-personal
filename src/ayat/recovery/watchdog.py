"""Independent watchdog and recovery supervisor for AYAT."""

import time
import psutil
from pydantic import BaseModel

class WatchdogStatus(BaseModel):
    healthy: bool
    cpu_percent: float
    memory_mb: float
    active_threads: int

class Watchdog:
    def __init__(self, memory_limit_mb: float = 1024.0, cpu_limit_percent: float = 90.0):
        self.memory_limit_mb = memory_limit_mb
        self.cpu_limit_percent = cpu_limit_percent
        self.process = psutil.Process()

    def check_health(self) -> WatchdogStatus:
        try:
            mem_info = self.process.memory_info()
            mem_mb = mem_info.rss / (1024 * 1024)
            cpu_pct = self.process.cpu_percent(interval=0.1)
            threads = self.process.num_threads()

            healthy = mem_mb <= self.memory_limit_mb and cpu_pct <= self.cpu_limit_percent
            return WatchdogStatus(
                healthy=healthy,
                cpu_percent=cpu_pct,
                memory_mb=mem_mb,
                active_threads=threads
            )
        except Exception:
            return WatchdogStatus(healthy=False, cpu_percent=0.0, memory_mb=0.0, active_threads=0)
