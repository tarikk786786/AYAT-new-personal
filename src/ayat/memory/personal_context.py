"""Personal context and lifelong memory service with provenance for AYAT."""

from typing import Dict, Any, List
from pydantic import BaseModel

class ContextFact(BaseModel):
    key: str
    value: Any
    category: str
    source: str
    confidence: float = 1.0
    sensitivity: str = "private"

class PersonalContextService:
    def __init__(self):
        self._facts: Dict[str, ContextFact] = {}

    def set_fact(self, key: str, value: Any, category: str = "general", source: str = "user"):
        self._facts[key] = ContextFact(
            key=key,
            value=value,
            category=category,
            source=source
        )

    def get_fact(self, key: str) -> Any:
        fact = self._facts.get(key)
        return fact.value if fact else None

    def list_facts(self) -> List[ContextFact]:
        return list(self._facts.values())
