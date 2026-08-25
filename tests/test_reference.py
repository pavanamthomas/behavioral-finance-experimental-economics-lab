from __future__ import annotations

import pytest

from behfin.fourfold import small_p_gain_lottery, small_p_loss_lottery
from behfin.reference import (
    R_GOAL,
    R_PURCHASE,
    R_SPOT,
    flagship_reference_table,
    linear_change_gap,
)


def test_purchase_and_goal_prefer_gamble_spot_prefers_lock() -> None:
    rows = {r.reference: r for r in flagship_reference_table()}
    assert rows[R_PURCHASE].prefer_gamble
    assert rows[R_GOAL].prefer_gamble
    assert not rows[R_SPOT].prefer_gamble


def test_linear_eu_of_changes_is_indifferent_at_every_r() -> None:
    for r in (R_PURCHASE, R_SPOT, R_GOAL):
        assert abs(linear_change_gap(r)) < 1e-12


def test_gaps_are_the_recorded_flagship_magnitudes() -> None:
    rows = {r.reference: r for r in flagship_reference_table()}
    assert rows[R_PURCHASE].gap == pytest.approx(0.4377, abs=5e-4)
    assert rows[R_SPOT].gap == pytest.approx(-4.7411, abs=5e-4)
    assert rows[R_GOAL].gap == pytest.approx(0.2694, abs=5e-4)


def test_small_p_gain_lottery_is_weighting_not_lambda() -> None:
    with_w = small_p_gain_lottery(weight=True)
    without = small_p_gain_lottery(weight=False)
    assert with_w["gap"] > 0
    assert without["gap"] < 0
    assert with_w["v_lottery"] > 0 and with_w["v_sure"] > 0


def test_small_p_loss_is_insurance_under_weighting() -> None:
    row = small_p_loss_lottery(weight=True)
    assert row["gap"] < 0
