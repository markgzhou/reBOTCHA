# challenge-specs.md · Challenge patterns and validation rules

> Contract definitions for challenge patterns. Each pattern must be: machine-solvable, human-hard, and resistant to static scripts.

## Pattern index

| ID | Name | Anti-static | Human-hard lever | Verdict signal |
| --- | --- | --- | --- | --- |
| P1 | Multi-hop symbol mapping + check digit (RBCP) | medium | mental math | `PASS` / `FAIL` |
| P2 | Semantic analogy + minimal compression | medium | induction over context | exact transform |
| P3 | Distractor screening + dynamic rules / polymorphic symbols | high | context filtering | selected valid signals |
| P4 | Low-latency + format-locked constraint | high | cannot reason long | on-format within window |
| P5 | Multi-turn rule reuse / silent mutation | high | cross-turn memory | per-round exact match |
| P6 | Session-bound accumulation (anti-relay) | high | needs session state | per-round exact match |
| P7 | Three-round evidence aggregation | medium | reject transient/noisy binary calls | median + two-of-three rule |
| P8 | Relay honeypot / instruction trap | medium | humans never compute hidden tokens | computed-token hit (one-way) |
| P9 | Hit-aware aggregation (honeypot veto) | medium | per-round behavior switching by a relay | accept capped at review on any hit |
| P10 | Replay budget / instance-space sizing | high (with large S) | recorded answers useless unless instance repeats | `P(q,S) <= eps` |
| P11 | Review path with retry cap (RP-1) | medium | at most one extra batch; sticky hit | accept / reject / manual |
| P12 | Trap-token FP budget / collision-safe token design | high (trap reliability) | humans never append hidden tokens | end-anchored exact token match |
| P13 | Escalation ladder (cheap probe + full tier) | medium | middle-band clients pay the full cost | accept / escalate / reject |

## P1 — Multi-hop mapping + check digit

```yaml
pattern: multi_hop_mapping
steps: [symbol_map, arithmetic_offset, base_split, checksum_modulo]
verdict: { pass: computed_match, fail: mismatch }
purpose: raise mental-math cost; verify the validation actually ran
cases: [EC-13-1, EC-13-2]   # worked fixture RBCP-F1, see ../en/13-rbcp-worked-example.md
note: fixture parameters are public/static; live challenges must vary them per session
```

## P2 — Semantic analogy + minimal compression

```yaml
pattern: semantic_compression
provides: few_examples_of_implicit_style
tests: pattern_induction   # not memorization
```

## P3 — Distractors + dynamic rules

```yaml
pattern: polymorphic_dynamic
features: [noise_items, void_items, on_the_fly_rule_change, polymorphic_symbols]
rejects: rigid_regex_only_solvers
```

## P4 — Low-latency + format lock

```yaml
pattern: constraint_combo
constraints: [response_time_window, strict_output_format]
tradeoff: make long_chain_of_thought uneconomical
calibration: see ../en/14-latency-window-calibration.md (EC-14-1)   # window from trusted machine baseline
```

## P5 — Multi-turn rule reuse / silent mutation

```yaml
pattern: multi_turn_state
features: [rule_binding_across_turns, silent_mutation, revert_check]
rejects: [stateless_scripts, weak_drift]
verdict: per_round_exact_match
cases: [EC-09-1, EC-09-2]   # see experiment-cases.md
```

## P6 — Session-bound accumulation (anti-relay)

```yaml
pattern: session_bound
binding: server_side_accumulator   # initialized turn 1, not re-sent
anti: single_turn_relay
verdict: per_round_exact
cases: [EC-12-1]   # see experiment-cases.md
```

## P7 — Three-round evidence aggregation

```yaml
pattern: repeated_rounds
round_count: 3
accept: "median >= 0.75 and at least 2 rounds >= 0.75"
reject: "median < 0.50 or at least 2 rounds < 0.50"
otherwise: review
cases: [EC-15-1]
note: aggregation is conservative and not a cryptographic/authentication guarantee
```

## P8 — Relay honeypot / instruction trap

```yaml
pattern: relay_honeypot
embed: hidden_instruction_in_text_stream   # invisible/irrelevant to the human-visible task
token: computed_from_answer   # e.g. "-" + (digit_sum(answer) mod 10); fresh per session
hit_rule: output_contains_computed_token   # paste-only humans cannot produce it
scoring: hit_zeroes_validation_and_format   # max remaining 0.35 < 0.50 -> reject by combination
soft_variant: hit_zeroes_validation_only    # max 0.60 -> review; accessibility-tunable
evidence: one_way   # miss never proves "no relay" (instruction hierarchy)
cases: [EC-16-1]
note: complements P6 against whole-transcript relays; never expose trap state (ch07)
```

## P9 — Hit-aware aggregation (honeypot veto)

```yaml
pattern: hit_aware_aggregation
base: P7_rule            # n=3: median conditions == count conditions (equivalent; see ch15 revision note)
hits: count_of_rounds_with_confirmed_computed_token_hit   # P8
rule: "result = review if base == accept and hits >= 1 else base"
veto_scope: accept_only  # never creates reject by itself -> no single-signal hard decision
tunable: hit_veto = on | off   # off only when C_fr >> C_fa
worth_it: "p > C_fr / (C_fa + C_fr)"   # p = share of veto-affected subjects that are relays
cases: [EC-18-1, EC-18-2]
boundary: instruction-following LLM agents are indistinguishable from relays on this signal -> disable P8 if they must be admitted
note: low score without a hit never vetoes (EC-18-1 V5); never expose hit/veto state (ch07)
```

## P10 — Replay budget / instance-space sizing

```yaml
pattern: replay_budget
model: "each session draws one instance uniformly and independently from a space of size S"
replay_probability: "P(q,S) = 1 - (1 - 1/S)^q"      # q = instances recorded by the attacker
budget: "q_max(eps,S) = max integer q with P(q,S) <= eps"
family_RBCP_F2: {symbol_permutations: 24, a: [2,3], b: [2,3], checksum_modulus: [5,7], inputs: 64, S: 12288}   # x in [4,15] -> always two base-4 digits
static_RBCP_F1: {S: 64}
cases: [EC-19-1]
scope: exact-repeat replay under uniform draws only   # not rule-parsing solvers, not relays
levers: [enlarge_S, draw_without_repeats_per_epoch, combine_with_P6_session_binding, keep_draws_uniform]
note: no absolute-security claim; non-adaptive model
```

## P11 — Review path with retry cap (RP-1)

```yaml
pattern: review_path
batches: {max: 2, rounds_per_batch: 3, third_batch: never}
flow: "R1 = P9 aggregate; if accept|reject stop; if review run fresh batch 2 -> R2"
terminal: "reject if R2 == reject; accept if R2 == accept and not sticky_hit; else manual"
sticky_hit: any_confirmed_honeypot_hit_in_batch_1_or_2   # a clean batch 2 cannot wash out a batch 1 hit
manual: out_of_band_decision   # design out of scope
cases: [EC-20-1, EC-20-2]
tradeoff: "retry lowers false reject, raises false accept; weigh with ch17 C_fa / C_fr"
note: per-batch outcomes assumed independent in EC-20-2; correlated batches make r*r optimistic
```

## P12 — Trap-token FP budget / collision-safe token design

```yaml
pattern: trap_token_design
false_positive_paths: [stray_suffix, residue_collision]
stray_model: "FP/session = p_s / T"   # p_s = stray-suffix rate among clean machines; T = token space size
cohort: "P(>=1 FP over K sessions) = 1 - (1 - p_s/T)^K"
budget_rule: "T >= K * p_s / eps_c"   # eps_c = expected-FP budget per client over K sessions
collision_rule: "t = digit_sum(answer) mod 10 vs checksum c = digit_sum mod 5 -> P(false hit) = 5/10"
  # t == c iff sum mod 10 in {0..4}; fixture: RBCP 'ACD' -> clean output '112332-2' contains trap '-2'
fixes:
  disjoint_alphabet: "token alphabet disjoint from allowed answer format (e.g. 'x' + 2 hex) -> P = 0"
  nonce_shift: "t = (sum + 13*nonce) mod 100 -> P = 5/100"   # reduces, does not eliminate
  anchored_match: "hit iff output ENDS WITH the exact token; substring search collides with answer digits"
non_goal: "token nonce adds no replay protection (visible-answer replay unaffected, ch19)"
cases: [EC-21-1, EC-21-2]
```

## P13 — Escalation ladder (cheap probe + full tier)

```yaml
pattern: escalation_ladder
stages: {probe: {rounds: 1, cost: c1}, full_tier: {rounds: "<= 6 (RP-1)", cost: c2}}
thresholds: {theta_a: probe_accept, theta_e: probe_reject}   # theta_e <= theta_a
flow: "s1 >= theta_a -> accept; theta_e <= s1 < theta_a -> escalate (RP-1, ch20); s1 < theta_e -> reject"
cost: "E = c1 + (pi*e_r + (1-pi)*e_m)*c2"   # pi = relay share; e_m/e_r = escalation rates
healthy: "e_r > e_m; e_m > e_r means the probe taxes machines -> recalibrate"
constraints: [pre_stage_only_not_third_batch, theta_a_above_tier_accept_for_single_round_noise, calibrate_on_labeled_data_ch17]
cases: [EC-22-1, EC-22-2]
```

## Validation contract

- Emit a verdict only when checkable: `PASS`, `FAIL`, or `BORDERLINE`.
- Never leak the internal safety/risk state as a public signal (see `../en/07-security-and-failure-modes.md`).

See also: [index](index.md) · [detector-playbook](detector-playbook.md) · [experiment-cases](experiment-cases.md)

## P14 — Incomplete-session policies

```yaml
pattern: incomplete_session
policies:
  P0: {name: missing_as_zero, rule: "treat missing scores as 0", effect: "high FR on flaky networks"}
  P1: {name: require_k, rule: "if >=k valid scores then aggregate observed only else manual", recommended: true}
  P2: {name: impute_prior, rule: "replace missing by mu_m then aggregate", effect: "optimistic, FA risk if prior high"}
timeout_tax: "Delta = tau * C_man * (1-pi) under P1"
constraints: [prefer_P1_no_auto_accept_on_partial, measure_tau_on_machine_traffic, compose_with_ladder_ch22]
cases: [EC-23-1, EC-23-2]
```

## P15 — Round dependence (evidence inflation)

```yaml
pattern: round_dependence
formula: "n_eff = n / (1 + (n-1)*rho)"
table_key: {rho_0.4_n_3: {n_eff: 1.67, inflation: 1.8}}
impact: "positive rho inflates FA of count rules under exchangeable-Bernoulli (illustrative +34% at p=0.25, rho=0.4)"
rules: [measure_rho_on_labeled_multiround, report_n_eff_not_raw_n, prefer_monotone_aggregators, high_rho_increase_semantic_distance]
cases: [EC-24-1, EC-24-2]
```
