from __future__ import annotations

import pytest

from behfin.disposition import disposition_gap, odean_demo, pgr, plr
from behfin.limits import sv_widening_demo
from behfin.overconfidence import overconfidence_pair


def test_disposition_is_pgr_minus_plr_not_a_return() -> None:
    book = odean_demo()
    assert pgr(book) == 0.30
    assert plr(book) == 0.10
    assert disposition_gap(book) == pytest.approx(0.20)
    # Tax-loss harvesting predicts PLR > PGR.
    assert disposition_gap(book) > 0
    # Informed-selling story: sold winners should underperform held losers.
    assert book.sold_winner_next > book.held_loser_next


def test_sv_redemption_cuts_the_correcting_book() -> None:
    path = sv_widening_demo()
    assert path.mispricing_t1 > path.mispricing_t0
    assert path.capital_t1 == 5.0
    assert path.holding_t1 < path.holding_t0


def test_overconfident_turnover_hurts_net_not_just_variance() -> None:
    calm, busy = overconfidence_pair()
    assert busy.turnover > calm.turnover
    assert busy.gross_mean == calm.gross_mean
    assert busy.net_mean < calm.net_mean
