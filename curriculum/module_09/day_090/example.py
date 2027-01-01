import logging
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO, format="%(levelname)-8s %(message)s", force=True)


class RiskError(Exception):
    pass


@dataclass(frozen=True)
class Limits:
    max_order: float = 20_000
    max_daily_loss: float = 1_000


class RiskGate:
    def __init__(self, limits: Limits):
        self.limits = limits
        self.daily_pnl = 0.0

    def record(self, pnl: float) -> None:
        self.daily_pnl += pnl

    def check(self, value: float) -> None:
        if self.daily_pnl <= -self.limits.max_daily_loss:
            raise RiskError("daily loss limit reached")
        if value > self.limits.max_order:
            raise RiskError(f"order value {value:,.0f} too large")


gate = RiskGate(Limits())
for value, pnl in [(15_000, -400), (25_000, 0), (10_000, -700), (5_000, 0)]:
    try:
        gate.check(value)
        logging.info("order %s accepted", value)
        gate.record(pnl)
    except RiskError as error:
        logging.warning("order %s rejected: %s", value, error)
