# 08 · Field Notes and Experiments

> Typical observations from cross-model testing, plus a reproducible experiment log template.

[← Previous: Security](07-security-and-failure-modes.md) · [Back to overview](../README.md) · [中文](../cn/08-field-notes-and-experiments.md) · [Next: Multi-turn rule drift →](09-multi-turn-rule-drift.md)

---

## 8.1 Typical phenomena in cross-model testing

- **Unassigned branch expansion**: models tend to expand branches that were never taken, producing verbose intermediates.
- **Safety-word refusals**: certain phrasings (bypass / hide / probe) trigger defensive explanations or refusals.
- **Intermediate steps slow things down**: chain-of-thought expansion significantly lengthens response time, landing in the human latency band.
- **Semantic analogy compression**: inductive ability on the same compressed example varies markedly across models.
- **Multi-turn rule drift**: without restating the rule, weak implementations drift or mix turns (see [chapter 09](09-multi-turn-rule-drift.md)).
- **Refusal-boundary differences**: pass rate on the same task differs sharply between neutral and sensitive phrasing (see [chapter 10](10-cross-model-and-refusal-boundaries.md)).

## 8.2 Iterative experiment log template

| Field | Description |
| --- | --- |
| Experiment ID | Unique identifier |
| Challenge type | Maps to a chapter 5 pattern |
| Model under test | Name / version |
| Input sample | Raw challenge content |
| Expected output | Target answer and format |
| Actual output | Model return |
| Latency | seconds / ms |
| Verdict | PASS / FAIL / borderline |
| Notes | Observed phenomenon and hypothesis |

---

## Key points

- Phenomenon → hypothesis → reproduction → log, forming an iterative loop.
- Each record should feed back into the chapter 3–5 trait list and challenge designs.

[← Previous: Security](07-security-and-failure-modes.md) · [Back to overview](../README.md) · [中文](../cn/08-field-notes-and-experiments.md) · [Next: Multi-turn rule drift →](09-multi-turn-rule-drift.md)
