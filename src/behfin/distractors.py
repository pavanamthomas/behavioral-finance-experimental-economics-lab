"""10-option key for the reference-dependence flagship (BF-E-01).

B is the unique option that treats R as part of the model.
"""

from __future__ import annotations

CORRECT_KEY = "B"

OPTIONS = {
    "A": "Current price is always the reference, so R=80 is mandatory.",
    "B": "Coding of 70, 80, 90 as gains or losses depends on R. Under R=100 the lock and the gamble are in the loss domain; under R=80 the gamble is mixed. A CPT prediction without a stated reference is not a unique key.",
    "C": "λ>1 forces the lock at 80 regardless of R.",
    "D": "Purchase price is the only theoretically admissible reference.",
    "E": "Kőszegi–Rabin makes R=80 the unique rational reference.",
    "F": "Goals cannot be references because they are not prices.",
    "G": "A 50-50 gamble makes probability weighting symmetric, so R cannot matter.",
    "H": "Convexity on losses implies risk aversion on losses, so R=100 predicts locking 80.",
    "I": "The problem is unidentified because we do not observe λ, not because of R.",
    "J": "Linear EU of changes already flips with R, so curvature is unnecessary.",
}


def keyed_option() -> str:
    return CORRECT_KEY
