"""Legal free TV and media controller for AYAT."""

from typing import List
from pydantic import BaseModel

class MediaChannel(BaseModel):
    id: str
    name: str
    category: str
    stream_url: str
    is_free_legal: bool = True

class MediaController:
    def __init__(self):
        self._channels: List[MediaChannel] = [
            MediaChannel(
                id="ch_01",
                name="Prasar Bharati WAVES Live",
                category="news_live",
                stream_url="https://example.com/waves"
            )
        ]

    def list_channels(self) -> List[MediaChannel]:
        return [c for c in self._channels if c.is_free_legal]
