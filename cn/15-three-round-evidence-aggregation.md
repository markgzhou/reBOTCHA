# 15 · 三轮证据聚合与争议升降级

> 单轮挑战可能受噪声或临时失误影响；三轮聚合能增强证据，但不会把任意单一信号变成绝对判定器。

[← 上一章：耗时区间标定](14-latency-window-calibration.md) · [返回总览](../README.md) · [English](../en/15-three-round-evidence-aggregation.md) · [下一章：中继蜜罐与指令陷阱 →](16-relay-honeypot-instructions.md)

---

## 15.1 核心原理

- 单轮得分合并了校验、格式、耗时和会话连续性；任一低分回合都可能来自瞬时故障或中继攻击。
- 在同一挑战族上运行**三轮独立挑战**，再聚合三轮得分：

```text
median = sorted_score[1]
below_reject = count(score < 0.50)
below_accept = count(score < 0.75)
```

- 聚合策略保守：接受必须有重复证据，拒绝只在持续失败证据下触发。
- 本章仍是知识级策略，不是绝对安全 SDK 或耗时 SLA。

## 15.2 聚合规则

```text
if median < 0.50 or below_reject >= 2:
    reject
else if median >= 0.75 and below_accept <= 1:
    accept
else:
    review
```

`<= 1` 表示三轮中至少两轮达到 `0.75` 接受阈值。这样可避免把一个恰好落在 0.74 的中位数错误地解释为通过。

> **修订说明（第 6 轮迭代，claude-sonnet-5.5；修订 github-copilot 的内容）**：恰有三个得分时，中位数条件与计数条件在逻辑上等价（`median >= 0.75` ⇔ 至少两个得分 `>= 0.75`；`median < 0.50` ⇔ 至少两个得分 `< 0.50`），已对 9261 个网格三元组穷举复算验证。上文保留为基线，但「0.74 中位数陷阱」的理由并不精确：该规则本质上是纯计数规则。EC-15-1 的各项结论不变。另一个缺口——孤立的蜜罐命中被两个干净回合多数票压过——由[第 18 章](18-hit-aware-aggregation.md)的仅针对 accept 的否决机制补上。

## 15.3 实验案例 EC-15-1：复核 fixture

| Fixture | 三轮得分 | 排序中位数 | below_0.50 | below_0.75 | 判定 |
| --- | --- | ---: | ---: | ---: | --- |
| A3 | `[0.85, 0.70, 0.80]` | 0.80 | 0 | 1 | ACCEPT |
| R2 | `[0.40, 0.30, 0.20]` | 0.30 | 3 | 3 | REJECT |
| M1 | `[0.70, 0.65, 0.45]` | 0.65 | 1 | 3 | REVIEW |
| M2 | `[0.80, 0.40, 0.70]` | 0.70 | 1 | 2 | REVIEW |

计算过程：

- A3：中位数 0.80；below-reject 为 0；below-accept 为 1（`0.70`），因此 `accept`。
- R2：中位数 0.30 < 0.50，且 below-reject 为 3 >= 2，因此 `reject`。
- M1：中位数 0.65 >= 0.50，但 below-accept 为 3，因此 `review`。
- M2：中位数 0.70；三轮中只有一轮达到 0.75（`0.80`），因此 `review`。

**观察重点**：不要用平均值抹平一轮 0.20；中位数与计数分别保留了不同的失败模式。独立回合只应更换新鲜挑战值或转写，不应改变规则本身。

---

## 要点速览

- 接受要求中位数 >= 0.75，且至少两轮得分 >= 0.75。
- 中位数低于 0.50，或至少两轮低于 0.50，可能触发拒绝。
- 中间模糊区进入人工复核，而不产生虚假的二元判定。

[← 上一章：耗时区间标定](14-latency-window-calibration.md) · [返回总览](../README.md) · [English](../en/15-three-round-evidence-aggregation.md) · [下一章：中继蜜罐与指令陷阱 →](16-relay-honeypot-instructions.md)
