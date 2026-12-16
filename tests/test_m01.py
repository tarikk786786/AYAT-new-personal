"""Tests for Milestone M01: Survival, security, and recovery."""

import tempfile
from pathlib import Path
import pytest

from ayat.memory.database import DatabaseManager
from ayat.bootstrap.lock import SingleInstanceLock
from ayat.policy.cost import CostPolicy
from ayat.policy.permissions import PermissionAuthority, RiskLevel
from ayat.recovery.watchdog import Watchdog

def test_database_manager():
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = Path(tmpdir) / "test.db"
        db = DatabaseManager(db_path=db_path)

        # Verify schema
        cursor = db.conn.execute("SELECT version FROM schema_migrations;")
        row = cursor.fetchone()
        assert row[0] == 1

        db.close()
        assert db_path.exists()

def test_single_instance_lock():
    with tempfile.TemporaryDirectory() as tmpdir:
        lock_path = Path(tmpdir) / "ayat.lock"
        lock1 = SingleInstanceLock(lock_path=lock_path)
        assert lock1.acquire() is True
        assert lock1.locked is True

        # Second lock attempt should fail because lock1 holds it and current process is alive
        lock2 = SingleInstanceLock(lock_path=lock_path)
        assert lock2.acquire() is False

        lock1.release()
        assert lock1.locked is False

        # Now lock2 should succeed
        assert lock2.acquire() is True
        lock2.release()

def test_cost_policy():
    policy = CostPolicy() # default zero cost policy
    # Free known model with 0 cost should be allowed
    assert policy.evaluate_cost(0.0, is_known_free=True) is True
    # Unknown cost should be blocked by default
    assert policy.evaluate_cost(0.0, is_known_free=False) is False
    # Paid model when allow_paid_models=False should be blocked
    assert policy.evaluate_cost(10.0, is_known_free=True) is False

def test_permission_authority():
    auth = PermissionAuthority()
    # L0 and L1 allowed without explicit approval
    assert auth.authorize(RiskLevel.L0_READ_ONLY) is True
    assert auth.authorize(RiskLevel.L1_REVERSIBLE_LOCAL) is True
    # L2 and L3 require explicit approval
    assert auth.authorize(RiskLevel.L2_EXTERNAL_COMMUNICATION, has_explicit_approval=False) is False
    assert auth.authorize(RiskLevel.L2_EXTERNAL_COMMUNICATION, has_explicit_approval=True) is True
    assert auth.authorize(RiskLevel.L3_DESTRUCTIVE_HIGH_RISK, has_explicit_approval=False) is False
    assert auth.authorize(RiskLevel.L3_DESTRUCTIVE_HIGH_RISK, has_explicit_approval=True) is True

def test_watchdog():
    dog = Watchdog(memory_limit_mb=10000.0, cpu_limit_percent=100.0)
    status = dog.check_health()
    assert status.healthy is True
    assert status.memory_mb > 0
