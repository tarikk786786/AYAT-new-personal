"""Permission and trust authority for AYAT actions."""

from enum import IntEnum
from pydantic import BaseModel

class RiskLevel(IntEnum):
    L0_READ_ONLY = 0
    L1_REVERSIBLE_LOCAL = 1
    L2_EXTERNAL_COMMUNICATION = 2
    L3_DESTRUCTIVE_HIGH_RISK = 3

class PermissionAuthority(BaseModel):
    def authorize(self, risk_level: RiskLevel, has_explicit_approval: bool = False) -> bool:
        if risk_level <= RiskLevel.L1_REVERSIBLE_LOCAL:
            return True
        if risk_level == RiskLevel.L2_EXTERNAL_COMMUNICATION:
            return has_explicit_approval
        if risk_level >= RiskLevel.L3_DESTRUCTIVE_HIGH_RISK:
            return has_explicit_approval
        return False
