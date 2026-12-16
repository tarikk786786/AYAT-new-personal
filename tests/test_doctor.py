"""Tests for AYAT foundation and doctor CLI."""

from ayat.__main__ import cmd_doctor, cmd_status, cmd_stop

def test_cmd_doctor():
    assert cmd_doctor() == 0

def test_cmd_status():
    assert cmd_status() == 0

def test_cmd_stop():
    assert cmd_stop() == 0
