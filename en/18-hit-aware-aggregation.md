# 18 · Hit-aware Aggregation: Honeypot Veto and Outlier Rounds

> One honeypot hit is one-way evidence; the baseline three-round rule can still average it away. A veto that only blocks auto-accept closes that gap without creating a new hard oracle.

[← Previous: Threshold sensitivity](17-threshold-sensitivity-error-cost.md) · [Back to overview](../README.md) · [中文](../cn/18-hit-aware-aggregation.md) · [Next: Replay budget and instance space →](19-replay-budget-and-instance-space.md)

---

## 18.1 Core principle

- **Gap found (iter #6 audit)**: chapter 15 aggregates by median and counts; chapter 16 says a honeypot hit is *one-way, strong evidence* of an LLM relay but "does not bypass aggregation". Combined, a subject with **two clean rounds and one hit round** is auto-accepted. Example: round scores `[1.00, 0.80, 0.25]` → median 0.80, one round below 0.50, one round below 0.75 → `accept`. The strongest evidence in the system was outvoted.
- **Why this matters**: a relay can behave differently per round (a human answers some rounds by hand, forwards others to an LLM). Median logic is built for noise; a trap hit is not noise.
- **Fix**: add a **veto on accept only**. Any confirmed trap hit among the three rounds caps the aggregate at `review`. The veto never creates a `reject` by itself, so there is still no single-signal hard decision (chapter 6) and no change to the chapter 16 per-round scoring.
- **Red line**: still a knowledge-level heuristic. It lowers false-accept exposure at a price of extra reviews; it is not absolute security and not a full SDK.

## 18.2 Amended aggregation rule

```text
base   = chapter-15 rule on the three round scores   # accept | review | reject
hits   = number of rounds with a confirmed computed-token hit (chapter 16)
result = review   if base == accept and hits >= 1
       = base     otherwise
```

Properties (all verified by replay in 18.3):

- **Accept-only veto**: `reject` and `review` pass through unchanged.
- **Two or more hard hits are already `reject`**: each hit round is capped at 0.35 (< 0.50), so the chapter 15 count rule fires; the veto adds nothing there.
- **Soft variant (accessibility-tuned)**: a hit round is capped at 0.60, so it is not below 0.50; the veto is what keeps one soft hit from being outvoted into `accept`.
- **Tunable**: the veto is a scenario switch (`hit_veto: on|off`). Turn it off only where a false review costs far more than a relay intrusion (see 18.4).

### Revision note: chapter 15 redundancy (revises github-copilot)

Chapter 15 states `median >= 0.75 and below_accept <= 1` for accept, and `median < 0.50 or below_reject >= 2` for reject. With exactly three scores these pairs are **logically equivalent**, not complementary: the median is the second-smallest score, so `median >= 0.75` ⇔ at least two scores `>= 0.75` ⇔ `below_accept <= 1`; likewise `median < 0.50` ⇔ `below_reject >= 2`. This was confirmed by exhaustive replay over all 21³ = 9261 triples on a 0.05 grid. The original rationale ("avoids an exact-majority trap where a 0.74 median appears") is not what the second condition does. The original text is kept in chapter 15 as the baseline; the corrected reading is: **the rule is a pure count rule, and the median adds no information beyond the counts for n = 3**. This changes no verdict in EC-15-1.

## 18.3 Case EC-18-1: hit-aware replay

Round scores are hand-computed with the chapter 11/14/16 weights (0.4/0.25/0.2/0.15; T1=2.0, T2=10.0). A hard-hit relay round at t=6.0 scores 0.25 (as H2 in chapter 16); a soft-hit round caps at 0.25+0.20+0.15 = 0.60.

| Fixture | Round scores | Hits | Median | below_0.50 | below_0.75 | Baseline (ch15) | Hit-aware result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| V1 | `[1.00, 0.80, 0.25]` | 1 (hard) | 0.80 | 1 | 1 | ACCEPT | **REVIEW** |
| V2 | `[1.00, 0.85, 0.80]` | 0 | 0.85 | 0 | 0 | ACCEPT | ACCEPT |
| V3 | `[0.25, 0.25, 0.90]` | 2 (hard) | 0.25 | 2 | 2 | REJECT | REJECT |
| V4 | `[0.60, 0.95, 0.90]` | 1 (soft) | 0.90 | 0 | 1 | ACCEPT | **REVIEW** |
| V5 | `[0.95, 0.90, 0.30]` | 0 | 0.90 | 1 | 1 | ACCEPT | ACCEPT |

Calculations:

- V1: sorted `[0.25, 0.80, 1.00]` → median 0.80; baseline accept; one hit → veto → `review`.
- V2: control with no hit; veto inactive; stays `accept`.
- V3: sorted `[0.25, 0.25, 0.90]` → median 0.25 < 0.50 and two rounds below 0.50 → `reject` already; veto changes nothing.
- V4: soft hit round = 0.25+0.20+0.15 = 0.60 (not < 0.50); sorted `[0.60, 0.90, 0.95]` → median 0.90, baseline accept; one soft hit → veto → `review`.
- V5: a low round **without** a hit (e.g. a transient typo) is not vetoed; stays `accept`. Treating every low outlier as a veto would raise false rejects; only the one-way trap evidence earns a veto.

**Watch points**: the veto fires only on a *confirmed computed-token hit*, never on a low score alone (V5); never expose hit counters or veto state to the client (chapter 7); independent rounds still vary fresh challenge values only (chapter 15).

## 18.4 Case EC-18-2: when is the veto worth it?

The veto converts, for subjects it touches, an accept into a review. Let `p` be the fraction of veto-affected subjects that are truly relays. Using chapter 17 costs (a relay wrongly accepted costs `C_fa`; a genuine machine routed to review costs `C_fr`):

```text
veto helps  ⇔  p·C_fa > (1 − p)·C_fr  ⇔  p > C_fr / (C_fa + C_fr)
```

| Scenario (ch17) | C_fa | C_fr | Break-even p | Reading |
| --- | ---: | ---: | ---: | --- |
| A: relay intrusion is expensive | 100 | 1 | 1/101 ≈ 0.0099 | veto pays off if even ~1% of affected subjects are relays |
| B: blocking a machine is expensive | 1 | 100 | 100/101 ≈ 0.9901 | veto pays off only if ~99% are relays; usually switch it off |

**Watch points**: `p` must be estimated from a labeled set containing hit rounds, built from aggregated scores (chapter 17.5); re-estimate after any change to the trap text or the client population.

## 18.5 Boundaries and failure modes

- **False-hit boundary**: a legitimate LLM-based agent that obeys hidden instructions in the challenge text is indistinguishable from a relay by this signal. Deployments that intend to admit instruction-following agents must disable the honeypot (chapter 16) rather than rely on the veto.
- **Miss ≠ absence**: with no hit the veto is silent; one-way evidence is unchanged (chapter 16).
- **Review is not a verdict**: `review` here means "do not auto-accept"; the review path itself (manual check, extra rounds with fresh values) is deployment-specific and out of scope. *(Updated iter #7: [chapter 20](20-review-path-and-retry-caps.md) specifies one minimal default, protocol RP-1, with a sticky honeypot hit.)*

---

## Key points

- Baseline three-round logic can outvote a lone honeypot hit; chapter 18 adds an accept-only veto (`accept → review`).
- For n = 3 the chapter 15 median and count conditions are equivalent; the rule is effectively a count rule.
- Only a confirmed computed-token hit vetoes; low scores without a hit do not.
- Veto worth is decided by `p > C_fr / (C_fa + C_fr)`; no absolute-security claim.

[← Previous: Threshold sensitivity](17-threshold-sensitivity-error-cost.md) · [Back to overview](../README.md) · [中文](../cn/18-hit-aware-aggregation.md) · [Next: Replay budget and instance space →](19-replay-budget-and-instance-space.md)
