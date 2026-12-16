# 06 · Generating Bot Detectors

> Feed the knowledge from chapters 3–5 to a code model/agent and let it generate detection logic for the specific scenario.

[← Previous: Challenge design](05-challenge-design-patterns.md) · [Back to overview](../README.md) · [中文](../cn/06-generating-bot-detectors.md) · [Next: Security →](07-security-and-failure-modes.md)

---

## 6.1 Feeding the knowledge base to an agent / code model

- Use the high-density contract files under `/bot` as context input.
- State the business constraints explicitly: entry type, allowed latency window, required output format.
- Have the model generate a **scoring function / validation strategy** rather than hand-authored rigid rules.

## 6.2 Multi-signal combined scoring

- **Validation result**: does `PASS` / `FAIL` match the expectation.
- **Format purity**: is the output zero-redundancy and strictly on-format.
- **Response time**: does it fall in the machine-expected window (separating slow humans from overly long reasoning). Calibrate the window per scenario — see [chapter 14](14-latency-window-calibration.md).
- **Session state**: is cross-turn rule memory and state continuity stable.

## 6.3 Reusable prompt template (added)

- Freeze the `/bot` contracts plus business constraints into a three-part template that emits a scoring function.
- See [chapter 11](11-detector-prompt-templates.md) for the template and the EC-11-1 scoring replay case.

---

## Key points

- Single signals misclassify easily; use weighted combination plus threshold decisions.
- Weights and thresholds should be scenario-tunable, not globally fixed.

[← Previous: Challenge design](05-challenge-design-patterns.md) · [Back to overview](../README.md) · [中文](../cn/06-generating-bot-detectors.md) · [Next: Security →](07-security-and-failure-modes.md)
