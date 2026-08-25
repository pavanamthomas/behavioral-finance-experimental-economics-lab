"""Shleifer–Vishny toy: performance-based capital can widen a gap.

Mispricing m. Arbitrageurs hold a correcting position. If the gap
widens before convergence, reported returns are negative and
outside capital leaves, forcing liquidation into the mispricing.
Not a live book. The identity is: a larger second-period gap plus
a redemption rule can make the *rational* second-period holding
smaller than the first, which is the opposite of 'identified
mispricing is money on the table'.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SVPath:
    mispricing_t0: float
    mispricing_t1: float
    capital_t0: float
    capital_t1: float
    holding_t0: float
    holding_t1: float


def performance_flow(capital: float, reported_return: float, sensitivity: float) -> float:
    """Linear redemption: AUM' = AUM * (1 + s * r), floored at 0."""
    nxt = capital * (1.0 + sensitivity * reported_return)
    return max(0.0, nxt)


def sv_widening_demo() -> SVPath:
    """Gap 1 → 2, mark-to-market on the correcting book is −50%.

    sensitivity=1 ⇒ half the AUM leaves. Position that can be held
    scales with AUM. Convergence still exists at t2; it is not
    reachable with the reduced book.
    """
    m0, m1 = 1.0, 2.0
    k0 = 10.0
    holding_t0 = k0
    # Mark-to-market on the correcting book while the gap doubles.
    reported = -0.5
    k1 = performance_flow(k0, reported, sensitivity=1.0)
    return SVPath(
        mispricing_t0=m0,
        mispricing_t1=m1,
        capital_t0=k0,
        capital_t1=k1,
        holding_t0=holding_t0,
        holding_t1=k1,
    )
