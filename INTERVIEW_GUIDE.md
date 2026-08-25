# Interview map

The assessment corpus item is in brackets.

1. Why is a CPT item without R not unique? Domain coding of {70, 80, 90} depends on R (`BF-E-01`, `flagship_reference_table`).
2. Does linear EU of changes already flip? No. Gap 0 at every R (`test_linear_eu_of_changes_is_indifferent_at_every_r`).
3. Why does R = 80 prefer the lock? Mixed +10/−10 and λ > 1, not convexity.
4. Why does R = 100 prefer the gamble? All three outcomes are losses; v convex there.
5. Is Kőszegi–Rabin the unique rational R? It is a rival reference, not a uniqueness theorem (`BF-E-01` option E).
6. Is the fourfold pattern "loss aversion"? Small-p gains never see λ. Weighting on, 1% of 5000 beats 50; weighting off, it loses (`BF-H-01`).
7. What is the disposition effect? PGR − PLR, not a subsequent return. Tax-loss harvesting has the opposite sign (`BF-M-01`).
8. Can sold winners underperform and still be the disposition effect? Subsequent returns are a different object. In the demo they go the other way.
9. Why need an identified mispricing not be corrected? Performance-based capital after a widening gap (`BF-H-02`, `sv_widening_demo`).
10. Overconfidence versus lower risk aversion? Same gross mean, higher turnover, worse *net* (`BF-E-03`).
11. Ten uncorrected 5% tests? P(at least one star) = 1 − 0.95¹⁰ ≈ 0.40 (`BF-E-02`).
12. Attrition versus demand? Remaining-treated mean can be +1 while the full-sample ITT is 0. Demand is a different threat (`BF-H-03`, `BF-M-02`).

## What a verifier should do to this laboratory

- Change α, β, λ and confirm the R1/R2 ranking still flips for a neighbourhood of TK92, not only at the point estimates.
- Put weighting on the 50-50 and record that R2 is no longer a pure-λ object.
- Replace the attrition mix with missing-at-random dropout; the manufactured star should disappear.
