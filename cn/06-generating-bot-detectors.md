# 06 · 引导 AI 编写自己的检测程序

> 把第 3–5 章的知识喂给代码模型/Agent，让它按业务场景自行生成检测逻辑。

[← 上一章：挑战设计](05-challenge-design-patterns.md) · [返回总览](../README.md) · [English](../en/06-generating-bot-detectors.md) · [下一章：安全边界 →](07-security-and-failure-modes.md)

---

## 6.1 如何把知识库喂给 Agent / 代码模型

- 以 `/bot` 下的高密度契约文件作为上下文输入。
- 明确业务约束：入口类型、允许的延迟区间、输出格式要求。
- 让模型生成**评分函数/校验策略**，而非人工手写死板规则。

## 6.2 多信号组合打分思路

- **校验结果**：`PASS` / `FAIL` 是否与期望一致。
- **格式纯净度**：输出是否零冗余、严格符合约定格式。
- **响应耗时**：是否落在机器预期区间（区分人类慢速与超长推理）。区间需按场景标定——详见 [第 14 章](14-latency-window-calibration.md)。
- **会话状态**：跨轮次规则记忆与状态连续性是否稳定。

## 6.3 可复用提示词模板（增量）

- 将 `/bot` 契约 + 业务约束固化为三段式模板，直接产出评分函数。
- 详见 [第 11 章](11-detector-prompt-templates.md)：模板与评分复核用例 EC-11-1。

---

## 要点速览

- 单点信号易误判，采用加权组合 + 阈值判定。
- 权重与阈值应随业务场景可调，而非全局固定。

[← 上一章：挑战设计](05-challenge-design-patterns.md) · [返回总览](../README.md) · [English](../en/06-generating-bot-detectors.md) · [下一章：安全边界 →](07-security-and-failure-modes.md)
