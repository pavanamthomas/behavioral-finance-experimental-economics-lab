"""Print the reference table and the linear-EU counterfactual."""

from __future__ import annotations

from behfin.fourfold import small_p_gain_lottery, small_p_loss_lottery
from behfin.reference import flagship_reference_table, linear_change_gap


def main() -> int:
    print("50-50 of 70/90 versus lock 80. TK92 v, no weighting.")
    for row in flagship_reference_table():
        choice = "gamble" if row.prefer_gamble else "lock"
        print(
            f"  {row.name:18}  V(lock)={row.v_lock:8.4f}  "
            f"V(gamble)={row.v_gamble:8.4f}  gap={row.gap:+7.4f}  → {choice}"
        )
    print()
    print("linear v(x)=x: gap at R=100, 80, 110:",
          [linear_change_gap(r) for r in (100.0, 80.0, 110.0)])
    print("The ranking flip is not a property of 'losses' under linear EU.")
    print()
    g_w = small_p_gain_lottery(weight=True)
    g_n = small_p_gain_lottery(weight=False)
    print("1% of 5000 vs sure 50 (pure gain; λ is idle)")
    print(f"  with weighting:    gap={g_w['gap']:+.4f}  (takes lottery)")
    print(f"  probability as p:  gap={g_n['gap']:+.4f}  (takes sure)")
    l_w = small_p_loss_lottery(weight=True)
    print(f"1% of -5000 vs sure -50 with weighting: gap={l_w['gap']:+.4f}  (takes sure / insurance)")
    return 0
