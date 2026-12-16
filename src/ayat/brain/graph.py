"""Unified turn graph orchestrator (OODA / turn cycle) for AYAT."""

from typing import TypedDict, List
from ayat.models.gateway import ModelGateway, ModelRequest

class TurnState(TypedDict):
    turn_id: str
    user_prompt: str
    intent: str
    context_retrieved: List[str]
    plan: List[str]
    tool_proposals: List[str]
    approval_granted: bool
    execution_result: str
    response: str
    is_offline: bool

class TurnOrchestrator:
    def __init__(self, gateway: ModelGateway | None = None):
        self.gateway = gateway or ModelGateway()

    def process_turn(self, turn_id: str, prompt: str) -> TurnState:
        # Step 1: Observe & Ingest
        state: TurnState = {
            "turn_id": turn_id,
            "user_prompt": prompt,
            "intent": "general_inquiry",
            "context_retrieved": [],
            "plan": ["analyze_prompt", "generate_response"],
            "tool_proposals": [],
            "approval_granted": True,
            "execution_result": "success",
            "response": "",
            "is_offline": False
        }

        # Step 2: Route & Generate via ModelGateway
        model_req = ModelRequest(prompt=prompt)
        res = self.gateway.generate(model_req)
        state["response"] = res.content
        state["is_offline"] = res.is_fallback

        return state
