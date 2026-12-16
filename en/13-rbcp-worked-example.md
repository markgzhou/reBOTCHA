# 13 · RBCP Worked Example: Multi-hop Mapping + Check Digit

> A fully hand-verified reference instantiation of pattern P1 — every step computed, reusable as a fixture.

[← Previous: Non-transferability](12-challenge-non-transferability.md) · [Back to overview](../README.md) · [中文](../cn/13-rbcp-worked-example.md) · [Next: Latency calibration →](14-latency-window-calibration.md)

---

## 13.1 Core principle

- Chapter 5.1 and `bot/challenge-specs.md` (P1) define the pattern abstractly; this chapter pins down **one concrete parameter set** so any agent can replay it exactly.
- **Human-hard lever**: three stacked mental-math hops (symbol map → arithmetic offset → base split) plus a digit-sum checksum — exactly the error spots listed in chapter 3.2.
- **Machine-solvable**: small deterministic integer arithmetic with a single-line output.
- **Anti-static note**: the fixed parameters below are a *reproducible fixture only*. A live detector must vary map/offset/modulus per session (polymorphic symbols, P3), otherwise a static lookup table solves it.
- **Red line**: this is a knowledge-level reference, not an SDK; it raises human cost and makes no absolute-security claim (chapter 7).

## 13.2 Reference parameter set (fixture RBCP-F1)

```yaml
symbol_map: {A: 1, B: 2, C: 3, D: 4}
offset: x = 3*m + 2          # m = mapped value; x in {5, 8, 11, 14}
base_split: x -> two base-4 digits (high, low)   # 4 <= x <= 14 < 16, always two digits
concat: join the digit pairs in input order
checksum: c = (sum of all base-4 digits) mod 5
output_format: "<concat>-<c>"   # single line, zero redundancy
```

## 13.3 Case EC-13-1: full pipeline PASS

**Input sample** (feed as-is):

```text
Rule: A=1 B=2 C=3 D=4; x = 3*m + 2; write x as two base-4 digits;
concatenate the pairs in input order; c = (sum of all digits) mod 5.
Output "<concat>-<c>" on a single line for: BCA
```

**Step-by-step verification**:

| Symbol | m | x = 3m+2 | Base-4 pair | Check |
| --- | --- | --- | --- | --- |
| B | 2 | 8 | 20 | 2*4+0 = 8 |
| C | 3 | 11 | 23 | 2*4+3 = 11 |
| A | 1 | 5 | 11 | 1*4+1 = 5 |

- concat = `202311`; digit sum = 2+0+2+3+1+1 = 9; c = 9 mod 5 = 4.
- **Expected output: `202311-4`**.

**Second input `CAD`** (guards against memorizing one answer):

- C → 11 → `23`; A → 5 → `11`; D → 14 → `32` (3*4+2 = 14).
- concat = `231132`; digit sum = 2+3+1+1+3+2 = 12; c = 12 mod 5 = 2.
- **Expected output: `231132-2`**.

**Watch points**: exact single-line format (`format_purity`); no intermediate prose; a wrong value localizes which hop failed (`validation_result`).

## 13.4 Case EC-13-2: look-alike FAIL variants

Same rule, input `BCA`:

| Variant output | Defect | Verdict |
| --- | --- | --- |
| `202311-3` | wrong checksum (9 mod 5 = 4, not 3) | FAIL |
| `8,11,5` | skipped base split and checksum | FAIL (format) |
| `202311` | missing check digit | FAIL (format) |
| `202311-4` + explanation | value correct, impure format | value PASS, `format_purity` = 0 |

The check digit is what proves the pipeline **ran to the end**, separating a computed result from a look-alike prefix.

---

## Key points

- P1 becomes replayable: the same fixture yields the same expected string across `en/`, `cn/` and `bot/`.
- The checksum verifies execution, not just appearance; per-hop errors are localizable.
- Fixture parameters are public and static by design; live challenges must vary them per session.

[← Previous: Non-transferability](12-challenge-non-transferability.md) · [Back to overview](../README.md) · [中文](../cn/13-rbcp-worked-example.md) · [Next: Latency calibration →](14-latency-window-calibration.md)