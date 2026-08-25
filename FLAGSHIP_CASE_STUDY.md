# Flagship case: three references, one 50-50

## The trade

Bought at 100. Now 80. Choice: lock 80, or a 50-50 that moves the price to 70 or 90. Numeraire is the price itself. TK92 value on gains and losses relative to a reference R. No probability weighting — the 50-50 is only there to hold π out of the ranking.

Three candidate references, the same ones as `BF-E-01`:

- R1 = 100 (purchase)
- R2 = 80 (spot / expected price from yesterday)
- R3 = 110 (a goal)

## What the code returns

```
50-50 of 70/90 versus lock 80. TK92 v, no weighting.
  purchase R=100      V(lock)= -31.4115  V(gamble)= -30.9738  gap=+0.4377  → gamble
  spot R=80           V(lock)=   0.0000  V(gamble)=  -4.7411  gap=-4.7411  → lock
  goal R=110          V(lock)= -44.8796  V(gamble)= -44.6102  gap=+0.2694  → gamble

linear v(x)=x: gap at R=100, 80, 110: [0.0, 0.0, 0.0]
```

Under R1 every outcome is still a loss versus 100. Convex v on losses ⇒ risk seeking ⇒ take the gamble. Under R2 the lock is the reference and the gamble is mixed; λ = 2.25 makes the −10 loom larger than the +10 ⇒ lock. Under R3 everything is still a shortfall from 110 ⇒ gamble again.

A commentator who says "the stock is at 80, so the reference is 80" has picked R2 and called it mandatory. Kőszegi–Rabin is a *rival* model of R, not a uniqueness proof.

## Independent check

Linear EU of changes: EV(gamble − R) = EV(lock − R) at every R. If a derivation "flips" under linear v, the algebra is wrong. The ranking flip in the table is therefore the TK92 curvature and the kink, not the mere existence of a purchase price.

## What the fourfold row adds

Same module, different object. 1% of 5000 versus sure 50 is a *pure gain*. λ does not enter. With TK weighting the lottery wins; with π = p it loses. That is why "loss aversion" is not a name for every CPT fact (`BF-H-01`).

## Assessment implication

If the stem does not name R, at least two keys are defensible. If it names R = 100, a unique risk-seeking key exists. Uniqueness is a property of the stated model, not of CPT as a brand.
