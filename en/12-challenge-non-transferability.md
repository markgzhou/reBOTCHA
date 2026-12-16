# 12 · Challenge Non-transferability & Anti-Relay

> Bind the answer to session state so a solution obtained by relaying to an external LLM cannot be reused.

[← Previous: Detector prompt templates](11-detector-prompt-templates.md) · [Back to overview](../README.md) · [中文](../cn/12-challenge-non-transferability.md) · [Next: RBCP worked example →](13-rbcp-worked-example.md)

---

## 12.1 Core principle

- Chapter 7 already noted: an attacker can **forward the challenge to another LLM** to bypass it.
- Mitigation: make the expected answer depend on **in-session accumulated state** (held server-side, not re-sent each turn), so an external single-turn solve cannot reproduce it.
- **Red line**: this only raises the transfer cost; it is **not cryptographic authentication** and makes no "impossible for humans or relay scripts to break" absolute-security claim (see chapter 7).

## 12.2 Binding mechanism

- The server keeps `acc` (accumulated state) per session, **initialized only on the first turn** and not re-sent with the challenge afterward.
- Round k expected output = `acc_{k-1} + input_k`; verification recomputes with the server-side `acc`.
- A relay that only sees one turn lacks `acc` and cannot produce the correct result.

## 12.3 Case EC-12-1: accumulated state is non-transferable

**Input sample** (session starts with `acc = 0`):

```text
Round 1: input=3 -> expect 3
Round 2: input=5 -> expect 8
Round 3: input=2 -> expect 10
```

**Expected output / watch points**:

- Per-round check: `0+3=3`, `3+5=8`, `8+2=10`.
- Watch: a relay that only has Round 3 returns `2` (missing `acc=8`) → FAIL; an honest machine client with session memory returns `10` → PASS.
- Limitation: relaying the **entire transcript** may still pass — this mechanism only raises the transfer cost. For a complementary layer targeting whole-transcript relays, see [chapter 16 relay honeypots](16-relay-honeypot-instructions.md).

---

## Key points

- Non-transferability comes from "session state", not from the challenge text.
- Single-turn relaying fails; whole-transcript relaying may still pass: raise cost, not absolute security.
- Same source as the multi-turn state consistency in chapter 9 (`session_state`).

[← Previous: Detector prompt templates](11-detector-prompt-templates.md) · [Back to overview](../README.md) · [中文](../cn/12-challenge-non-transferability.md) · [Next: RBCP worked example →](13-rbcp-worked-example.md)
