from dataclasses import dataclass


@dataclass(frozen=True)
class StrategyConfig:
    """Everything needed to reproduce a run."""
    name: str
    fast: int = 20
    slow: int = 50
    cost_bps: float = 5.0

    def __post_init__(self):
        if not 1 <= self.fast < self.slow:
            raise ValueError("windows must satisfy 1 <= fast < slow")
        if self.cost_bps < 0:
            raise ValueError("cost_bps cannot be negative")

    def describe(self):
        return f"{self.name}: long when SMA({self.fast}) > SMA({self.slow}), {self.cost_bps} bp costs"


# --- Try it ---
config = StrategyConfig("Trend")
print(config)
print(config.describe())
