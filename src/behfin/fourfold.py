"""Fourfold pattern versus λ as a slogan.

Small-p gains: overweighting can make a lottery beat a matched-EV
sure amount even though λ never enters a pure-gain prospect.
Switch weighting off and the same lottery loses. That is the
object of BF-H-01: the fourfold pattern is not 'loss aversion'.
"""

from __future__ import annotations

from behfin.prospect import prospect_value, tk92_value, tk92_weight

# 1% chance of 5000 versus sure 50 (matched EV).
LOTTERY_PRIZE = 5000.0
SURE_GAIN = 50.0
SMALL_P = 0.01


def small_p_gain_lottery(*, weight: bool) -> dict[str, float]:
    v_lot = prospect_value([(LOTTERY_PRIZE, SMALL_P), (0.0, 1.0 - SMALL_P)], weight=weight)
    v_sure = tk92_value(SURE_GAIN)
    return {
        "v_lottery": v_lot,
        "v_sure": v_sure,
        "gap": v_lot - v_sure,
        "pi": tk92_weight(SMALL_P) if weight else SMALL_P,
    }


def small_p_loss_lottery(*, weight: bool) -> dict[str, float]:
    """1% of −5000 versus sure −50. Fourfold: insurance (risk aversion)."""
    v_lot = prospect_value([(-LOTTERY_PRIZE, SMALL_P), (0.0, 1.0 - SMALL_P)], weight=weight)
    v_sure = tk92_value(-SURE_GAIN)
    return {
        "v_lottery": v_lot,
        "v_sure": v_sure,
        "gap": v_lot - v_sure,
        "pi": tk92_weight(SMALL_P) if weight else SMALL_P,
    }
