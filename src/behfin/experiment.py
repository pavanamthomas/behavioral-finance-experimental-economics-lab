"""Experimental threats as arithmetic, not a field trial.

Multiple testing: ten independent true-null secondaries, uncorrected
5% tests, probability of at least one star.
Attrition: treatment-correlated dropout that selects the remaining
mean. Demand is a different object (the choice itself is the
measure); a failed first stage is a different object again.
"""

from __future__ import annotations

from dataclasses import dataclass


def at_least_one_false_rejection(n_tests: int, alpha: float) -> float:
    return 1.0 - (1.0 - alpha) ** n_tests


def bonferroni_alpha(n_tests: int, family_alpha: float) -> float:
    return family_alpha / n_tests


@dataclass(frozen=True)
class Attrition:
    n0_treat: int
    n0_ctrl: int
    remain_treat: int
    remain_ctrl: int
    y_remain_treat: float
    y_remain_ctrl: float
    y_drop_treat: float
    y_drop_ctrl: float


def observed_diff(a: Attrition) -> float:
    return a.y_remain_treat - a.y_remain_ctrl


def would_have_been_diff(a: Attrition) -> float:
    """Population means if dropouts were observed, using group sizes."""
    def mix(n_rem, y_rem, n0, y_drop) -> float:
        n_drop = n0 - n_rem
        return (n_rem * y_rem + n_drop * y_drop) / n0

    mu_t = mix(a.remain_treat, a.y_remain_treat, a.n0_treat, a.y_drop_treat)
    mu_c = mix(a.remain_ctrl, a.y_remain_ctrl, a.n0_ctrl, a.y_drop_ctrl)
    return mu_t - mu_c


def attrition_demo() -> Attrition:
    """True ITT zero. Treated dropouts are the low outcomes.

    Remaining treated look +1.0 versus control. The full-sample
    difference is 0.
    """
    return Attrition(
        n0_treat=100,
        n0_ctrl=100,
        remain_treat=60,
        remain_ctrl=90,
        y_remain_treat=2.0,
        y_remain_ctrl=1.0,
        y_drop_treat=-0.5,
        y_drop_ctrl=1.0,
    )
