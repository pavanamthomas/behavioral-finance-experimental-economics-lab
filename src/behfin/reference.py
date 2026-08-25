"""Flagship: the same 50-50 around 80 is coded differently under three R.

A trader bought at 100. Spot is 80. Gamble: 70 or 90 with equal
probability, versus locking 80. TK92 curvature, no probability
weighting (the stem in BF-E-01 holds λ and curvature; weighting
is the fourfold object, not this one).

    R1 = 100  (purchase)     all three outcomes are losses → convex v
    R2 = 80   (today's spot) mixed +10 / −10 versus 0
    R3 = 110  (a goal)       still a shortfall

Linear EU of *changes* is indifferent at every R. The ranking
flip is the curvature plus the kink, not 'people hate losses'
as a slogan that would also flip under linear v.
"""

from __future__ import annotations

from dataclasses import dataclass

from behfin.prospect import tk92_value

LOCK = 80.0
LOW = 70.0
HIGH = 90.0
R_PURCHASE = 100.0
R_SPOT = 80.0
R_GOAL = 110.0


@dataclass(frozen=True)
class ReferenceRow:
    name: str
    reference: float
    v_lock: float
    v_gamble: float

    @property
    def prefer_gamble(self) -> bool:
        return self.v_gamble > self.v_lock + 1e-12

    @property
    def gap(self) -> float:
        return self.v_gamble - self.v_lock


def evaluate_reference(reference: float, name: str = "") -> ReferenceRow:
    v_lock = tk92_value(LOCK - reference)
    v_gamble = 0.5 * tk92_value(LOW - reference) + 0.5 * tk92_value(HIGH - reference)
    return ReferenceRow(name=name, reference=reference, v_lock=v_lock, v_gamble=v_gamble)


def flagship_reference_table() -> list[ReferenceRow]:
    return [
        evaluate_reference(R_PURCHASE, "purchase R=100"),
        evaluate_reference(R_SPOT, "spot R=80"),
        evaluate_reference(R_GOAL, "goal R=110"),
    ]


def linear_change_gap(reference: float) -> float:
    """v(x)=x. EV of changes is 0 at every R for this 50-50 around 80."""
    lock = LOCK - reference
    gamble = 0.5 * (LOW - reference) + 0.5 * (HIGH - reference)
    return gamble - lock
