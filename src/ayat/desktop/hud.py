"""Native desktop HUD and state management for AYAT."""

from pydantic import BaseModel

class HUDState(BaseModel):
    title: str = "AYAT Personal Intelligence"
    theme: str = "deep-emerald-gold"
    avatar_expression: str = "calm"
    fps: int = 60
    audio_amplitude: float = 0.0

class DesktopHUDController:
    def __init__(self):
        self.state = HUDState()

    def update_expression(self, expression: str):
        self.state.avatar_expression = expression

    def update_amplitude(self, amp: float):
        self.state.audio_amplitude = amp
