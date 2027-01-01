from dataclasses import dataclass


@dataclass(frozen=True)
class StrategyConfig:
    """Everything needed to reproduce a run."""
    name: str
    # Add the other fields, the checks and describe()


# --- Try it ---
config = StrategyConfig("Trend")
print(config)
