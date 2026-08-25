# Identities used as tests

| Object | Statement | Test |
| --- | --- | --- |
| Reference flip | R=100 and R=110 take the gamble; R=80 locks | `test_purchase_and_goal_prefer_gamble_spot_prefers_lock` |
| Linear invariant | gap = 0 at every R for v(x)=x | `test_linear_eu_of_changes_is_indifferent_at_every_r` |
| Magnitudes | +0.4377, −4.7411, +0.2694 | `test_gaps_are_the_recorded_flagship_magnitudes` |
| Fourfold gain | weighting on ⇒ take lottery; off ⇒ sure | `test_small_p_gain_lottery_is_weighting_not_lambda` |
| Fourfold loss | weighting on ⇒ insurance | `test_small_p_loss_is_insurance_under_weighting` |
| Disposition | PGR−PLR = +0.20; not a return | `test_disposition_is_pgr_minus_plr_not_a_return` |
| SV capital | gap widens, AUM 10 → 5 | `test_sv_redemption_cuts_the_correcting_book` |
| Overconfidence | same gross, worse net | `test_overconfident_turnover_hurts_net_not_just_variance` |
| Multiple testing | 1−0.95¹⁰ | `test_ten_uncorrected_tests_are_not_a_five_percent_family` |
| Attrition | observed +1, full mix 0 | `test_treatment_correlated_attrition_can_manufacture_a_star` |
| Distractors | A–J, one `CORRECT_KEY` | `test_distractors_are_ten_letters_one_key` |
