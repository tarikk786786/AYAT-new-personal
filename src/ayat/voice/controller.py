"""Real-time voice controller and state machine for AYAT."""

from enum import Enum
from pydantic import BaseModel

class VoiceState(str, Enum):
    IDLE = "IDLE"
    LISTENING = "LISTENING"
    TRANSCRIBING = "TRANSCRIBING"
    THINKING = "THINKING"
    SPEAKING = "SPEAKING"
    INTERRUPTING = "INTERRUPTING"
    MUTED = "MUTED"
    ERROR = "ERROR"

class VoiceController(BaseModel):
    state: VoiceState = VoiceState.IDLE
    current_generation_id: str = "gen_0"
    push_to_talk: bool = False

    def transition(self, new_state: VoiceState):
        self.state = new_state

    def interrupt(self):
        if self.state == VoiceState.SPEAKING:
            self.state = VoiceState.INTERRUPTING
            # Stop playback & clear buffers
            self.state = VoiceState.LISTENING
