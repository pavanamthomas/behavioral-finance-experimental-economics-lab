"""Tversky–Kahneman 1992 value and probability weighting.

Defaults are the median estimates from TK92 Table 3 (α = β = 0.88,
λ = 2.25, δ = 0.65 on the Prelec-style one-parameter weighting used
in many textbooks). These are parameters of a constructed example,
not a re-estimation.
"""

from __future__ import annotations

ALPHA = 0.88
BETA = 0.88
LAMBDA = 2.25
DELTA = 0.65


def tk92_value(
    x: float,
    *,
    alpha: float = ALPHA,
    beta: float = BETA,
    lam: float = LAMBDA,
) -> float:
    if abs(x) < 1e-15:
        return 0.0
    if x > 0:
        return float(x**alpha)
    return float(-lam * ((-x) ** beta))


def tk92_weight(p: float, *, delta: float = DELTA) -> float:
    """In (0, 1). Endpoints are exact."""
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0
    num = p**delta
    den = (num + (1.0 - p) ** delta) ** (1.0 / delta)
    return float(num / den)


def prospect_value(
    outcomes: list[tuple[float, float]],
    *,
    reference: float = 0.0,
    weight: bool = True,
) -> float:
    """Sum_i π(p_i) v(x_i − R) for a simple discrete prospect.

    Independent weighting of each stated probability, not rank-dependent
    cumulative prospect theory. Enough to separate weighting from λ.
    """
    total = 0.0
    for x, p in outcomes:
        pi = tk92_weight(p) if weight else p
        total += pi * tk92_value(x - reference)
    return total
