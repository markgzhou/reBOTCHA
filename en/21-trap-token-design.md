# 21 · Trap-Token Design: False-Positive Budget and Checksum Collision

> A honeypot hit is one-way evidence (chapters 16, 18), but every evidence signal also has a false-positive rate. The trap token must be designed so that a *correct, clean* answer can never look like a relay.

[← Previous: Review path and retry caps](20-review-path-and-retry-caps.md) · [Back to overview](../README.md) · [中文](../cn/21-trap-token-design.md) · [Next: Escalation ladders and expected cost →](22-escalation-ladder-expected-cost.md)

---

## 21.1 Core principle

- Chapters 16 and 18 treat a computed-token hit as one-way evidence but never budget its false-positive side: the probability that a clean machine (no relay, correct answer) accidentally emits output that matches the session's trap token.
- Two FP paths, both quantifiable:
  1. **Stray-suffix path**: clean machines occasionally pollute format with stray suffixes (measured per-session rate `p_s`). A false hit needs the stray suffix to *equal* the session's token.
  2. **Residue-collision path**: if the trap token is derived from the same digit sum that the visible checksum uses (chapter 13 style), a *perfectly formatted* clean answer can contain the token — a deterministic, high-rate false hit.
- The detector only counts a hit as evidence (chapter 18 veto: `accept → review`), so an FP costs a manual review, not a reject. But a 50%-collision token fires the veto on half of all clean sessions — unusable.
- **Red line**: token design controls the *FP rate*, not the *relay catch rate* (a relay computes whatever token the hidden line states); no absolute-security claim.

## 21.2 Case EC-21-1: stray-suffix false-positive budget

Model (deliberate simplification): per session, a clean machine emits a stray suffix with probability `p_s`; conditional on straying, the suffix is uniform over the token space `T` (the machine cannot see the hidden line, so its stray is independent of the derived token). Then:

```text
FP per session        = p_s / T
P(>= 1 FP, K sessions) = 1 - (1 - p_s/T)^K
E[FP over K sessions]  = K * p_s / T
```

Fixture (`p_s = 0.01`, an illustrative measured stray rate):

| Token space T | FP / session | P(≥1 FP, K=100) | E[FP], K=100 |
| --- | ---: | ---: | ---: |
| 1 decimal digit → 10 | 0.001 | 1 − 0.999^100 = **0.0952** | 0.10 |
| 2 decimal digits → 100 | 0.0001 | **0.00995** | 0.01 |
| 2 hex digits → 256 | 0.0000391 | **0.00390** | 0.0039 |

Verification points:

- `0.999^100 = 0.904792` → `P = 0.095208 ≈ 9.52%`; expected FPs `100 × 0.001 = 0.10`.
- `0.9999^100 ≈ 0.99005` → `P ≈ 0.00995`; expected FPs `0.01`.
- `(1 − 0.01/256)^100 ≈ 0.99610` → `P ≈ 0.00390`; expected FPs `1/256 = 0.00390625`.

Budget rule: choose `T ≥ K·p_s/ε_c` for a cohort budget `ε_c` (expected FPs per client over K sessions), or `T ≥ p_s/ε_s` for a per-session budget `ε_s`. With `T = 10`, a client active for 100 sessions needs `ε_c ≥ 0.1` — ten times the `T = 100` budget. Raising `T` from 10 to 256 cuts the FP rate 25.6× while the relay's cost is unchanged (one mod-256 instead of one mod-10).

**Watch points**: `p_s` is a measured deployment rate, re-estimated after any format-policy change; the uniform-suffix assumption is illustrative; since a hit only caps at `review` (chapter 18), the FP budget converts directly into manual-review load.

## 21.3 Case EC-21-2: residue collision with the visible checksum

Setup: RBCP-F1 (chapter 13) combined with a chapter-16-style trap token `t = digit_sum(answer) mod 10`. A clean machine always outputs `concat-c` with `c = (sum of base-4 digits) mod 5`.

Collision: `t == c` iff `(Σ mod 10) == (Σ mod 5)` iff `Σ mod 10 ∈ {0,1,2,3,4}` → `P = 5/10 = 0.5` under uniform `Σ mod 10`. Every colliding session yields a fully correct answer that *contains* the token — a false hit on 50% of clean sessions.

Concrete fixture: input `ACD` → A: 5→`11`, C: 11→`23`, D: 14→`32` → concat `112332`; `Σ = 1+1+2+3+3+2 = 12`; `c = 12 mod 5 = 2` → clean output `112332-2`; trap `t = 12 mod 10 = 2` → token `-2`; `112332-2` contains `-2` → **false hit on a fully correct answer**.

Fixes (measured by P(collision)):

- **Fix A — disjoint alphabet + marker (recommended)**: token = `x` + 2 hex chars of `(Σ·31 + nonce) mod 256`. Letters cannot appear in RBCP answers → `P = 0` structurally. Example: `Σ=12, nonce=0` → `372 mod 256 = 116 = 0x74` → `x74`; `112332-2` does not end with `x74`.
- **Fix B — nonce shift in the same alphabet**: `t = (Σ + 13·nonce) mod 100` (nonce uniform over 0..99). Since `gcd(13, 100) = 1`, `t` is uniform over 0..99 independent of `Σ` → `P(t == c) = 5/100 = 0.05`. Better than 0.5, still not zero — and bare-digit tokens can still match answer substrings.
- **Anchored matching (required for every fix)**: hit iff the output *ends with* the exact token string. Substring matching makes a token like `50` hit against `505-0`.

**Watch points**: chapter 16's own fixture is safe only because its visible format has no checksum suffix; combining P1 (RBCP) with P8 (honeypot) without a token redesign reintroduces the collision. The nonce does **not** add replay protection: a replay of the visible answer alone still passes, so the chapter 19 budget is unchanged — do not claim otherwise.

## 21.4 Design rules

- Token alphabet disjoint from every allowed answer format (letters where answers are digits, or vice versa).
- Anchor the hit check (end-of-output exact match), never substring search.
- Size `T` from the FP budget: `T ≥ K·p_s/ε_c`; raising `T` is free for the relay (it computes whatever the hidden line states) — prefer 2 hex chars (`T = 256`).
- Re-estimate `p_s` after any format rule change; an FP veto costs one manual review (chapter 18), so track manual-review load, not just the hit count.
- Never leak whether a hit fired (chapter 7); the token derivation lives server-side, the hidden line states only the formula.

---

## Key points

- `FP/session = p_s/T`; at `p_s = 0.01`, `T=10` gives 9.5% of 100-session clients at least one false hit, `T=256` gives 0.39%.
- A mod-10 trap token collides with a mod-5 visible checksum on 50% of sessions; fixture `ACD` → `112332-2` is a correct answer that falsely hits.
- Fix: disjoint alphabet + end-anchored exact match; a nonce shift only lowers the collision to 5% and adds no replay protection.

[← Previous: Review path and retry caps](20-review-path-and-retry-caps.md) · [Back to overview](../README.md) · [中文](../cn/21-trap-token-design.md) · [Next: Escalation ladders and expected cost →](22-escalation-ladder-expected-cost.md)
