# 03 · Human Signals and Limits

> To write "recognize/filter humans" logic, a machine first needs a structured profile of human behavior and cognition.

[← Previous: Scope](02-knowledge-base-scope.md) · [Back to overview](../README.md) · [中文](../cn/03-human-signals-and-limits.md) · [Next: Machine traits →](04-machine-traits-and-constraints.md)

---

## 3.1 Interaction and timing signals

- **Operation latency**: reading, understanding rules, switching windows, copying/pasting, or manual typing typically takes seconds to tens of seconds, with high variance.
- **Input rhythm**: human input includes pauses, backtracking, typo fixes, and context jumps, lacking the steady cadence of automated requests.
- **Multi-turn continuity**: holding the same rule memory and state across turns is costly for humans and tends to drift.

## 3.2 Cognitive and mental-math bottlenecks

- **Multi-step transforms**: character mapping combined with arithmetic offsets, base splitting, and checksums easily causes human errors or severe slowdowns.
- **Modulo and digit-splitting error spots**: modulo, carry, and per-digit concatenation are natural weak points for humans.
- **Attention decay**: on dense symbol strings without natural-language anchors, human attention fades.

## 3.3 Format discipline and output inertia

- **Natural-language tendency**: humans prefer to explain, add notes, or use non-strict formats.
- **Difficulty following strict formats**: it is hard to keep zero-redundancy single-line/structured output for long without tooling.

---

## Key points

- Human weaknesses cluster into three lines: uncontrollable timing, error-prone mental math, impure formatting.
- These three lines are exactly where a detector finds its differentiating signals.

[← Previous: Scope](02-knowledge-base-scope.md) · [Back to overview](../README.md) · [中文](../cn/03-human-signals-and-limits.md) · [Next: Machine traits →](04-machine-traits-and-constraints.md)
