"""Disposition effect as a realisation pattern, not a return.

Odean's object: PGR − PLR > 0 (winners realised at a higher rate
than losers). Tax-loss harvesting predicts the opposite sign.
Subsequent returns of sold winners versus held losers are a
*separate* object: they can reject an 'informed selling' story
without being the disposition itself.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RealisationBook:
    winners: int
    losers: int
    realised_winners: int
    realised_losers: int
    sold_winner_next: float
    held_loser_next: float


def pgr(book: RealisationBook) -> float:
    return book.realised_winners / book.winners


def plr(book: RealisationBook) -> float:
    return book.realised_losers / book.losers


def disposition_gap(book: RealisationBook) -> float:
    return pgr(book) - plr(book)


def odean_demo() -> RealisationBook:
    """Constructed counts. Not a brokerage tape.

    100 winners, 100 losers. 30 winners sold, 10 losers sold.
    Sold winners subsequently +0.05; held losers subsequently +0.02.
    Disposition gap +0.20. Informed-selling story fails: the sold
    winners do not underperform the held losers.
    """
    return RealisationBook(
        winners=100,
        losers=100,
        realised_winners=30,
        realised_losers=10,
        sold_winner_next=0.05,
        held_loser_next=0.02,
    )
