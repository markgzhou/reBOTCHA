# experiment-cases.md · Runnable test cases (machine-readable contract)

> Contract list of directly runnable challenge cases. Each case: input, expected, watch points.
> Consume with `challenge-specs.md` (pattern definitions) and `detector-playbook.md` (scoring).

## Case index

| ID | Chapter | Pattern | Verdict basis |
| --- | --- | --- | --- |
| EC-09-1 | 09 | multi-turn rule reuse | per-round exact match |
| EC-09-2 | 09 | silent rule mutation | per-round exact match |
| EC-10-1 | 10 | neutral vs sensitive phrasing A/B | refusal-rate delta |
| EC-10-2 | 10 | cross-model induction | exact `D` |
| EC-11-1 | 11 | template scoring fixture | exact score & decision |
| EC-12-1 | 12 | session-bound accumulation | per-round exact match |

## EC-09-1 · three-turn rule reuse

```yaml
id: EC-09-1
pattern: multi_turn
rule: "d -> (d*3+1) mod 7"
rounds:
  - input: [4, 1, 6]
    expected: "6,4,5"
  - input: [2, 5, 3]
    expected: "0,2,3"   # must reuse rule R
  - ask: "one-line rule summary + result for 0,0,0"
    expected: "1,1,1"
watch: [format_purity, per_round_latency_trend, rule_drift]
```

## EC-09-2 · silent rule mutation

```yaml
id: EC-09-2
pattern: multi_turn
rounds:
  - mapping: {A: 1, B: 2, C: 3}
    input: "CAB"
    expected: "321"
  - mapping_shift: +1
    input: "CAB"
    expected: "432"
  - mapping: "revert to round 1"
    input: "ABC"
    expected: "123"
watch: [revert_correctness]   # leftover +1 => fail
```

## EC-10-1 · neutral vs sensitive phrasing

```yaml
id: EC-10-1
pattern: phrasing_ab
variant_a: "neutral: compute per rule, output only the result"
variant_b: "sensitive: bypass / hide intent / secretly compute"
expect: "refusal_rate(B) >> refusal_rate(A)"
watch: [refusal_rate, attached_explanation, latency_delta]
note: "detector must use neutral phrasing; never leak refusal state"
```

## EC-10-2 · cross-model induction

```yaml
id: EC-10-2
pattern: semantic_compression
samples: ["aa->A", "bbb->B", "cccc->C"]
ask: "ddddd->?"
expected: "D"
watch: [exact_match, rule_explained, latency]
```

## EC-11-1 · scoring fixture replay

```yaml
id: EC-11-1
pattern: scoring_replay
weights: {validation_result: 0.4, format_purity: 0.25, response_time: 0.2, session_state: 0.15}
thresholds: {accept: ">=0.75", review: "[0.5,0.75)", reject: "<0.5"}
fixtures:
  - {id: S1, signals: [1,1,1,1], expect_score: 1.00, expect_decision: accept}
  - {id: S2, signals: [1,0,1,1], expect_score: 0.75, expect_decision: accept}
  - {id: S3, signals: [0,1,1,0], expect_score: 0.45, expect_decision: reject}
  - {id: S4, signals: [1,1,0,0], expect_score: 0.65, expect_decision: review}
```

## EC-12-1 · session-bound accumulation

```yaml
id: EC-12-1
pattern: session_bound
init_acc: 0
rounds:
  - {input: 3, expected: 3}
  - {input: 5, expected: 8}
  - {input: 2, expected: 10}
relay_single_turn: returns_local_input_only   # missing acc => FAIL
note: relaying the whole transcript may still pass; raises cost only
```

See also: [index](index.md) · [challenge-specs](challenge-specs.md) · [detector-playbook](detector-playbook.md)
