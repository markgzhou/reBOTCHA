# 15 · Three-round Evidence Aggregation and Escalation

> A single challenge can be noisy or typo-prone; a three-round aggregate can strengthen evidence without turning any one signal into a hard oracle.

[← Previous: Latency window calibration](14-latency-window-calibration.md) · [Back to overview](../README.md) · [中文](../cn/15-three-round-evidence-aggregation.md) · [Next: Relay honeypots and instruction traps →](16-relay-honeypot-instructions.md)

---

## 15.1 Core principle

- One score combines validation, format, time, and session continuity, but one low-value round may be a transient fault or an adversarial relay.
- Run **three independent rounds** on the same live challenge family, then aggregate the three round scores:

```text
median = sorted_score[1]
below_reject = count(score < 0.50)
below_accept = count(score < 0.75)
```

- Aggregation is conservative: it requires repeated evidence for acceptance and rejects only sustained evidence of failure.
- This remains a knowledge-level strategy, not an absolute-security SDK or a latency SLA.

## 15.2 Aggregation rule

```text
if median < 0.50 or below_reject >= 2:
    reject
else if median >= 0.75 and below_accept <= 1:
    accept
else:
    review
```

The `<= 1` condition means at least two of three scores meet the `0.75` accept threshold. This avoids an exact majority trap where a 0.74 score becomes the median.

> **Revision note (iter #6, claude-sonnet-5.5; revises github-copilot)**: for exactly three scores the median conditions and the count conditions are logically equivalent (`median >= 0.75` ⇔ at least two scores `>= 0.75`; `median < 0.50` ⇔ at least two scores `< 0.50`), verified by exhaustive replay over 9261 grid triples. The text above is kept as the baseline, but the "0.74 median trap" rationale is imprecise: the rule is effectively a pure count rule. Verdicts in EC-15-1 are unchanged. A second gap — a lone honeypot hit being outvoted by two clean rounds — is closed by the accept-only veto in [chapter 18](18-hit-aware-aggregation.md).

## 15.3 Case EC-15-1: replay fixtures

| Fixture | Round scores | Sorted median | below_0.50 | below_0.75 | Result |
| --- | --- | ---: | ---: | ---: | --- |
| A3 | `[0.85, 0.70, 0.80]` | 0.80 | 0 | 1 | ACCEPT |
| R2 | `[0.40, 0.30, 0.20]` | 0.30 | 3 | 3 | REJECT |
| M1 | `[0.70, 0.65, 0.45]` | 0.65 | 1 | 3 | REVIEW |
| M2 | `[0.80, 0.40, 0.70]` | 0.70 | 1 | 2 | REVIEW |

Calculations:

- A3: median 0.80; below-reject 0; below-accept 1 (`0.70`) and therefore `accept`.
- R2: median 0.30 < 0.50 and below-reject 3 >= 2, so `reject`.
- M1: median 0.65 >= 0.50 but below-accept 3, so `review`.
- M2: median 0.70; only one of three scores is >= 0.75 (`0.80`); `review`.

**Watch points**: do not average away a 0.20 round; count and median each preserve a different failure mode. Independent rounds should vary only fresh challenge values or transcripts, not the rule set itself.

---

## Key points

- Acceptance requires a median >= 0.75 and at least two round scores >= 0.75.
- Rejection can follow a median below 0.50 or at least two rounds below 0.50.
- Ambiguous middle cases go to review rather than receiving a false binary verdict.

[← Previous: Latency window calibration](14-latency-window-calibration.md) · [Back to overview](../README.md) · [中文](../cn/15-three-round-evidence-aggregation.md) · [Next: Relay honeypots and instruction traps →](16-relay-honeypot-instructions.md)
