# 19 · Replay Budget and Challenge Instance Space

> A recorded (challenge, answer) pair is only useful to an attacker if the same challenge comes back. The size of the instance space decides how many sessions can be observed before a replay becomes likely.

[← Previous: Hit-aware aggregation](18-hit-aware-aggregation.md) · [Back to overview](../README.md) · [中文](../cn/19-replay-budget-and-instance-space.md) · [Next: Review path and retry caps →](20-review-path-and-retry-caps.md)

---

## 19.1 Core principle

- Chapters 12 and 16 raise the cost of *relaying* a live challenge. A different attack needs no relay at all: **record** answers from legitimate sessions and **replay** the one that matches when the same challenge reappears.
- Chapter 13 states that fixture parameters are public and static and "live challenges must vary them per session", but it does not say *how much* variation is enough. This chapter quantifies it.
- Model (a deliberate simplification): each session draws one challenge instance **uniformly and independently** from a space of size `S`. An attacker who has recorded `q` instances replays successfully with probability

```text
P(q, S) = 1 − (1 − 1/S)^q          # ≈ q/S while q << S
q_max(ε, S) = largest integer q with P(q, S) <= ε    # "replay budget"
```

- **Red line**: this bounds only *exact-repeat* replay under uniform draws. It says nothing about an attacker who parses the rule and solves each instance (the rule is stated in the challenge, chapter 13), nor about relays (chapters 12, 16). It is a knowledge-level estimate, not absolute security and not an SDK.

## 19.2 Instance space of the RBCP family (fixture RBCP-F2)

Vary every parameter of the chapter 13 pipeline within ranges that keep the base-4 split at exactly two digits:

```yaml
symbol_map: any permutation of {1,2,3,4} over {A,B,C,D}   # 24
offset:     x = a*m + b,  a in {2,3},  b in {2,3}         # 4 combos; x in [4, 15] -> always 2 base-4 digits
checksum:   c = (sum of base-4 digits) mod k,  k in {5,7}  # 2
input:      3 symbols drawn from 4, repeats allowed        # 4^3 = 64
```

- Check the offset range: minimum `2*1+2 = 4` (`10` in base 4), maximum `3*4+3 = 15` (`33` in base 4); every `x` has exactly two base-4 digits.
- Rule instances: `24 × 2 × 2 × 2 = 192`. With inputs: `S = 192 × 64 = 12288`.
- A static fixture such as RBCP-F1 has one rule instance, so `S = 64` (inputs only).

## 19.3 Case EC-19-1: replay probability and budget

Exact values (computed, not estimated by feel):

| Space | S | P(q=1) | q_max(ε=0.01) | q_max(ε=0.05) |
| --- | ---: | ---: | ---: | ---: |
| Static fixture RBCP-F1 (inputs only) | 64 | 1/64 = 0.015625 | **0** | 3 |
| Rule instances only | 192 | 1/192 ≈ 0.0052 | 1 | — |
| Full family RBCP-F2 | 12288 | 1/12288 ≈ 0.000081 | **123** | 630 |

Verification points:

- `S = 12288`: `P(123) ≈ 0.009960 <= 0.01` and `P(124) ≈ 0.010041 > 0.01`, so `q_max = 123`; real-valued bound `ln(0.99)/ln(1 − 1/12288) ≈ 123.49`.
- `S = 64`: `P(1) = 0.015625 > 0.01`, so even one recorded pair already exceeds a 1% budget (`q_max = 0`); at ε = 0.05, `P(3) ≈ 0.0461 <= 0.05` and `P(4) > 0.05`, so `q_max = 3`.
- `S = 12288`, `P(1000) ≈ 0.0782` shows how quickly exposure grows once `q` approaches `S/10`.

**Watch points**: the budget is per *attacker-observed* pool, not per server lifetime; counting observed sessions requires an assumption about attacker reach (unknowable by the detector, so choose ε conservatively).

## 19.4 Design consequences

- **Enlarge the space before tightening anything else**: doubling any independent parameter range doubles `S` and roughly doubles `q_max`.
- **Draw without repeats where state is available**: if the server never re-issues an `(instance, input)` pair within an epoch, exact replay is impossible inside that epoch — at the price of server-side state and a finite epoch size (`<= S`).
- **Combine with session binding (chapter 12)**: when the expected answer also depends on `acc`, a replayed single-turn answer fails even on a repeated instance.
- **Non-uniform draws shrink the budget**: if some instances are likelier than others, the effective space is smaller than `S` (collision probability `Σ p_i²` replaces `1/S`); keep draws uniform.
- **Adaptive attackers**: this model is non-adaptive; it does not cover an attacker who steers the server toward repeats.
- **Trap tokens do not change this budget**: a replayed visible answer passes regardless of token design; token nonces and false-positive budgets belong to chapter 21, not to replay resistance.

---

## Key points

- Exact-repeat replay probability is `1 − (1 − 1/S)^q`; the replay budget `q_max(ε, S)` follows.
- A static fixture (`S = 64`) has budget 0 at ε = 1%; a polymorphic family (`S = 12288`) has 123.
- The bound covers exact-repeat replay under uniform draws only; no absolute-security claim.

[← Previous: Hit-aware aggregation](18-hit-aware-aggregation.md) · [Back to overview](../README.md) · [中文](../cn/19-replay-budget-and-instance-space.md) · [Next: Review path and retry caps →](20-review-path-and-retry-caps.md)
