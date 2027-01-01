from dataclasses import dataclass


@dataclass(frozen=True)
class Hypothesis:
    claim: str
    rejected_if: str


idea = Hypothesis(
    claim="A 20/50 trend filter improves risk-adjusted returns",
    rejected_if="out-of-sample Sharpe is below buy and hold",
)
print(idea.claim)
print(f"Rejected if: {idea.rejected_if}")
