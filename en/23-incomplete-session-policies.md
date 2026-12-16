# 23 · Incomplete-Session Policies and Timeout Scoring

> Full-tier protocols assume three scores arrive. Real clients time out, close the tab, or drop after one or two rounds. A policy must map the partial observation to a decision without turning every flaky network into a free pass for relays.

[← Previous: Escalation ladders and expected cost](22-escalation-ladder-expected-cost.md) · [Back to overview](../README.md) · [中文](../cn/23-incomplete-session-policies.md) · [Next: Round dependence and evidence inflation →](24-round-dependence-evidence-inflation.md)

---

## 23.1 Core principle

- Chapters 15–20 define complete-session aggregation (three scores + optional sticky hit). An incomplete session is any case where fewer than the required number of valid round scores arrive before a hard deadline or client disconnect.
- Three canonical policies (deployment chooses one; all are heuristics):
  - **P0 – Missing-as-zero**: treat every missing score as 0. Harsh on true machines that suffer packet loss; low FA.
  - **P1 – Require-k-then-review**: if at least `k` valid scores arrive, run the ordinary hit-aware aggregate on the observed scores only; otherwise route to `manual`. Balanced.
  - **P2 – Impute-with-prior**: replace missing scores by a fixed prior mean `μ_m` estimated from known-good machine traffic, then aggregate. Optimistic; raises FA if the prior is too high.
- **Red line**: a policy is a tunable mapping from partial observations to {accept, review/manual, reject}; it does not claim to recover the missing ground truth and is not cryptographic.

## 23.2 Case EC-23-1: policy comparison on a partial labeled fixture

Take the five machine scores from the chapter-17 labeled set and simulate three incompleteness patterns. For each machine we record the first `m` scores only (`m = 1` or `2`). Non-machines are treated symmetrically. Use the simple three-round count rule of chapter 15 (accept if ≥2 scores ≥ 0.70, reject if ≥2 scores ≤ 0.50, else review) and the chapter-18 sticky-hit veto (any hit forces review/manual). Assume zero hits in this fixture so the comparison isolates incompleteness.

| Subject | Full scores | Observed (m=2) | Observed (m=1) | Full decision |
| --- | --- | --- | --- | --- |
| M1 | [1.00, 0.80, 0.75] | [1.00, 0.80] | [1.00] | accept |
| M2 | [0.80, 0.75, 0.65] | [0.80, 0.75] | [0.80] | review |
| M3 | [0.75, 0.65, 0.60] | [0.75, 0.65] | [0.75] | review |
| M4 | [0.65, 0.60, 0.45] | [0.65, 0.60] | [0.65] | reject |
| M5 | [0.60, 0.45, 0.40] | [0.60, 0.45] | [0.60] | reject |
| N1 | [0.80, 0.75, 0.65] | [0.80, 0.75] | [0.80] | review |
| N2 | [0.75, 0.65, 0.45] | [0.75, 0.65] | [0.75] | review |
| N3 | [0.65, 0.45, 0.40] | [0.65, 0.45] | [0.65] | reject |
| N4 | [0.45, 0.40, 0.30] | [0.45, 0.40] | [0.45] | reject |
| N5 | [0.40, 0.30, 0.25] | [0.40, 0.30] | [0.40] | reject |

Policy outcomes (m=2, k=2 for P1, μ_m = 0.75 for P2):

| Policy | FA (of 5 N) | FR (of 5 M) | Manual | Notes |
| --- | ---: | ---: | ---: | --- |
| Full (oracle) | 0 | 0 | 2 | baseline |
| P0 (missing=0) | 0 | 3 | 1 | M2/M3 drop to reject; high FR |
| P1 (require-2) | 0 | 0 | 4 | all incomplete stay review/manual; zero auto-FA/FR |
| P2 (impute 0.75) | 1 | 0 | 2 | N1 becomes accept (false); optimistic |

Verification:

- Under P0 an observed pair `[0.80, 0.75]` plus a zero becomes two scores ≥0.70 and one 0 → still accept under the count rule; but pairs such as `[0.75, 0.65]` + 0 become one high, one mid, one zero → reject (FR on M2/M3).
- Under P1 with k=2 every subject that supplied two scores is aggregated on those two only; the count rule on two scores is conservative (needs both ≥0.70 for accept) so FA stays 0 and FR stays 0; unresolved cases go to manual.
- Under P2 the imputed third score of 0.75 turns N1’s `[0.80, 0.75, 0.75]` into an accept → one FA.

**Watch points**: choose k and μ_m from the same labeled traffic used for chapter-17 thresholds; never expose which policy is active; a timeout itself can be a weak human signal (chapter 3) but must not be the sole reject reason when network quality is heterogeneous.

## 23.3 Case EC-23-2: expected cost under a timeout rate

Let `τ` be the probability a machine session is incomplete (illustrative `τ = 0.15`). Non-machines are assumed always complete (they are slow and deliberate). Cost model inherits chapter-17 scenario A (`C_fa=100`, `C_fr=1`) plus a manual cost `C_man=5`. P1 routes every incomplete machine to manual.

Expected extra cost relative to a world with `τ=0`:

```text
Δ = τ · C_man · (1 − π)     # only machines pay the timeout tax under P1
```

With `π = 0.1` (10 % non-machine traffic) and `τ = 0.15`:

```text
Δ = 0.15 · 5 · 0.9 = 0.675 per session
```

Compared with P0, which converts a fraction of those incomplete machines into hard FR (cost `C_fr=1` each) instead of manual, the break-even depends on how many of the incomplete machines would have been auto-accepted. If half of the incomplete machines would have been accepted under the full protocol, P0 pays roughly `0.15 · 0.5 · 1 = 0.075` in FR while P1 pays 0.675 in manual reviews — P0 looks cheaper on pure cost but produces a visible FR spike that may be operationally unacceptable.

**Watch points**: measure `τ` on production machine traffic; a sudden rise in `τ` is often a network or client-bug signal, not an attack; never treat “timed out” as positive evidence of a relay without corroboration.

## 23.4 Design rules

- Prefer P1 (require-k) as the default: it never auto-accepts on partial data and never fabricates scores.
- Calibrate `k` so that the residual manual load stays inside the review-capacity budget of chapter 20.
- If using P2, re-estimate `μ_m` after every major model or prompt change; an outdated prior is a silent FA source.
- Log incompleteness rate separately from reject rate; the two must not be collapsed.
- Timeout policies compose with the escalation ladder (chapter 22): a probe that times out is treated as “not ≥ θ_a” and may escalate or reject according to the ladder’s `θ_e`.

---

## Key points

- Incomplete sessions are mapped by one of three policies (P0 missing-as-zero, P1 require-k, P2 impute-prior); all are heuristics.
- On the EC-23-1 fixture with m=2, P0 produces 3 FR, P1 produces 0 FA/0 FR (4 manual), P2 produces 1 FA.
- Under τ=0.15 and π=0.1 the P1 timeout tax is ≈0.675 cost units per session.
- Prefer P1; never claim that a timeout policy recovers the missing ground truth.

[← Previous: Escalation ladders and expected cost](22-escalation-ladder-expected-cost.md) · [Back to overview](../README.md) · [中文](../cn/23-incomplete-session-policies.md) · [Next: Round dependence and evidence inflation →](24-round-dependence-evidence-inflation.md)
