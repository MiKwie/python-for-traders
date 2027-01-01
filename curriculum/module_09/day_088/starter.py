from dataclasses import dataclass


@dataclass(frozen=True)
class RiskConfig:
    max_risk: float = 0.01
    # Add the other fields and the checks


print(RiskConfig())
