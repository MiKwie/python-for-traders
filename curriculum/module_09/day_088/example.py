import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class BacktestConfig:
    symbol: str
    fast: int = 20
    slow: int = 50
    cost_bps: float = 5.0

    def __post_init__(self):
        if self.fast >= self.slow:
            raise ValueError("fast must be smaller than slow")


config = BacktestConfig("AAPL", slow=100)
print(config)

with open("config.json", "w") as file:
    json.dump(asdict(config), file, indent=2)

with open("config.json") as file:
    loaded = BacktestConfig(**json.load(file))
print(f"Identical after loading: {loaded == config}")

try:
    BacktestConfig("AAPL", fast=60)
except ValueError as error:
    print(f"Rejected: {error}")
