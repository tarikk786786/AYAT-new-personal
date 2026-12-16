"""Universal skill and capability registry for AYAT."""

from typing import Dict, Callable, Any
from pydantic import BaseModel

class CapabilityDescriptor(BaseModel):
    id: str
    version: str
    description: str
    risk_level: int = 0
    is_safe: bool = True

class CapabilityRegistry:
    def __init__(self):
        self._capabilities: Dict[str, CapabilityDescriptor] = {}
        self._handlers: Dict[str, Callable[..., Any]] = {}

    def register(self, descriptor: CapabilityDescriptor, handler: Callable[..., Any]):
        self._capabilities[descriptor.id] = descriptor
        self._handlers[descriptor.id] = handler

    def execute(self, cap_id: str, *args, **kwargs) -> Any:
        if cap_id not in self._handlers:
            raise KeyError(f"Capability {cap_id} not found.")
        return self._handlers[cap_id](*args, **kwargs)
