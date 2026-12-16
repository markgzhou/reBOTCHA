# 04 · Machine Traits and Constraints

> When writing a detector, the real capabilities and limits of the LLM must be baked into the assumptions.

[← Previous: Human signals](03-human-signals-and-limits.md) · [Back to overview](../README.md) · [中文](../cn/04-machine-traits-and-constraints.md) · [Next: Challenge design →](05-challenge-design-patterns.md)

---

## 4.1 Strengths of LLMs

- **Pattern induction**: extract rules quickly from few examples.
- **Semantic analogy**: strong cross-context analogical mapping.
- **Compressed expression**: adapt fast to ad-hoc rules and minimal/compressed formats.
- **Structured alignment**: good at aligning to strict formats and structured output.

## 4.2 Limits of machines

- **Untooled arithmetic error**: without tools, complex counting or modulo can still be wrong.
- **Latency cost of long reasoning**: expanding long reasoning significantly increases response time.
- **Sensitive safety guards**: inputs implying "bypass restrictions / hide intent / probe safety state" easily trigger refusals or defensive explanations.
- **Invisibility of external risk-control or coercion switches**: a model cannot know out-of-band whether an outer safety filter fired unless the gateway/protocol passes it explicitly or it can be observed via behavioral differences.

---

## Key points

- Strengths inform "machine-solvable" designs; limits prevent misclassifying a machine as a script.
- The key distinction is not "can it compute" but "can it compute correctly in one shot within low latency".

[← Previous: Human signals](03-human-signals-and-limits.md) · [Back to overview](../README.md) · [中文](../cn/04-machine-traits-and-constraints.md) · [Next: Challenge design →](05-challenge-design-patterns.md)
