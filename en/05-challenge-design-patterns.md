# 05 · Challenge Design Patterns

> Typical challenge patterns that balance "resistance to static scripts" against "machine solvability".

[← Previous: Machine traits](04-machine-traits-and-constraints.md) · [Back to overview](../README.md) · [中文](../cn/05-challenge-design-patterns.md) · [Next: Bot detectors →](06-generating-bot-detectors.md)

---

## 5.1 Multi-hop symbol mapping + check digit (RBCP approach)

- Multi-step transforms plus a modulo check digit raise the cost of mental math.
- Tests whether the entity actually performed the validation rather than emitting a look-alike result: distinguish `PASS` from `FAIL`.
- Fully worked, hand-verified reference: [chapter 13](13-rbcp-worked-example.md) (cases EC-13-1 / EC-13-2).

## 5.2 Semantic analogy and minimal compression

- Show a few examples of an implicit compression/transform style.
- Tests pattern induction over context rather than memorization.

## 5.3 Distractor screening and dynamic rules / polymorphic symbols

- Inject noise/void items, or adjust rules on the fly.
- Tests whether the entity filters valid signals by context instead of relying on rigid regex.

## 5.4 Low-latency constraints and the trade-off of banning long reasoning

- Fold response-time windows into the combined evaluation.
- Shape the challenge so that expanding long chains of thought is not worthwhile, steering toward one-shot structured answers.

## 5.5 Multi-turn state consistency and rule-drift constraints (added)

- Extend the challenge to multiple turns to test cross-turn rule reuse (humans forget, stateless scripts fail, weak models drift).
- See [chapter 09](09-multi-turn-rule-drift.md) for the rule-drift experiments and `session_state` scoring.

---

## Key points

- Anti-static-script: dynamic rules, polymorphic symbols, distractors.
- Machine-solvable yet human-hard: multi-hop mapping + check digit, semantic compression.
- Single metrics are easy to bypass; prefer combined constraints.

[← Previous: Machine traits](04-machine-traits-and-constraints.md) · [Back to overview](../README.md) · [中文](../cn/05-challenge-design-patterns.md) · [Next: Bot detectors →](06-generating-bot-detectors.md)
