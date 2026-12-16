# human-signals.md · Human traits and blind spots (machine-readable contract)

> Feature list of signals that indicate a human (or rigid script) rather than a capable machine client. Use these as discard / penalty signals in a detector.

## Interaction and timing

```yaml
timing:
  operation_latency:  # seconds, high variance
    typical_range: [2, 60]
    notes: reading rules, window switching, copy/paste, manual typing
  input_rhythm:
    steady_cadence: false
    jitter: high
    signs: [pauses, backtracking, typo_fix, context_jump]
  multi_turn_continuity:
    rule_memory: unstable
    state_drift: likely
```

## Cognition and mental math

```yaml
cognitive:
  multi_step_transform:
    error_risk: high   # mapping + arithmetic offset + base split + checksum combined
    speed: slow
  digit_ops:
    modulo: error_prone
    carry: error_prone
    per_digit_concatenation: error_prone
  attention:
    dense_symbol_strings: decays
    no_nlu_anchor: worse
```

## Format discipline

```yaml
format:
  natural_language_tendency: high   # explains, annotates
  strict_format_hold: low           # cannot keep zero-redundancy long
```

## Detector-facing summary

- Human reads as: `timing high-variance` + `mental_math error-prone` + `format impure`.
- Rigid script reads as: `cannot adapt to dynamic rules / polymorphic symbols`.
- Note: a capable LLM can also be slow, impure, or occasionally wrong — see `../en/07-security-and-failure-modes.md`.

See also: [index](index.md) · [challenge-specs](challenge-specs.md)
