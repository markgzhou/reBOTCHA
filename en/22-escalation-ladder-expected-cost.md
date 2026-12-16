# 22 · Escalation Ladders and Expected Cost

> Running the full three-round + honeypot + review-path tier on every client is a fixed cost per session. A cheap probe with a calibrated escalation band keeps machines cheap while still forcing ambiguous and suspicious clients into the full tier.

[← Previous: Trap-token design](21-trap-token-design.md) · [Back to overview](../README.md) · [中文](../cn/22-escalation-ladder-expected-cost.md) · [Next: Incomplete-session policies →](23-incomplete-session-policies.md)

---

## 22.1 Core principle

- Chapter 20 fixes the shape of the full tier (RP-1, at most two batches) but assumes every client pays it. An escalation ladder adds a **pre-stage** before batch 1: one cheap probe round with two thresholds `θ_a > θ_e`:
  - `s1 >= θ_a` → accept (cheap exit),
  - `θ_e <= s1 < θ_a` → escalate to the full tier (RP-1),
  - `s1 < θ_e` → reject (cheap exit).
- Effects: false accepts come from probe-stage accepts of relays; false rejects from probe-stage rejects of machines; compute cost is `c1` per client plus `c2` per escalated client.
- The ladder is a **pre-stage, not a third batch**: RP-1's two-batch cap (chapter 20) still applies inside the full tier, and the probe never re-runs after escalation.
- **Red line**: thresholds must be calibrated on labeled data (chapter 17); a probe accept is a single-round decision, so `θ_a` must sit *above* the full tier's accept threshold to compensate for round noise; no absolute-security claim.

## 22.2 Case EC-22-1: ladder sweep over the labeled fixture

Reuse the chapter 17 labeled sets: machines `M = [1.00, 0.80, 0.75, 0.65, 0.60]`, non-machines `N = [0.80, 0.75, 0.65, 0.45, 0.60]`. Costs: `C_fa`/`C_fr` per chapter 17 scenario A (100/1) and B (1/100); `c1 = 1` unit, `c2 = 6` units (full RP-1 worst case); `C_round = 1`. Illustrative assumption: escalated subjects resolve ideally (machines accept, relays reject).

| Ladder | θ_a | θ_e | FA | FR | escalated | cost A | cost B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | 0.80 | 0.50 | 1 | 0 | 6 | **146** | 47 |
| L2 | 0.75 | 0.50 | 2 | 0 | 4 | 234 | **36** |
| L3 | 0.75 | 0.65 | 2 | 1 | 2 | 223 | 124 |
| L4 | 0.80 | 0.65 | 1 | 1 | 4 | **135** | 135 |

Counts (accept / escalate / reject):

- L1: machines accept `{1.00, 0.80}` (2), escalate `{0.75, 0.65, 0.60}` (3), reject none; non-machines accept `{0.80}` (1 FA), reject `{0.45}` (1), escalate 3. → FA=1, FR=0, escalated=6.
- L2: machines accept `{1.00, 0.80, 0.75}` (3), escalate `{0.65, 0.60}` (2); non-machines accept `{0.80, 0.75}` (2 FA), reject `{0.45}` (1), escalate 2. → FA=2, FR=0, escalated=4.
- L3: machines accept 3, escalate `{0.65}` (1), reject `{0.60}` (1, FR); non-machines accept 2 (FA), reject `{0.45, 0.60}` (2), escalate `{0.65}` (1). → FA=2, FR=1, escalated=2.
- L4: machines accept `{1.00, 0.80}` (2), escalate `{0.75, 0.65}` (2), reject `{0.60}` (1, FR); non-machines accept `{0.80}` (1 FA), reject `{0.45, 0.60}` (2), escalate 2. → FA=1, FR=1, escalated=4.

Cost formula: `total = FA·C_fa + FR·C_fr + 10·c1 + escalated·c2`.

- L1: A: 1×100 + 0 + 10 + 6×6 = **146**; B: 1 + 0 + 10 + 36 = 47.
- L2: A: 200 + 0 + 10 + 24 = 234; B: 2 + 0 + 10 + 24 = **36**.
- L3: A: 200 + 1 + 10 + 12 = 223; B: 2 + 100 + 10 + 12 = 124.
- L4: A: 100 + 1 + 10 + 24 = **135**; B: 1 + 100 + 10 + 24 = 135.

Reading: scenario A (`C_fa = 100`) prefers **L4** — a strict `θ_a = 0.80` keeps cheap accepts minimal even though more clients escalate; scenario B (`C_fr = 100`) prefers **L2** — fewer escalations (4) and zero FR beat the extra FA. The compute term only decides when error costs are cheap.

**Watch points**: single-round probe scores are noisier than three-round aggregates — `θ_a` must sit above the tier's accept threshold; the "escalated subjects resolve ideally" assumption must be replaced by measured full-tier rates; never run the probe again after escalation (that would be a hidden extra batch).

## 22.3 Case EC-22-2: expected cost under a traffic mix

Fixture: probe distributions `M' = [0.95, 0.90, 0.85, 0.75, 0.65]`, `N' = [0.85, 0.70, 0.60, 0.55, 0.35]`; `c1 = 1`, `c2 = 6`; relay share `π = 0.1`. Expected cost per client:

```text
E(θ) = c1 + (π·e_r(θ) + (1 − π)·e_m(θ))·c2
```

where `e_m`, `e_r` are the escalation rates among machines and relays.

| Config | θ_a | θ_e | e_m | e_r | FA | FR | E |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C1 | 0.85 | 0.50 | 0.4 | 0.6 | 1 | 0 | **3.52** |
| C2 | 0.95 | 0.65 | 0.8 | 0.4 | 0 | 0 | 5.56 |
| flat tier (no probe) | — | — | — | — | — | — | 6.00 |

Counts:

- C1: machines accept `{0.95, 0.90, 0.85}` (3), escalate `{0.75, 0.65}` (2) → `e_m = 2/5 = 0.4`; non-machines accept `{0.85}` (1 FA), escalate `{0.70, 0.60, 0.55}` (3), reject `{0.35}` (1) → `e_r = 3/5 = 0.6`. `E = 1 + (0.1×0.6 + 0.9×0.4)×6 = 1 + 0.42×6 = 3.52` (−41% vs flat).
- C2: machines accept `{0.95}` (1), escalate `{0.90, 0.85, 0.75, 0.65}` (4) → `e_m = 0.8`; non-machines accept none, escalate `{0.85, 0.70}` (2), reject `{0.60, 0.55, 0.35}` (3) → `e_r = 0.4`. `E = 1 + (0.1×0.4 + 0.9×0.8)×6 = 1 + 4.56 = 5.56` (−7% vs flat).

Reading: C1 is healthy — relays escalate more than machines (`e_r > e_m`) and the ladder saves 41% of the flat cost. C2 over-tightens `θ_a`, pushing 80% of *machines* into the expensive tier (`e_m > e_r`): the ladder saves only 7% and taxes the wrong population.

**Watch points**: `e_m > e_r` signals a misconfigured probe; `π` must be estimated from traffic and re-checked; the probe signal must not leak trap/hit state (chapter 7); the escalated tier is still capped by RP-1 (chapter 20).

## 22.4 Design rules

- Two thresholds calibrated on labeled probe scores (chapter 17 method): `θ_a` above the full-tier accept threshold, `θ_e` below the tier reject band.
- Watch `e_m` vs `e_r`: a healthy ladder has `e_r > e_m`; `e_m > e_r` means the probe taxes machines — recalibrate or drop the ladder.
- Escalation is a pre-stage only: no probe re-run after escalation; the RP-1 cap is unchanged (chapter 20).
- Evaluate the ladder's FA/FR in the same cost model as chapter 17; probe rounds are not a retry batch.

---

## Key points

- A ladder gates a cheap accept/reject through probe thresholds `θ_a` / `θ_e`; only the middle band pays the full tier.
- On the chapter 17 fixture with `c1=1, c2=6`: scenario A prefers L4 (135), scenario B prefers L2 (36).
- Mix model `E = c1 + (π·e_r + (1−π)·e_m)·c2`: C1 saves 41% over flat (3.52 vs 6.00); a probe with `e_m > e_r` (C2) saves only 7% and taxes machines.
- Probe-stage decisions are single-round; no absolute-security claim.

[← Previous: Trap-token design](21-trap-token-design.md) · [Back to overview](../README.md) · [中文](../cn/22-escalation-ladder-expected-cost.md) · [Next: Incomplete-session policies →](23-incomplete-session-policies.md)
