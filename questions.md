# Notes on the ranking flip

Why is a CPT item without R not unique? Domain coding of {70, 80, 90} depends on R (`BF-E-01`, `flagship_reference_table`). I keep writing this down because it is the whole point of the item.

Does linear EU of changes already flip? No. Gap 0 at every R (`test_linear_eu_of_changes_is_indifferent_at_every_r`). If a derivation "flips" under `v(x)=x`, the algebra is wrong.

R = 80 prefers the lock because the gamble is mixed +10/−10 and λ > 1. Convexity is idle there.

R = 100 prefers the gamble because all three outcomes are losses and v is convex there.

Kőszegi–Rabin is a rival reference, not a uniqueness theorem (`BF-E-01` option E). I have not implemented it. Calling the spot "the" reference is picking R2 and dressing it up.

The fourfold pattern is not "loss aversion." Small-p gains never see λ. Weighting on, 1% of 5000 beats 50; weighting off, it loses (`BF-H-01`).

Disposition is PGR − PLR, not a subsequent return. Tax-loss harvesting has the opposite sign (`BF-M-01`). Sold winners can subsequently outperform and the realisation pattern can still be the disposition effect. In the demo they go the other way.

Identified mispricing need not be corrected: performance-based capital after a widening gap (`BF-H-02`, `sv_widening_demo`).

Overconfidence versus lower risk aversion: same gross mean, higher turnover, worse *net* (`BF-E-03`). Volume is not a sufficient statistic.

Ten uncorrected 5% tests: P(at least one star) = 1 − 0.95¹⁰ ≈ 0.40 (`BF-E-02`). That is arithmetic, not a motive word.

Attrition versus demand: remaining-treated mean can be +1 while the full-sample ITT is 0. Demand is a different threat (`BF-H-03`, `BF-M-02`). I mixed them once; `FAILURES_AND_CORRECTIONS.md` is that mix.

## Things I still change by hand

Change α, β, λ and confirm the R1/R2 ranking still flips for a neighbourhood of TK92, not only at the point estimates.

Put weighting on the 50-50 and record that R2 is no longer a pure-λ object.

Replace the attrition mix with missing-at-random dropout; the manufactured star should disappear.
