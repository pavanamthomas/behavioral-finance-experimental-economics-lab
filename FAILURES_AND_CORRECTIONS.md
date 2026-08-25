# Failures and corrections

## 1. Linear EU presented as a reference flip

**What failed.** An early table used `v(x) = x` and claimed purchase-price coding "makes the trader risk-seeking." Independent check: gap = 0 at every R.

**How it was detected.** `linear_change_gap` is identically zero for this 50-50 around 80.

**Repair.** TK92 curvature. The flagship table is `tk92_value`. Linear v stayed as the invariant.

**Regression.** `test_linear_eu_of_changes_is_indifferent_at_every_r`.

## 2. λ used to "explain" a pure-gain lottery

**What failed.** A fourfold paragraph said the 1% of 5000 is taken "because of loss aversion."

**How it was detected.** The prospect never leaves the gain domain. `small_p_gain_lottery(weight=False)` rejects the lottery; `weight=True` accepts it.

**Repair.** Weighting is a switch. λ is idle.

**Regression.** `test_small_p_gain_lottery_is_weighting_not_lambda`.

## 3. Disposition defined as subsequent underperformance

**What failed.** A draft keyed "sold winners later earn less." That can be true and still not be the disposition effect.

**How it was detected.** Odean's object is PGR − PLR. The demo has PGR − PLR = +0.20 and sold winners subsequently *outperform* held losers — the informed-selling story fails in the opposite direction from a "subsequent return" key.

**Repair.** Two fields, two tests.

**Regression.** `test_disposition_is_pgr_minus_plr_not_a_return`.

## 4. Attrition mixed with experimenter demand

**What failed.** A verification note treated differential dropout as demand.

**How it was detected.** Demand is a shift in the *measured choice*. The demo manufactures a +1 remaining-treated gap with a 0 full-sample mix, without touching the outcome instrument.

**Repair.** `observed_diff` versus `would_have_been_diff`. Demand stays in the interview map as a different item (`BF-H-03`).

**Regression.** `test_treatment_correlated_attrition_can_manufacture_a_star`.
