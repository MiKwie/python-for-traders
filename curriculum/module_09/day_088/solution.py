from dataclasses import dataclass


@dataclass(frozen=True)
class RiskConfig:
    max_risk: float = 0.01
    max_positions: int = 5
    stop_atr: float = 2.0

    def __post_init__(self):
        if not 0 < self.max_risk <= 0.05:
            raise ValueError("max_risk must be above 0 and at most 0.05")
        if self.max_positions < 1:
            raise ValueError("max_positions must be at least 1")


print(RiskConfig())
