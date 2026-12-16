# 14 · Latency Window Calibration and Time Scoring

> The `response_time` signal needs a scenario-calibrated window; "slow" alone must never reject a machine.

[← Previous: RBCP worked example](13-rbcp-worked-example.md) · [Back to overview](../README.md) · [中文](../cn/14-latency-window-calibration.md) · [Next: Three-round evidence aggregation →](15-three-round-evidence-aggregation.md)

---

## 14.1 Core principle

- The playbook weights `response_time` at 0.2 but leaves the window open. The human band (`[2, 60]` s, `bot/human-signals.md`) **overlaps** any machine band at the low end — a fixed global cutoff would misclassify.
- Calibrate the window from a **trusted machine baseline measured on the same challenge**, and treat time as a *soft, bounded-penalty* signal (chapter 7.3: slow ≠ human).
- With weight 0.2, the worst time penalty is 0.2: an otherwise perfect subject scores at least 0.80 ≥ 0.75 and is still accepted. **Time alone can never reject** — by design, no single-signal hard decision (chapter 6).

## 14.2 Calibration recipe (fixture CAL-1)

1. Collect n = 8 latencies (seconds) from a trusted machine client on the same challenge: `0.8, 1.0, 1.1, 1.2, 1.3, 1.4, 1.6, 2.0`.
2. `T1 = max(baseline) = 2.0` — upper edge of the observed machine band. Median = (1.2+1.3)/2 = 1.25 serves as a stability check.
3. `T2 = 5 × T1 = 10.0` — decay end, still inside the human band.
4. Piecewise linear signal:

```text
time_signal(t) = 1                          if t <= T1
               = 1 - (t - T1) / (T2 - T1)   if T1 < t < T2
               = 0                          if t >= T2
```

5. Recalibrate per challenge type and deployment. `T1`/`T2` are scenario-tunable (playbook `tunable: true`), **not global constants**; the 5× factor is a starting heuristic, not a measured law.

## 14.3 Case EC-14-1: time signal and combined replay

**Time fixtures** (T1 = 2.0, T2 = 10.0, weight 0.2):

| t (s) | Computation | time_signal | Contribution (×0.2) |
| --- | --- | --- | --- |
| 1.5 | t ≤ T1 | 1.00 | 0.20 |
| 2.0 | boundary t = T1 (closed) | 1.00 | 0.20 |
| 4.0 | 1 − (4−2)/8 = 0.75 | 0.75 | 0.15 |
| 6.0 | 1 − (6−2)/8 = 0.50 | 0.50 | 0.10 |
| 10.0 | boundary t = T2 | 0.00 | 0.00 |
| 30.0 | t ≥ T2 | 0.00 | 0.00 |

**Combined replay** (weights 0.4 / 0.25 / 0.2 / 0.15, thresholds 0.75 / 0.5 — same source as chapter 11):

| Sample | validation | format | session | t (s) | Score | Decision |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | 1 | 1 | 1 | 6.0 | 0.4+0.25+0.10+0.15 = 0.90 | accept |
| L2 | 1 | 1 | 1 | 30.0 | 0.4+0.25+0+0.15 = 0.80 | accept |
| L3 | 0 | 0 | 0 | 30.0 | 0+0+0+0 = 0.00 | reject |

**Watch points**: closed boundary at T1 and zero at T2; L2 proves a slow-but-correct machine is still accepted; L3 is rejected by the other three signals, never by time alone.

---

## Key points

- The window comes from a measured machine baseline, not a guess; overlap with the human band is expected and handled by combination.
- Time is a bounded soft signal: its maximum penalty equals its weight (0.2).
- Same single source of truth as the playbook and chapter 11; recalibrate whenever the challenge changes.

[← Previous: RBCP worked example](13-rbcp-worked-example.md) · [Back to overview](../README.md) · [中文](../cn/14-latency-window-calibration.md) · [Next: Three-round evidence aggregation →](15-three-round-evidence-aggregation.md)