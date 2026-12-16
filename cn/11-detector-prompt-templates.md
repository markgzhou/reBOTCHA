# 11 · 检测逻辑生成提示词模板

> 把 `/bot` 契约固化为可复用提示词，让 Agent 直接产出评分函数，而非手写死板规则。

[← 上一章：跨模型与拒答边界](10-cross-model-and-refusal-boundaries.md) · [返回总览](../README.md) · [English](../en/11-detector-prompt-templates.md) · [下一章：挑战不可转移性 →](12-challenge-non-transferability.md)

---

## 11.1 核心原理

- 检测器的可复现性 = 「契约 + 模板」：同一 `/bot` 输入、同一模板 → 同一评分骨架。
- 与第 6 章一致：产出**评分函数**，而非硬编码规则。
- 模板三段式：Context（喂哪些契约）/ Constraints（业务约束）/ Output Contract（输出契约）。

## 11.2 可复用模板

```text
[CONTEXT]
Read /bot/human-signals.md, /bot/challenge-specs.md, /bot/detector-playbook.md.
[CONSTRAINTS]
entry_type=<...>; allowed_latency_window=<...>; required_output_format=<...>.
[OUTPUT CONTRACT]
Emit score(signals) -> {value: float in [0,1], decision: accept|review|reject}.
weights: validation_result=0.4, format_purity=0.25, response_time=0.2, session_state=0.15.
thresholds: accept >= 0.75; review in [0.5, 0.75); reject < 0.5.
```

权重与阈值同 [bot/detector-playbook.md](../bot/detector-playbook.md)，保持单一事实源。

## 11.3 实验案例 EC-11-1：模板产物的评分复核

**输入样例**（固定 fixture，信号取 0/1）：

```text
S1: validation=1, format=1, time=1, session=1
S2: validation=1, format=0, time=1, session=1
S3: validation=0, format=1, time=1, session=0
S4: validation=1, format=1, time=0, session=0
```

**预期输出 / 观察指标**（按 0.4 / 0.25 / 0.2 / 0.15 加权，阈值 0.75 / 0.5）：

| 样例 | 计算 | 得分 | 判定 |
| --- | --- | --- | --- |
| S1 | 0.4+0.25+0.2+0.15 | 1.00 | accept |
| S2 | 0.4+0+0.2+0.15 | 0.75 | accept（含边界 `>=0.75`） |
| S3 | 0+0.25+0.2+0 | 0.45 | reject |
| S4 | 0.4+0.25+0+0 | 0.65 | review |

观察重点：模板产物是否复现上述分数与判定；是否擅自改动权重或阈值。

---

## 要点速览

- 模板化 = 让检测逻辑可复现、可审计。
- 契约在前（`/bot`）、约束在中（业务）、评分在后（函数）。
- 边界样例（S2 = 0.75）用于检验阈值闭开区间的实现。

[← 上一章：跨模型与拒答边界](10-cross-model-and-refusal-boundaries.md) · [返回总览](../README.md) · [English](../en/11-detector-prompt-templates.md) · [下一章：挑战不可转移性 →](12-challenge-non-transferability.md)
