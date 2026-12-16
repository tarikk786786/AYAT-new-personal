"""Tests for Milestone M08 Devices and Media."""

import pytest
from ayat.environment.devices import DeviceRegistry, DeviceDescriptor
from ayat.entertainment.media import MediaController

def test_device_registry():
    registry = DeviceRegistry()
    desc = DeviceDescriptor(id="tv_01", name="Haier 55 Android TV", device_type="tv")
    registry.register_device(desc)
    assert registry.get_device("tv_01") is not None
    assert len(registry.list_devices()) == 1

def test_media_controller():
    mc = MediaController()
    channels = mc.list_channels()
    assert len(channels) > 0
    assert channels[0].is_free_legal is True
