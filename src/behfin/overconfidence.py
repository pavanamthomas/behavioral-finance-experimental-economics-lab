"""Overconfidence as excess turnover that *hurts* net performance.

Lower risk aversion also raises turnover but does not, by itself,
predict worse mean net returns: it predicts a mean-variance move
along the frontier. Heterogeneous beliefs can generate trade
without a performance ranking. The Odean/Barber object used in
BF-E-03 is the joint implication: more trading and worse net.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Trader:
    turnover: float
    gross_mean: float
    cost_per_turnover: float

    @property
    def net_mean(self) -> float:
        return self.gross_mean - self.cost_per_turnover * self.turnover


def overconfidence_pair() -> tuple[Trader, Trader]:
    """Same gross mean. High-turnover book pays more costs."""
    calm = Trader(turnover=0.5, gross_mean=0.08, cost_per_turnover=0.02)
    busy = Trader(turnover=4.0, gross_mean=0.08, cost_per_turnover=0.02)
    return calm, busy
