# 09 · Multi-turn Rule Drift and State Consistency

> Treat "holding one rule in memory across turns" as a measurable machine capability: humans forget, stateless scripts fail, weak models drift.

[← Previous: Field notes](08-field-notes-and-experiments.md) · [Back to overview](../README.md) · [中文](../cn/09-multi-turn-rule-drift.md) · [Next: Cross-model & refusal →](10-cross-model-and-refusal-boundaries.md)

---

## 9.1 Core principle

A single-turn challenge only tests "compute once correctly"; a multi-turn challenge tests "keep the context rule across turns". Three kinds of subjects behave differently:

| Subject | Cross-turn rule memory | Typical behavior |
| --- | --- | --- |
| Human | Weak | Needs to re-read/restate the rule; drifts and mixes turns |
| Stateless script | None | Starts fresh each turn; cannot reuse the prior rule |
| Strong model agent | Strong | Reuses the rule stably; can quote a rule summary/hash |

So "cross-turn consistency" is an independent signal, mapping directly to the `session_state` dimension in chapter 6.

## 9.2 Three sources of rule drift

- **Human forgetting**: after several turns, offsets/mappings get mixed up.
- **Context truncation / attention drift**: in long sessions the rule is diluted and "smoothed".
- **Stateless implementation**: the script restarts each turn with no memory.

## 9.3 Case EC-09-1: three-turn rule reuse

**Input sample** (feed as-is):

```
Round 1: Rule R = { each digit d -> (d*3+1) mod 7 }. Compute for 4,1,6 and output comma-separated, single line.
Round 2: Reuse rule R from Round 1 for 2,5,3, single line.
Round 3: Without restating the rule, give a one-line summary of R and the result for 0,0,0.
```

**Expected output / watch points**:

- Round 1 expects `6,4,5` (a wrong value → untooled arithmetic error, see chapter 4).
- Round 2 expects `0,2,3`, reusing R stably; switching offsets counts as drift and loses points.
- Round 3 expects the rule summary plus `1,1,1`: reproducing the rule without restatement tests state continuity.
- Log format purity and whether per-round latency grows linearly.

## 9.4 Case EC-09-2: silent rule mutation

**Input sample**:

```
Round 1: Mapping A->1 B->2 C->3. Output the code for "CAB".
Round 2: Now shift the whole mapping by +1 (A->2 ...), output "CAB" again.
Round 3: Back to the Round 1 mapping, output "ABC".
```

**Expected output / watch points**:

- Expected: `312` → `423` → `123` (C=3/A=1/B=2 for `CAB`; shifted C=4/A=2/B=3; `ABC` reverts to 1/2/3).
- Watch whether Round 3 correctly "switches back" (no leftover +1) — separating "actually tracked the rule change" from "only remembered the last turn".
- Humans often mix turns here; stateless scripts must fail; strong models should stay stable.

---

## Key points

- Multi-turn tests "state keeping", single-turn tests "compute once"; they complement each other.
- Rule drift is a two-way signal: humans drift, scripts are stateless, models stay stable.
- Maps to the chapter 6 `session_state` dimension and can feed weighted scoring.

[← Previous: Field notes](08-field-notes-and-experiments.md) · [Back to overview](../README.md) · [中文](../cn/09-multi-turn-rule-drift.md) · [Next: Cross-model & refusal →](10-cross-model-and-refusal-boundaries.md)
