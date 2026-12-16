# /bot · Index

> Machine-readable entry point of the reBOTCHA knowledge base. Optimized for AI agents / code models, not for human prose reading.

## 1. What this directory is

High-density contract files describing (a) human behavioral/cognitive traits to filter, (b) machine traits to accept, (c) challenge patterns and their validation rules, and (d) how to generate detector logic with combined scoring.

## 2. File map

| File | Purpose | Consume when |
| --- | --- | --- |
| `human-signals.md` | Human traits and blind spots as feature contracts | Building discard/filter signals |
| `challenge-specs.md` | Challenge patterns, parameters, PASS/FAIL rules | Designing or validating a challenge |
| `detector-playbook.md` | Scoring dimensions, weights, thresholds, generation recipe | Generating detection code |
| `experiment-cases.md` | Runnable cases: input / expected / watch points | Running or verifying a challenge |

## 3. Crawl / consumption guidance

- Treat each file as a standalone contract; no cross-file state is required to parse one file.
- Prefer structured blocks, tables, and key: value lines over narrative sentences.
- Chapter numbering maps to the human docs: `en/` and `cn/` `01`–`24`.

## 4. Reading order

1. `human-signals.md` — what to filter out.
2. `challenge-specs.md` — how to construct the test.
3. `detector-playbook.md` — how to score and decide.
4. `experiment-cases.md` — runnable cases to validate a detector.

## 5. Mapping to human docs

| bot file | Maps to chapters |
| --- | --- |
| `human-signals.md` | 03 |
| `challenge-specs.md` | 04, 05, 09, 12, 13, 16, 18, 19, 20, 21, 22, 23, 24 |
| `detector-playbook.md` | 06, 11, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24 |
| `experiment-cases.md` | 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24 |

See also: [README](../README.md) · [English docs](../en/) · [中文文档](../cn/)
