"""Awareness and local situational intelligence collector for AYAT."""

from typing import List, Dict, Any
from pydantic import BaseModel

class AwarenessAlert(BaseModel):
    id: str
    title: str
    source: str
    region: str = "Odisha/Balasore"
    severity: str = "info"
    timestamp: str

class AwarenessCollector:
    def __init__(self):
        self._alerts: List[AwarenessAlert] = []

    def fetch_local_advisories(self) -> List[AwarenessAlert]:
        # Stub / local official feed collector for Odisha / Balasore weather & news
        return [
            AwarenessAlert(
                id="alert_01",
                title="Normal weather conditions across Balasore and Bhubaneswar",
                source="IMD / NDMA Sachet",
                timestamp="2026-12-16T08:00:00Z"
            )
        ]

class RecommendationEngine:
    @staticmethod
    def rank_alerts(alerts: List[AwarenessAlert], user_interests: List[str]) -> List[AwarenessAlert]:
        # Rank by relevance to interests and severity
        return sorted(alerts, key=lambda a: (a.severity == "high", a.timestamp), reverse=True)
