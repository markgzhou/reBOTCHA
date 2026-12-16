# detector-playbook.md · Generating detector logic and combined scoring

> Recipe for turning the knowledge base into a scoring/validation strategy. Consume together with `human-signals.md` and `challenge-specs.md`.

## 1. Inputs to provide a code model / agent

- This contract set (`/bot/*`).
- Business constraints: `entry_type`, `allowed_latency_window`, `required_output_format`.
- Desired output: a scoring function, not hard-coded rules.

## 2. Scoring dimensions

```yaml
signals:
  validation_result:   # PASS/FAIL vs expected
    weight: 0.4
  format_purity:       # zero-redundancy, on-format
    weight: 0.25
  response_time:       # falls in machine-expected window
    weight: 0.2
    detail:
      calibration: "T1 = max(trusted_machine_baseline); T2 = 5*T1"   # scenario-tunable, see ch14 / EC-14-1
      signal: "1 if t<=T1; 1-(t-T1)/(T2-T1) if T1<t<T2; 0 if t>=T2"
      bound: max_penalty_equals_weight   # time alone can never reject
  session_state:       # cross-turn rule memory & continuity
    weight: 0.15
    detail:
      rule_drift: penalty_if_inconsistent   # see P5 / EC-09-*
      round_latency_trend: flat_is_better
```

## 3. Decision model

```yaml
decision:
  type: weighted_sum
  thresholds: { accept: ">= 0.75", review: "[0.5, 0.75)", reject: "< 0.5" }
  tunable: true   # weights/thresholds must be scenario-adjustable
```

## 3.1 Three-round aggregation

```yaml
aggregation:
  round_count: 3
  median: sorted_round_scores[1]
  reject: "median < 0.50 or count(score < 0.50) >= 2"
  accept: "median >= 0.75 and count(score >= 0.75) >= 2"
  otherwise: review
  fixture: EC-15-1
```

## 3.2 Relay honeypot integration

```yaml
honeypot:
  trigger: computed_trap_token_present   # see P8 / EC-16-1; token derived from answer, fresh per session
  on_hit: { validation_result: 0, format_purity: 0 }   # max score 0.35 -> reject by combination
  soft_variant: { validation_result: 0 }               # max score 0.60 -> review (accessibility)
  evidence: one_way   # no hit never proves absence of relay
  aggregation: hit_round_score_feeds_ch15_median_and_counts   # baseline; see 3.4 for the accept-only veto added in iter #6
```

## 3.4 Hit-aware aggregation (honeypot veto)

```yaml
hit_aware_aggregation:
  base: section_3.1_rule   # for n=3 the median and count conditions are equivalent (ch15 revision note)
  hits: rounds_with_confirmed_computed_token_hit
  rule: "if base == accept and hits >= 1: review; else: base"
  scope: accept_only        # reject/review pass through; no new hard oracle
  soft_variant: hit_round_cap_0.60   # not < 0.50, so the veto is what prevents accept
  tunable: hit_veto = on|off
  worth_it: "p > C_fr / (C_fa + C_fr)"   # A: 1/101 ~ 0.0099; B: 100/101 ~ 0.9901 (ch17 costs)
  low_score_without_hit: no_veto
  fixtures: [EC-18-1, EC-18-2]
```

## 3.5 Replay budget (instance-space sizing)

```yaml
replay_budget:
  replay_probability: "1 - (1 - 1/S)^q"        # uniform, independent draws; exact-repeat replay only
  q_max: "max q with P(q,S) <= eps"
  static_fixture_S64: {q_max_eps_0.01: 0, q_max_eps_0.05: 3}
  polymorphic_family_S12288: {q_max_eps_0.01: 123, q_max_eps_0.05: 630}
  rule: choose S so q_max covers the expected observable sessions; recompute after any parameter-range change
  fixture: EC-19-1
```

## 3.6 Review path (RP-1)

```yaml
review_path:
  max_batches: 2           # never a third batch
  batch2_only_if: R1 == review
  terminal: "reject if R2 == reject; accept if R2 == accept and no hit in either batch; else manual"
  sticky_hit: true
  illustrative_rates: {machine_auto_accept: "0.90 -> 0.972", relay_auto_accept: "0.02 -> 0.0236", machine_expected_rounds: 3.24}
  fixtures: [EC-20-1, EC-20-2]
```

## 3.7 Trap-token design (FP budget)

```yaml
trap_token:
  fp_budget: "FP/session = p_s / T; choose T >= K*p_s/eps_c"   # p_s = measured stray-suffix rate
  token_space: "prefer 2 hex chars (T=256): 25.6x fewer FPs than 1 digit at zero relay cost"
  collision_check: "never derive the token from the same residue class as a visible checksum (mod10 token vs mod5 checksum -> 50% false hits, EC-21-2)"
  format: "disjoint alphabet (letters vs digits) + end-anchored exact match"
  fixtures: [EC-21-1, EC-21-2]
  note: "token design bounds the FP rate, not the relay catch rate; a token nonce adds no replay protection"
```

## 3.8 Escalation ladder (probe + full tier)

```yaml
escalation_ladder:
  probe: {rounds: 1, cost: c1}
  flow: "accept if s1 >= theta_a; escalate if theta_e <= s1 < theta_a; reject if s1 < theta_e"
  thresholds: {theta_a: "above the full-tier accept threshold (single-round noise)", theta_e: "below the tier reject band"}
  cost: "E = c1 + (pi*e_r + (1-pi)*e_m)*c2"
  sweep_result: "ch17 fixture, c1=1 c2=6: cost scenario A prefers L4(0.80/0.65) = 135; scenario B prefers L2(0.75/0.50) = 36"
  warning: "e_m > e_r -> probe misconfigured (taxes machines); healthy ladder has e_r > e_m"
  cap: "pre-stage only; RP-1 two-batch cap unchanged (ch20)"
  fixtures: [EC-22-1, EC-22-2]
```

## 3.3 Threshold selection (asymmetric error costs)

```yaml
threshold_selection:
  principle: minimize FA*C_fa + FR*C_fr over a labeled fixture set   # see ch17 / EC-17-1
  accept_threshold: tunable   # default 0.75 is a starting point, not a constant
  false_accept: non_machine_score >= theta
  false_reject: machine_score < theta
  fixture: EC-17-1
  note: apply ch15 median aggregation before theta; honeypot hits (<=0.35) sit below every practical theta
```

## 4. Generation recipe

1. Load `human-signals.md` → derive penalty signals.
2. Load `challenge-specs.md` → pick pattern(s) and verdict rules.
3. Calibrate the `response_time` window from a trusted machine baseline (see `../en/14-latency-window-calibration.md`).
4. Emit a scoring function over the dimensions above.
5. Emit an experiment record per `../en/08-field-notes-and-experiments.md`.
6. Validate against runnable cases in `experiment-cases.md` (EC-09-*, EC-10-*, EC-11-*, EC-12-*, EC-13-*, EC-14-*, EC-15-*, EC-16-*, EC-17-*, EC-18-*, EC-19-*, EC-20-*, EC-21-*, EC-22-*, EC-23-*, EC-24-*).
7. Optionally start from the reusable prompt template (see `../en/11-detector-prompt-templates.md`).

## 5. Guardrails

- No single-signal hard decision (misclassification risk).
- No leakage of internal safety/risk state to the client.
- Not a substitute for cryptographic authentication.

See also: [index](index.md) · [challenge-specs](challenge-specs.md) · [experiment-cases](experiment-cases.md)
