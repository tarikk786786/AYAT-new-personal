"""Tests for AYAT foundation and doctor CLI."""

import pytest
from ayat.__main__ import cmd_doctor, cmd_start, cmd_status, cmd_stop

def test_cmd_doctor():
    assert cmd_doctor() == 0

def test_cmd_start():
    assert cmd_start() == 0

def test_cmd_status():
    assert cmd_status() == 0

def test_cmd_stop():
    assert cmd_stop() == 0
