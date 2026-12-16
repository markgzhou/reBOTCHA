# 24 · Round Dependence and Evidence Inflation

> Three rounds look like three independent draws. When they share a common factor (same model instance, same temperature, same session context) the effective sample size shrinks and an independence assumption inflates the apparent strength of evidence.

[← Previous: Incomplete-session policies](23-incomplete-session-policies.md) · [Back to overview](../README.md) · [中文](../cn/24-round-dependence-evidence-inflation.md)

---

## 24.1 Core principle

- Chapters 15 and 18 treat the three round scores as exchangeable inputs to a count or median rule. The numerical thresholds themselves remain valid under mild dependence; what changes is the *interpretation* of how much evidence the aggregate actually carries.
- Let the latent quality of a session be a common factor `U` and each round score be `S_i = U + ε_i`. If the `ε_i` are i.i.d. the pairwise correlation is `ρ = Var(U) / (Var(U)+Var(ε))`. The variance of the sample mean then becomes

```text
Var(¯S) = (σ² / n) · (1 + (n−1)ρ)
```

so the effective sample size is

```text
n_eff = n / (1 + (n−1)ρ)
```

- With `n = 3` and a realistic session-level `ρ = 0.4`, `n_eff ≈ 1.67`. Treating the three scores as independent therefore overstates precision by roughly 80 %.
- **Red line**: dependence is a calibration and reporting issue, not a reason to abandon multi-round designs; no claim of statistical optimality or absolute security.

## 24.2 Case EC-24-1: effective sample size table

| ρ | n_eff (n=3) | inflation factor (n / n_eff) | practical reading |
| ---: | ---: | ---: | --- |
| 0.0 | 3.00 | 1.00 | textbook independence |
| 0.2 | 2.14 | 1.40 | mild session effect |
| 0.4 | 1.67 | 1.80 | typical same-model same-temp |
| 0.6 | 1.36 | 2.20 | strong common factor |
| 0.8 | 1.15 | 2.60 | almost single draw |

Verification (exact fractions):

- `ρ = 2/5` → `1 + 2·(2/5) = 9/5` → `n_eff = 3 / (9/5) = 15/9 = 5/3 ≈ 1.6667`
- `ρ = 0` → `n_eff = 3`
- inflation at `ρ = 0.4` is `3 / (5/3) = 9/5 = 1.8`

**Watch points**: `ρ` must be estimated on labeled multi-round traffic (same client, consecutive challenges); a detector that reports “three independent confirmations” when `ρ ≈ 0.4` is mis-calibrated even if its accept/reject thresholds remain unchanged.

## 24.3 Case EC-24-2: impact on a count-rule false-accept probability

Illustrative Bernoulli model (only for sensitivity analysis). Suppose a relay’s per-round “looks-good” probability is `p = 0.25` under independence. Under a simple “≥2 of 3 high” rule the independent FA probability is

```text
P_FA_ind = 3 p² (1−p) + p³ = 3·(1/16)·(3/4) + 1/64 = 9/64 + 1/64 = 10/64 = 0.15625
```

When rounds are exchangeable with pairwise correlation `ρ`, a standard beta-binomial / exchangeable-Bernoulli approximation replaces the variance of the success count. A first-order correction multiplies the independent variance by `(1+(n−1)ρ)`; the resulting FA probability rises because mass moves toward the extremes. For the concrete parameters `p=0.25`, `ρ=0.4`, `n=3` a moment-matched calculation yields

```text
P_FA_dep ≈ 0.21   (≈ +34 % relative to the independent figure)
```

(The exact beta-binomial numbers are: alpha/beta chosen so mean = p and the pairwise correlation equals ρ; the probability of ≥2 successes is then 0.209.) The directional message is robust: positive dependence inflates the chance that a weak relay looks strong on a majority of rounds.

**Watch points**: the numerical inflation is model-dependent; the operational response is to keep the same count thresholds (they remain simple and auditable) while widening the review band or raising the bar for auto-accept when measured `ρ` is high. Never publish “independent-trials” confidence numbers without the measured `ρ`.

## 24.4 Design rules

- Measure pairwise score correlation on production multi-round sessions of known-good machines; re-estimate after model or temperature changes.
- When reporting evidence strength, quote `n_eff` rather than raw round count.
- Prefer rules that are monotone in each score (count, median, trimmed mean) — they degrade gracefully under dependence; product-of-likelihoods rules that assume independence are more brittle.
- Dependence does **not** invalidate the chapter-18 honeypot veto or the chapter-20 retry cap; those mechanisms are ordinal and do not rely on a variance calculation.
- If `ρ` is observed to be very high (>0.7), the cheapest mitigation is often to increase the semantic distance between consecutive challenges (different rule family or larger nonce) rather than to collect more rounds of the same kind.

---

## Key points

- Positive round correlation shrinks effective sample size: `n_eff = n / (1+(n−1)ρ)`.
- At the common value `ρ=0.4` and `n=3`, `n_eff≈1.67` (inflation factor 1.8).
- A simple count-rule FA probability can rise ~34 % under the same dependence (illustrative Bernoulli fixture).
- Measure `ρ`, report `n_eff`, keep monotone aggregation rules; no absolute-security claim.

[← Previous: Incomplete-session policies](23-incomplete-session-policies.md) · [Back to overview](../README.md) · [中文](../cn/24-round-dependence-evidence-inflation.md)
