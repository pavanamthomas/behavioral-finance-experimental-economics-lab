# Behavioral finance and experimental-economics laboratory

[![CI](https://github.com/pavanamthomas/behavioral-finance-experimental-economics-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/pavanamthomas/behavioral-finance-experimental-economics-lab/actions)

A CPT prediction without a stated reference is not a unique key. The same 50-50 around today's price is a loss-domain gamble under the purchase price and a mixed gamble under the spot. Linear expected utility of *changes* is indifferent at every reference. The ranking flip is the curvature and the kink, not the word "losses."

This lab is that table, plus the objects next to it in the assessment corpus: probability weighting versus λ as a slogan, the disposition effect as a realisation pattern, performance-based capital that can widen a gap, overconfident turnover that hurts net returns, and experimental threats (multiple testing, treatment-correlated attrition) as arithmetic. Prospects and counts are constructed. I am not running a trial.

The assessment corpus [economics-finance-assessment-benchmark-lab](https://github.com/pavanamthomas/economics-finance-assessment-benchmark-lab) keys this identity as `BF-E-01`. This laboratory is the executable table. Related identification work lives in [econometrics-causal-inference-lab](https://github.com/pavanamthomas/econometrics-causal-inference-lab), which does not contain a reference-dependent value function.

## Same 50-50, three references

TK92 value (`α = β = 0.88`, `λ = 2.25`), no probability weighting. Spot 80, 50-50 of 70 or 90, versus locking 80.

| Reference | V(lock) | V(gamble) | Gap | Choice |
| --- | ---: | ---: | ---: | --- |
| Purchase 100 | −31.41 | −30.97 | **+0.44** | gamble (convex losses) |
| Spot 80 | 0 | −4.74 | **−4.74** | lock (mixed, λ) |
| Goal 110 | −44.88 | −44.61 | **+0.27** | gamble |

Linear `v(x) = x`: gap 0 at every row. A draft that keyed "gamble" without stating R, or that claimed linear EU already flips, is unusable.

`python examples/inspect_flagship.py` reprints the table. `FLAGSHIP_CASE_STUDY.md` is the write-up. `behfin.distractors` is the 10-option key.

## How the ranking would stop flipping

- Probability weighting on the 50-50. Then R2 is no longer a pure λ object. BF-H-01 is that object; this flagship shuts it.
- A forced reference in the stem (`R = 100`). Then a unique risk-seeking key exists and `BF-E-01` is mis-keyed.
- Using `λ` as a slogan for the fourfold pattern. Small-p *gains* never see `λ`. Weighting on, the 1% of 5000 beats sure 50; weighting off, it loses.

## Layout

```
src/behfin/     value, weighting, reference table, fourfold, disposition, SV toy, experiment arithmetic
tests/          ranking flip, linear-EU invariant, weighting vs λ, PGR−PLR, attrition mix
examples/inspect_flagship.py
FLAGSHIP_CASE_STUDY.md
questions.md
FAILURES_AND_CORRECTIONS.md
```

## Install and checks

Python 3.11+:

```bash
pip install -e ".[dev]"
pytest -q
python examples/inspect_flagship.py
```

## Toys, not a tape

Constructed prospects and constructed counts. Not Odean's tape, not a claim that households have `α = 0.88`. Rank-dependent CPT on interior prospects with more than two outcomes is not this flagship.
