"""SQLite database manager with WAL mode, foreign keys, and schema migrations for AYAT."""

import sqlite3
from pathlib import Path
import os

def get_db_path() -> Path:
    # Use %LOCALAPPDATA%/AYAT or fallback to local directory for tests
    appdata = os.environ.get("LOCALAPPDATA")
    if appdata:
        base = Path(appdata) / "AYAT"
    else:
        base = Path.home() / ".ayat"
    base.mkdir(parents=True, exist_ok=True)
    return base / "ayat.db"

class DatabaseManager:
    def __init__(self, db_path: Path | str | None = None):
        self.db_path = Path(db_path) if db_path else get_db_path()
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db_path), timeout=30.0)
        self.conn.row_factory = sqlite3.Row
        # Enable WAL mode and foreign keys
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA foreign_keys=ON;")
        self.init_schema()

    def init_schema(self):
        with self.conn:
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS schema_migrations (
                    version INTEGER PRIMARY KEY,
                    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS approvals (
                    id TEXT PRIMARY KEY,
                    action_type TEXT NOT NULL,
                    parameter_hash TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    expires_at TIMESTAMP
                );
            """)
        self.apply_migrations()

    def apply_migrations(self):
        # Base version 1 migration completed via init_schema
        with self.conn:
            cursor = self.conn.execute("SELECT MAX(version) FROM schema_migrations;")
            row = cursor.fetchone()
            current_version = row[0] if row and row[0] is not None else 0
            if current_version < 1:
                self.conn.execute("INSERT OR IGNORE INTO schema_migrations (version) VALUES (1);")

    def close(self):
        if self.conn:
            self.conn.close()
