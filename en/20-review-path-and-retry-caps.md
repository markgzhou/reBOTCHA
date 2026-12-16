# 20 · Review Path and Retry Caps

> `review` must not be a dead end or an unlimited retry loop. A capped second batch with sticky honeypot memory resolves most machines automatically while giving relays only one extra attempt.

[← Previous: Replay budget and instance space](19-replay-budget-and-instance-space.md) · [Back to overview](../README.md) · [中文](../cn/20-review-path-and-retry-caps.md) · [Next: Trap-token design →](21-trap-token-design.md)

---

## 20.1 Core principle

- Chapter 18 states that `review` means "do not auto-accept" and leaves the path out of scope. This chapter specifies one minimal, testable default; deployments may replace it.
- A review path has two opposed effects (chapter 17): it **lowers false rejects** (genuine machines get another chance) but **raises false accepts** (relays get another attempt). The cap on extra batches is the knob.
- **Red line**: a deployment-tunable heuristic, not absolute security and not a full SDK.

## 20.2 Review protocol RP-1

```text
Batch 1: three rounds -> R1 = hit-aware aggregate (chapter 18)
if R1 in {accept, reject}: stop (3 rounds)
else (R1 = review):
    Batch 2: three fresh rounds (new challenge values, same rule set family; chapter 15, 19) -> R2
    sticky_hit = any confirmed honeypot hit in Batch 1 or Batch 2
    if R2 == reject:                       terminal = reject
    elif R2 == accept and not sticky_hit:  terminal = accept
    else:                                  terminal = manual   # includes R2 == review, or accept blocked by a hit
stop (6 rounds at most; never a Batch 3)
```

- **Cap = 2 batches**: no third batch; further attempts would hand a relay unlimited tries.
- **Sticky hit**: a hit in Batch 1 cannot be washed out by a clean Batch 2 (otherwise the chapter 18 veto is defeated by a retry). A hit therefore routes to `manual`, never to auto-accept.
- `manual` is a human or out-of-band decision; its design is out of scope.

## 20.3 Case EC-20-1: path replay

Round scores are for illustration and use the chapter 15/18 rules.

| Fixture | Batch 1 (R1) | Batch 2 (R2) | Hits | Terminal | Rounds |
| --- | --- | --- | --- | --- | ---: |
| W1 | `[0.80, 0.70, 0.60]` → review | `[0.90, 0.85, 0.80]` → accept | 0 | ACCEPT | 6 |
| W2 | `[0.80, 0.70, 0.60]` → review | `[0.30, 0.40, 0.70]` → reject | 0 | REJECT | 6 |
| W3 | `[1.00, 0.80, 0.25]` (1 hit) → review | `[1.00, 0.90, 0.85]` → accept | 1 (sticky) | MANUAL | 6 |
| W4 | `[0.70, 0.65, 0.45]` → review | `[0.80, 0.40, 0.70]` → review | 0 | MANUAL | 6 |
| W5 | `[0.85, 0.70, 0.80]` → accept | not run | 0 | ACCEPT | 3 |

Calculations:

- W1: sorted `[0.60, 0.70, 0.80]`, median 0.70 < 0.75 and none below 0.50 → review; Batch 2 sorted `[0.80, 0.85, 0.90]` median 0.85 → accept; no hit → ACCEPT.
- W2: Batch 2 sorted `[0.30, 0.40, 0.70]`, median 0.40 < 0.50 → reject.
- W3: Batch 1 base accept (median 0.80) but one hit → review (chapter 18); Batch 2 base accept but `sticky_hit` → MANUAL.
- W4: Batch 1 sorted `[0.45, 0.65, 0.70]` median 0.65 → review; Batch 2 `[0.80, 0.40, 0.70]` sorted `[0.40, 0.70, 0.80]` median 0.70 → review → MANUAL.
- W5: Batch 1 sorted `[0.70, 0.80, 0.85]` median 0.80, one below 0.75 → accept; stop at 3 rounds.

## 20.4 Case EC-20-2: what the retry buys and costs

Assume independent batches with per-batch outcome probabilities (illustrative, not measured):

| Subject | P(accept) | P(review) | P(reject) |
| --- | ---: | ---: | ---: |
| Genuine machine | 0.90 | 0.08 | 0.02 |
| Relay | 0.02 | 0.18 | 0.80 |

Under RP-1 (ignoring hits, i.e. hit-free subjects):

| Subject | Auto-accept | Reject | Manual | Expected rounds |
| --- | ---: | ---: | ---: | ---: |
| Genuine machine | 0.90 + 0.08×0.90 = **0.972** | 0.02 + 0.08×0.02 = 0.0216 | 0.08×0.08 = 0.0064 | 3 + 3×0.08 = **3.24** |
| Relay | 0.02 + 0.18×0.02 = **0.0236** | 0.80 + 0.18×0.80 = 0.944 | 0.18×0.18 = 0.0324 | 3 + 3×0.18 = 3.54 |

Checks: machine row sums to 0.972 + 0.0216 + 0.0064 = 1; relay row sums to 0.0236 + 0.944 + 0.0324 = 1.

- Genuine machines not auto-accepted: **0.10 → 0.028** (0.0216 + 0.0064).
- Relay auto-accepted (FA): **0.02 → 0.0236**, i.e. +0.0036 absolute (+18% relative). The retry is not free; weigh it with chapter 17's `C_fa` / `C_fr`.
- Relays with a honeypot hit never auto-accept on either batch (sticky hit), so the +0.0036 applies only to hit-free relays.

**Watch points**: the per-batch probabilities must be estimated on labeled data; correlated batches (the same subject failing for the same reason) make the `r×r` terms too optimistic.

---

## Key points

- RP-1: at most two three-round batches; Batch 2 only after `review`; never a Batch 3.
- A honeypot hit is sticky across batches; it routes to `manual`, not accept.
- Illustrative numbers: machine auto-accept 0.90 → 0.972; relay auto-accept 0.02 → 0.0236.
- The retry trades false rejects for false accepts; no absolute-security claim.

[← Previous: Replay budget and instance space](19-replay-budget-and-instance-space.md) · [Back to overview](../README.md) · [中文](../cn/20-review-path-and-retry-caps.md) · [Next: Trap-token design →](21-trap-token-design.md)
