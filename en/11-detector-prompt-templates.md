# 11 · Detector Prompt Templates

> Turn the `/bot` contracts into a reusable prompt so an agent emits a scoring function, not hard-coded rules.

[← Previous: Cross-model & refusal](10-cross-model-and-refusal-boundaries.md) · [Back to overview](../README.md) · [中文](../cn/11-detector-prompt-templates.md) · [Next: Non-transferability →](12-challenge-non-transferability.md)

---

## 11.1 Core principle

- Reproducibility = "contract + template": the same `/bot` input with the same template yields the same scoring skeleton.
- Consistent with chapter 6: emit a **scoring function**, not hard-coded rules.
- Three-part template: Context (which contracts to load) / Constraints (business) / Output Contract (what to emit).

## 11.2 Reusable template

```text
[CONTEXT]
Read /bot/human-signals.md, /bot/challenge-specs.md, /bot/detector-playbook.md.
[CONSTRAINTS]
entry_type=<...>; allowed_latency_window=<...>; required_output_format=<...>.
[OUTPUT CONTRACT]
Emit score(signals) -> {value: float in [0,1], decision: accept|review|reject}.
weights: validation_result=0.4, format_purity=0.25, response_time=0.2, session_state=0.15.
thresholds: accept >= 0.75; review in [0.5, 0.75); reject < 0.5.
```

Weights and thresholds mirror [bot/detector-playbook.md](../bot/detector-playbook.md) — single source of truth.

## 11.3 Case EC-11-1: replaying the template output on a fixture

**Input sample** (fixed fixture, signals are 0/1):

```text
S1: validation=1, format=1, time=1, session=1
S2: validation=1, format=0, time=1, session=1
S3: validation=0, format=1, time=1, session=0
S4: validation=1, format=1, time=0, session=0
```

**Expected output / watch points** (weighted 0.4 / 0.25 / 0.2 / 0.15, thresholds 0.75 / 0.5):

| Sample | Computation | Score | Decision |
| --- | --- | --- | --- |
| S1 | 0.4+0.25+0.2+0.15 | 1.00 | accept |
| S2 | 0.4+0+0.2+0.15 | 0.75 | accept (boundary `>=0.75`) |
| S3 | 0+0.25+0.2+0 | 0.45 | reject |
| S4 | 0.4+0.25+0+0 | 0.65 | review |

Watch points: does the template output reproduce these scores and decisions; does it silently change weights or thresholds.

---

## Key points

- Templating makes detector logic reproducible and auditable.
- Contract first (`/bot`), constraints in the middle (business), scoring last (function).
- The boundary fixture (S2 = 0.75) tests closed/open interval handling of the threshold.

[← Previous: Cross-model & refusal](10-cross-model-and-refusal-boundaries.md) · [Back to overview](../README.md) · [中文](../cn/11-detector-prompt-templates.md) · [Next: Non-transferability →](12-challenge-non-transferability.md)
