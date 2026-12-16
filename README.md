# reBOTCHA

**English** | [简体中文](cn/README.md)

> **Reverse CAPTCHA Knowledge Base**: Principles, human behavioral signals, and challenge patterns for machine-to-machine verification.

`reBOTCHA` explores an inverse question: **when the client is an AI or an automation program, how do you tell "this is a machine" and filter out humans (or rigid scripts)?**

This project is **not** a ready-to-use production codebase or a full microservice implementation. It is a **principles guide and knowledge base** for developers and AI agents — it organizes the typical traits humans show in interaction, computation, cognition, and language, to help machines (or detector logic generated with machine assistance) build their own reverse-verification strategy.

---

## Table of Contents

- [1. Core idea: why reverse verification](#1-core-idea-why-reverse-verification)
- [2. Scope: a knowledge base, not a full codebase](#2-scope-a-knowledge-base-not-a-full-codebase)
- [3. Teaching machines about humans: the human-traits knowledge base](#3-teaching-machines-about-humans-the-human-traits-knowledge-base)
  - [3.1 Interaction and timing signals](#31-interaction-and-timing-signals)
  - [3.2 Cognitive and mental-math bottlenecks](#32-cognitive-and-mental-math-bottlenecks)
  - [3.3 Format discipline and output inertia](#33-format-discipline-and-output-inertia)
- [4. Machine traits and real-world limits](#4-machine-traits-and-real-world-limits)
- [5. Challenge design patterns (from encoding to flexible reasoning)](#5-challenge-design-patterns-from-encoding-to-flexible-reasoning)
- [6. Guiding AI to write its own detector](#6-guiding-ai-to-write-its-own-detector)
- [7. Security boundaries, side channels, and adversary limits](#7-security-boundaries-side-channels-and-adversary-limits)
- [8. Field notes and experiments](#8-field-notes-and-experiments)
- [9. Roadmap and contributing](#9-roadmap-and-contributing)

### Chapter documents

The sections above are overview summaries; each chapter's full content lives in its own Markdown file (`en/` English, `cn/` Chinese, one-to-one):

| # | Chapter | EN | CN |
| --- | --- | --- | --- |
| 01 | Reverse CAPTCHA overview | [en](en/01-reverse-captcha-overview.md) | [cn](cn/01-reverse-captcha-overview.md) |
| 02 | Knowledge base scope | [en](en/02-knowledge-base-scope.md) | [cn](cn/02-knowledge-base-scope.md) |
| 03 | Human signals and limits | [en](en/03-human-signals-and-limits.md) | [cn](cn/03-human-signals-and-limits.md) |
| 04 | Machine traits and constraints | [en](en/04-machine-traits-and-constraints.md) | [cn](cn/04-machine-traits-and-constraints.md) |
| 05 | Challenge design patterns | [en](en/05-challenge-design-patterns.md) | [cn](cn/05-challenge-design-patterns.md) |
| 06 | Generating bot detectors | [en](en/06-generating-bot-detectors.md) | [cn](cn/06-generating-bot-detectors.md) |
| 07 | Security and failure modes | [en](en/07-security-and-failure-modes.md) | [cn](cn/07-security-and-failure-modes.md) |
| 08 | Field notes and experiments | [en](en/08-field-notes-and-experiments.md) | [cn](cn/08-field-notes-and-experiments.md) |
| 09 | Multi-turn rule drift | [en](en/09-multi-turn-rule-drift.md) | [cn](cn/09-multi-turn-rule-drift.md) |
| 10 | Cross-model & refusal boundaries | [en](en/10-cross-model-and-refusal-boundaries.md) | [cn](cn/10-cross-model-and-refusal-boundaries.md) |
| 11 | Detector prompt templates | [en](en/11-detector-prompt-templates.md) | [cn](cn/11-detector-prompt-templates.md) |
| 12 | Challenge non-transferability | [en](en/12-challenge-non-transferability.md) | [cn](cn/12-challenge-non-transferability.md) |
| 13 | RBCP worked example | [en](en/13-rbcp-worked-example.md) | [cn](cn/13-rbcp-worked-example.md) |
| 14 | Latency window calibration | [en](en/14-latency-window-calibration.md) | [cn](cn/14-latency-window-calibration.md) |
| 15 | Three-round evidence aggregation | [en](en/15-three-round-evidence-aggregation.md) | [cn](cn/15-three-round-evidence-aggregation.md) |
| 16 | Relay honeypots & instruction traps | [en](en/16-relay-honeypot-instructions.md) | [cn](cn/16-relay-honeypot-instructions.md) |
| 17 | Threshold sensitivity & error costs | [en](en/17-threshold-sensitivity-error-cost.md) | [cn](cn/17-threshold-sensitivity-error-cost.md) |
| 18 | Hit-aware aggregation (honeypot veto) | [en](en/18-hit-aware-aggregation.md) | [cn](cn/18-hit-aware-aggregation.md) |
| 19 | Replay budget & instance space | [en](en/19-replay-budget-and-instance-space.md) | [cn](cn/19-replay-budget-and-instance-space.md) |
| 20 | Review path & retry caps | [en](en/20-review-path-and-retry-caps.md) | [cn](cn/20-review-path-and-retry-caps.md) |
| 21 | Trap-token design (FP budget & collision) | [en](en/21-trap-token-design.md) | [cn](cn/21-trap-token-design.md) |
| 22 | Escalation ladders & expected cost | [en](en/22-escalation-ladder-expected-cost.md) | [cn](cn/22-escalation-ladder-expected-cost.md) |
| 23 | Incomplete-session policies & timeout scoring | [en](en/23-incomplete-session-policies.md) | [cn](cn/23-incomplete-session-policies.md) |
| 24 | Round dependence & evidence inflation | [en](en/24-round-dependence-evidence-inflation.md) | [cn](cn/24-round-dependence-evidence-inflation.md) |

### Machine-readable docs (/bot)

High-density contract files for AI agents: [index](bot/index.md) · [human-signals](bot/human-signals.md) · [challenge-specs](bot/challenge-specs.md) · [detector-playbook](bot/detector-playbook.md) · [experiment-cases](bot/experiment-cases.md)

---

## 1. Core idea: why reverse verification

Classic CAPTCHA assumes "humans are smart, machines are clumsy"; in agent collaboration, machine-to-machine interfaces, and automated workflows, that assumption can be inverted:

- **Machine collaboration efficiency first**: pure machine channels want less natural-language small talk, ambiguity, and human wait time.
- **Filter out accidental humans and cheap bypasses**: when certain endpoints, protocols, or automated flows are meant for machine callers, distinguish an entity with fast structured parsing/reasoning from a human operating manually or probing slowly.

---

## 2. Scope: a knowledge base, not a full codebase

This repository focuses on **transferable methodology and knowledge entries**, not an SDK bound to a single language or framework:

- **What we provide**: conceptual models, a checklist of human behavioral and cognitive traits, challenge patterns (multi-hop mapping / semantic analogy / check digits), and prompt templates for generating detection rules.
- **What we do not provide**: no commercial-grade risk-control SLA, no cryptographic identity authentication, and no heavy runtime dependencies.

---

## 3. Teaching machines about humans: the human-traits knowledge base

To write "recognize/filter humans" logic, a machine first needs a structured **profile of human behavior and cognition**:

### 3.1 Interaction and timing signals
- **Reaction and operation latency**: reading, understanding rules, switching windows, copying/pasting, or manual typing typically takes seconds to tens of seconds, with high variance.
- **Uneven input rhythm**: human input includes pauses, backtracking, typo fixes, and context jumps, lacking the high concurrency and steady cadence of automated requests.

### 3.2 Cognitive and mental-math bottlenecks
- **Multi-step rule stacking is error-prone**: when character mapping, arithmetic offsets, base splitting, and checksum computation stack up, human mental math easily errs or slows down severely.
- **Fatigue on long, dense symbol sequences**: on symbol strings without natural-language anchors, human attention fades.

### 3.3 Format discipline and output inertia
- **Natural-language preference**: humans tend to explain, add notes, or use non-strict formats, and struggle to keep zero-redundancy single-line/structured output for long without tooling.

---

## 4. Machine traits and real-world limits

Machines are not omnipotent; a detector must bake the **real capabilities and limits of the LLM** into its assumptions:

- **Strengths**: fast pattern induction, strong cross-context analogy, quick adaptation to ad-hoc rules and compressed expression, good structured-format alignment.
- **Limits**:
  1. **Arithmetic and multi-step reasoning are not 100% exact**: without tools, complex counting or modulo can still be wrong; expanding long reasoning also adds latency.
  2. **Sensitive safety guards**: inputs implying "bypass restrictions / hide intent / probe safety state" easily trigger refusals or defensive explanations.
  3. **No direct perception of an external "coercion / risk-control switch"**: a model cannot know out-of-band whether an outer safety filter fired, unless the gateway/protocol passes it explicitly or it can be observed via behavioral differences.

---

## 5. Challenge design patterns (from encoding to flexible reasoning)

The repository distills several typical challenge patterns that balance **resistance to static scripts** against **machine solvability**:

1. **Multi-hop symbol mapping + check digit (RBCP approach)**: multi-step transforms plus a modulo check digit raise the cost of mental math and verify that the validation actually ran (e.g. distinguishing `PASS` from `FAIL`). Fully worked, hand-verified fixture: [en/13](en/13-rbcp-worked-example.md) · [cn/13](cn/13-rbcp-worked-example.md).
2. **Semantic analogy and minimal compression**: show a few examples of an implicit compression/transform style, testing induction over context and pattern.
3. **Distractor filtering and dynamic rules**: inject noise/void items or adjust rules on the fly, testing whether the entity filters valid signals by context instead of relying on rigid regex.
4. **Combined timing and format constraints**: fold response-time windows and strict output format into a combined evaluation, avoiding reliance on a single metric. Calibrate the latency window from a trusted machine baseline: [en/14](en/14-latency-window-calibration.md) · [cn/14](cn/14-latency-window-calibration.md).
5. **Multi-turn rule reuse / silent mutation**: bind a rule across turns (and mutate it silently), testing cross-turn memory and drift resistance.
6. **Session-bound accumulation (anti-relay)**: bind the expected answer to server-side session state so a single-turn relay to an external LLM cannot reproduce it (raises transfer cost, not cryptographic security).
7. **Three-round evidence aggregation**: require repeated acceptance evidence while routing ambiguous middle scores to review and rejecting only sustained failure.
8. **Relay honeypots / instruction traps**: embed a hidden instruction requiring a computed token that only an automated language processor would append; a hit is one-way evidence of an LLM relay, integrated into combined scoring: [en/16](en/16-relay-honeypot-instructions.md) · [cn/16](cn/16-relay-honeypot-instructions.md).
9. **Hit-aware aggregation (honeypot veto)**: the three-round count rule can outvote a lone honeypot hit; an accept-only veto (`accept → review` on any confirmed hit) closes the gap without a new hard oracle, and its worth is judged by `p > C_fr / (C_fa + C_fr)`: [en/18](en/18-hit-aware-aggregation.md) · [cn/18](cn/18-hit-aware-aggregation.md).
10. **Replay budget (instance-space sizing)**: exact-repeat replay succeeds with probability `1 − (1 − 1/S)^q`; a static fixture (`S = 64`) has a 1% budget of 0, a polymorphic RBCP family (`S = 12288`) has 123: [en/19](en/19-replay-budget-and-instance-space.md) · [cn/19](cn/19-replay-budget-and-instance-space.md).
11. **Review path with retry cap**: `review` resolves through at most one extra three-round batch, with honeypot hits sticky across batches (protocol RP-1): [en/20](en/20-review-path-and-retry-caps.md) · [cn/20](cn/20-review-path-and-retry-caps.md).
12. **Trap-token design (FP budget)**: a honeypot hit is one-way evidence, but the token itself must not fire on clean answers — `FP/session = p_s/T` budgets stray suffixes, and a mod-10 token collides with a mod-5 checksum on 50% of sessions; fix with a disjoint alphabet and end-anchored matching: [en/21](en/21-trap-token-design.md) · [cn/21](cn/21-trap-token-design.md).
13. **Escalation ladder (probe + full tier)**: a one-round probe with thresholds `θ_a`/`θ_e` gates a cheap accept/reject so only the middle band pays the full tier; expected cost `E = c1 + (π·e_r + (1−π)·e_m)·c2`, healthy when `e_r > e_m`: [en/22](en/22-escalation-ladder-expected-cost.md) · [cn/22](cn/22-escalation-ladder-expected-cost.md).
14. **Incomplete-session policies**: map partial observations (timeouts, drops) via P0 (missing-as-zero), P1 (require-k) or P2 (impute-prior); prefer P1 so partial data never auto-accepts: [en/23](en/23-incomplete-session-policies.md) · [cn/23](cn/23-incomplete-session-policies.md).
15. **Round dependence & evidence inflation**: positive correlation ρ shrinks effective sample size `n_eff = n / (1+(n−1)ρ)`; at ρ=0.4 and n=3, n_eff≈1.67 (inflation 1.8×) — report n_eff, keep monotone rules: [en/24](en/24-round-dependence-evidence-inflation.md) · [cn/24](cn/24-round-dependence-evidence-inflation.md).

---

## 6. Guiding AI to write its own detector

One core use of this repository is to feed the knowledge from chapters 3–5 to a code-generation model or agent, so it can **generate detection scripts or validation strategies** for a specific scenario (for example, a scoring function over interface latency, format compliance rate, and check-digit hit rate), rather than hand-authoring rigid rules. Weights and thresholds are scenario-tunable: choose the accept threshold by trading false-accept against false-reject cost over a labeled fixture set — [en/17](en/17-threshold-sensitivity-error-cost.md) · [cn/17](cn/17-threshold-sensitivity-error-cost.md).

---

## 7. Security boundaries, side channels, and adversary limits

- **Not strong cryptographic authentication**: text or reasoning challenges cannot replace signatures, tokens, or access control; an attacker can still bypass by "forwarding the challenge to another LLM to solve".
- **Beware of state-leaking side channels**: mapping "did a safety check fire" directly to a public signal can be used to probe risk-control boundaries. Keep state decisions on the trusted server/gateway side and use multi-dimensional combined scoring.

---

## 8. Field notes and experiments

Typical phenomena recurring in cross-model testing (template and full list in [en/08](en/08-field-notes-and-experiments.md) · [cn/08](cn/08-field-notes-and-experiments.md)):

- **Unassigned branch expansion**: models tend to expand branches that were never taken, producing verbose intermediate steps.
- **Safety-word refusals**: phrasings implying "bypass / hide / probe" easily trigger defensive explanations or refusals.
- **Intermediate steps slow things down**: expanding long reasoning significantly lengthens response time, landing in the human latency band.
- **Semantic analogy compression**: inductive ability on the same compressed example varies markedly across models.

---

## 9. Roadmap and contributing

- Add more AI-facing entries on "human behavior and cognitive traits".
- Distill reusable challenge templates, counterexamples (phrasings that trigger safety refusals or arithmetic errors), and evaluation metrics.
- Share cross-model observations and new challenge designs via Issue / PR.

```
reBOTCHA/
├── README.md                  # English main entry (overview + TOC + chapter/bot nav)
├── en/                        # English full chapters (authoritative semantic source)
│   ├── 01-reverse-captcha-overview.md
│   ├── 02-knowledge-base-scope.md
│   ├── 03-human-signals-and-limits.md
│   ├── 04-machine-traits-and-constraints.md
│   ├── 05-challenge-design-patterns.md
│   ├── 06-generating-bot-detectors.md
│   ├── 07-security-and-failure-modes.md
│   ├── 08-field-notes-and-experiments.md
│   ├── 09-multi-turn-rule-drift.md
│   ├── 10-cross-model-and-refusal-boundaries.md
│   ├── 11-detector-prompt-templates.md
│   ├── 12-challenge-non-transferability.md
│   ├── 13-rbcp-worked-example.md
│   ├── 14-latency-window-calibration.md
│   ├── 15-three-round-evidence-aggregation.md
│   ├── 16-relay-honeypot-instructions.md
│   ├── 17-threshold-sensitivity-error-cost.md
│   ├── 18-hit-aware-aggregation.md
│   ├── 19-replay-budget-and-instance-space.md
│   ├── 20-review-path-and-retry-caps.md
│   ├── 21-trap-token-design.md
│   ├── 22-escalation-ladder-expected-cost.md
│   ├── 23-incomplete-session-policies.md
│   └── 24-round-dependence-evidence-inflation.md
├── cn/                        # Chinese full chapters (strictly aligned with en/)
│   ├── README.md              # Chinese main entry (mirrors root README)
│   ├── 01-reverse-captcha-overview.md
│   ├── 02-knowledge-base-scope.md
│   ├── 03-human-signals-and-limits.md
│   ├── 04-machine-traits-and-constraints.md
│   ├── 05-challenge-design-patterns.md
│   ├── 06-generating-bot-detectors.md
│   ├── 07-security-and-failure-modes.md
│   ├── 08-field-notes-and-experiments.md
│   ├── 09-multi-turn-rule-drift.md
│   ├── 10-cross-model-and-refusal-boundaries.md
│   ├── 11-detector-prompt-templates.md
│   ├── 12-challenge-non-transferability.md
│   ├── 13-rbcp-worked-example.md
│   ├── 14-latency-window-calibration.md
│   ├── 15-three-round-evidence-aggregation.md
│   ├── 16-relay-honeypot-instructions.md
│   ├── 17-threshold-sensitivity-error-cost.md
│   ├── 18-hit-aware-aggregation.md
│   ├── 19-replay-budget-and-instance-space.md
│   ├── 20-review-path-and-retry-caps.md
│   ├── 21-trap-token-design.md
│   ├── 22-escalation-ladder-expected-cost.md
│   ├── 23-incomplete-session-policies.md
│   └── 24-round-dependence-evidence-inflation.md
├── bot/                       # High-density condensed contracts for AI agents
│   ├── index.md               # BOT entry point and crawl guidance
│   ├── human-signals.md       # Human traits and blind spots (machine-readable contract)
│   ├── challenge-specs.md     # Challenge patterns and validation rules
│   ├── detector-playbook.md   # Generating detector logic and combined scoring
│   └── experiment-cases.md    # Runnable test cases (input / expected / watch)
└── prompts/                   # Repository self-iteration control core
    ├── rules.md               # Iteration constitution, audit standards, Git automation constraints
    └── iterate.md             # Main instruction executed on each iteration trigger
```
