# 07 · Security, Side Channels, and Failure Modes

> Reverse verification is a "screening mechanism", not "security authentication".

[← Previous: Bot detectors](06-generating-bot-detectors.md) · [Back to overview](../README.md) · [中文](../cn/07-security-and-failure-modes.md) · [Next: Field notes →](08-field-notes-and-experiments.md)

---

## 7.1 Why it cannot replace cryptographic authentication

- Text or reasoning challenges cannot replace signatures, tokens, or access control.
- **Wrapper-AI relay bypass risk**: an attacker can forward the challenge to another LLM to solve it.

## 7.2 Side-channel risk of probing safety state, and how to avoid it

- Mapping "did a safety check fire" directly to a public signal can be used to probe risk-control boundaries.
- Recommendation: keep state decisions on the trusted server/gateway side, and use multi-dimensional combined scoring instead of a single observable signal.

## 7.3 Common misjudgments and failure modes

- Misreading "slow" as human (machine delayed by long reasoning). Mitigation: scenario-calibrated soft time scoring, see [chapter 14](14-latency-window-calibration.md).
- Misreading "impure format" as human (model added extra explanation).
- Misreading "occasional wrong answer" as human (untooled arithmetic error).

## 7.4 Refusal boundary and neutral phrasing (added)

- Phrasing implying "bypass / hide / probe" triggers refusals and misclassifies a passing machine as human.
- Generate challenges with neutral phrasing; never leak the refusal state (side channel).
- See [chapter 10](10-cross-model-and-refusal-boundaries.md).

## 7.5 Challenge non-transferability and anti-relay (added)

- Bind the answer to server-side session-accumulated state so a single-turn relayed solve fails.
- Raises transfer cost only, not absolute security: relaying the whole transcript may still pass.
- See [chapter 12](12-challenge-non-transferability.md).

---

## Key points

- Position: a risk-control/screening layer, not an authentication layer.
- Side-channel avoidance: no state leakage, decisions stay backend, combined scoring.

[← Previous: Bot detectors](06-generating-bot-detectors.md) · [Back to overview](../README.md) · [中文](../cn/07-security-and-failure-modes.md) · [Next: Field notes →](08-field-notes-and-experiments.md)
