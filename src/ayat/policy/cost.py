"""Strict zero-additional-cost policy enforcement for AYAT."""

from pydantic import BaseModel

class CostPolicy(BaseModel):
    allow_paid_models: bool = False
    allow_paid_apis: bool = False
    allow_paid_plugins: bool = False
    allow_cloud_spend: bool = False
    block_unknown_cost: bool = True
    max_daily_spend_inr: float = 0.0

    def evaluate_cost(self, estimated_cost_inr: float, is_known_free: bool) -> bool:
        if estimated_cost_inr > 0.0:
            if not self.allow_cloud_spend and not self.allow_paid_models:
                return False
        if not is_known_free and self.block_unknown_cost:
            return False
        if estimated_cost_inr > self.max_daily_spend_inr:
            return False
        return True
