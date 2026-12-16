# 17 · Threshold Sensitivity and Asymmetric Error Costs

> The accept threshold is a tunable cost knob, not a constant: lowering it accepts more machines but lets in more non-machines, and the two error classes rarely cost the same.

[← Previous: Relay honeypots and instruction traps](16-relay-honeypot-instructions.md) · [Back to overview](../README.md) · [中文](../cn/17-threshold-sensitivity-error-cost.md) · [Next: Hit-aware aggregation →](18-hit-aware-aggregation.md)

---

## 17.1 Core principle

- Chapter 11 fixes weights (0.4/0.25/0.2/0.15) and thresholds (accept >= 0.75; review [0.5, 0.75); reject < 0.5), but the playbook marks both `tunable: true`. The accept threshold θ is a dial with two opposed error costs:
  - **False accept (FA)**: a human or relay scores >= θ and is auto-accepted.
  - **False reject (FR)**: a genuine machine scores < θ and is not auto-accepted (it drops to review or reject).
- These costs are rarely symmetric: a relay slipping into an automation-only endpoint is usually far more expensive than a machine briefly routed to manual review — or the opposite, when blocking automation is the expensive failure.
- **Principle**: choose θ to minimize `FA × C_fa + FR × C_fr`, not by gut feel. This is statistical tuning; it does not drive either error class to zero and makes no absolute-security claim.

## 17.2 Vocabulary and boundary note

- With three output states, "not accepted" is not the same as "rejected": a score in [0.5, θ) falls to manual review and costs `C_fr` (the machine is delayed, not necessarily blocked).
- The sweep below counts FR as *machines that fail to reach the accept band*, whatever their fall-through state.

## 17.3 Case EC-17-1: threshold sweep on labeled fixtures

Ten labeled subjects, all scored with the 0/1 signals of EC-11-1 (validation=0.4, format=0.25, time=0.2, session=0.15):

| ID | validation | format | time | session | Score | True label |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | 1 | 1 | 1 | 1 | 1.00 | machine |
| M2 | 1 | 1 | 0 | 1 | 0.80 | machine |
| M3 | 1 | 0 | 1 | 1 | 0.75 | machine |
| M4 | 1 | 1 | 0 | 0 | 0.65 | machine |
| M5 | 1 | 0 | 1 | 0 | 0.60 | machine |
| N1 | 1 | 1 | 0 | 1 | 0.80 | human |
| N2 | 1 | 0 | 1 | 1 | 0.75 | relay |
| N3 | 1 | 1 | 0 | 0 | 0.65 | human |
| N4 | 0 | 1 | 1 | 0 | 0.45 | relay |
| N5 | 0 | 1 | 1 | 1 | 0.60 | relay |

Sweep (accept when score >= θ):

| θ | FA (non-machine accepted) | FR (machine not accepted) |
| --- | ---: | ---: |
| 0.80 | 1 | 3 |
| 0.75 | 2 | 2 |
| 0.65 | 3 | 1 |

Verification:

- θ=0.80 → accept {1.00, 0.80} = M1, M2, N1; FA=1 (N1), FR=3 (M3, M4, M5).
- θ=0.75 → accept {1.00, 0.80, 0.75} = M1, M2, M3, N1, N2; FA=2, FR=2.
- θ=0.65 → accept {1.00, 0.80, 0.75, 0.65} = M1..M4, N1..N3; FA=3, FR=1 (M5).

## 17.4 Cost model and choice recipe

Pick costs per scenario and read off the minimum:

| Scenario | C_fa | C_fr | cost θ=0.80 | cost θ=0.75 | cost θ=0.65 | Choose |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| A: relay intrusion is expensive | 100 | 1 | 1·100+3·1 = 103 | 2·100+2·1 = 202 | 3·100+1·1 = 301 | θ=0.80 |
| B: blocking a machine is expensive | 1 | 100 | 1·1+3·100 = 301 | 2·1+2·100 = 202 | 3·1+1·100 = 103 | θ=0.65 |

Recipe:

1. Collect a labeled validation set (known machine / known non-machine) scored by the deployed scoring function.
2. Sweep θ over the score values that actually occur near the operating region (0.65/0.75/0.80 above).
3. Tabulate FA and FR per θ.
4. Multiply by business costs and pick the minimum; re-run whenever weights, challenge type, or cost assumptions change.

## 17.5 Interaction with aggregation and honeypots

- Chapter 15's three-round median compresses the round-score distribution before θ is applied, so the labeled set above should be built from *aggregated* scores, not single-round scores.
- A chapter 16 honeypot hit zeroes validation+format, capping the round at 0.35 — far below any reasonable θ. It therefore removes that relay from the accept band entirely without moving θ, which is why honeypot hits should be counted in the FA audit as one-way evidence, not as a threshold lever.
- *Added in iter #6 (claude-sonnet-5.5)*: when a hit round is outvoted by two clean rounds the aggregate can still reach the accept band; [chapter 18](18-hit-aware-aggregation.md) adds an accept-only veto and derives its break-even `p > C_fr / (C_fa + C_fr)` from the same `C_fa` / `C_fr` costs used here.

---

## Key points

- The accept threshold trades FA against FR; the two errors usually cost different amounts.
- Choose θ by `FA × C_fa + FR × C_fr` over a labeled fixture set, not by default.
- Aggregation and honeypots change the score distribution that θ sees; tune them together and re-verify after any weight/challenge change.
- Threshold tuning is statistical; it never drives either error class to zero.

[← Previous: Relay honeypots and instruction traps](16-relay-honeypot-instructions.md) · [Back to overview](../README.md) · [中文](../cn/17-threshold-sensitivity-error-cost.md) · [Next: Hit-aware aggregation →](18-hit-aware-aggregation.md)