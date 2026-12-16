"""Smart home device registry and IoT environment control for AYAT."""

from typing import Dict, List, Any
from pydantic import BaseModel

class DeviceDescriptor(BaseModel):
    id: str
    name: str
    device_type: str
    room: str = "living_room"
    state: Dict[str, Any] = {}

class DeviceRegistry:
    def __init__(self):
        self._devices: Dict[str, DeviceDescriptor] = {}

    def register_device(self, device: DeviceDescriptor):
        self._devices[device.id] = device

    def get_device(self, device_id: str) -> DeviceDescriptor | None:
        return self._devices.get(device_id)

    def list_devices(self) -> List[DeviceDescriptor]:
        return list(self._devices.values())
