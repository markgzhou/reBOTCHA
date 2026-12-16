# reBOTCHA

**简体中文** | [English](../README.md)

> **反向 CAPTCHA 知识库**：面向机器间验证的原理、人类行为信号与挑战范式。

`reBOTCHA` 探索一个反转的问题：**当客户端是 AI 或自动化程序时，如何判断「这是机器」，并筛掉人类（或僵化脚本）？**

本项目**不是**开箱即用的生产代码库，也不是完整的微服务实现。它是面向开发者与 AI Agent 的**原理指南与知识库**——整理人类在交互、计算、认知与语言上的典型特征，帮助机器（或在机器协助下生成的检测逻辑）构建自己的反向验证策略。

---

## 目录

- [1. 核心理念：为什么要反向校验](#1-核心理念为什么要反向校验)
- [2. 项目边界：知识库而非完整代码库](#2-项目边界知识库而非完整代码库)
- [3. 教机器认识人类：人类特征知识库](#3-教机器认识人类人类特征知识库)
  - [3.1 交互与时序信号](#31-交互与时序信号)
  - [3.2 认知与心算瓶颈](#32-认知与心算瓶颈)
  - [3.3 格式纪律与输出惯性](#33-格式纪律与输出惯性)
- [4. 机器特性与现实限制](#4-机器特性与现实限制)
- [5. 挑战设计范式（从编码到灵活推理）](#5-挑战设计范式从编码到灵活推理)
- [6. 引导 AI 编写自己的检测器](#6-引导-ai-编写自己的检测器)
- [7. 安全边界、侧信道与对抗局限](#7-安全边界侧信道与对抗局限)
- [8. 实测观察与实验](#8-实测观察与实验)
- [9. 路线图与贡献](#9-路线图与贡献)

### 章节文档

以上小节为总览摘要；每章完整内容位于独立的 Markdown 文件中（`cn/` 中文、`en/` 英文，一一对应）：

| # | 章节 | 中文 | EN |
| --- | --- | --- | --- |
| 01 | 反向校验的核心理念 | [cn](01-reverse-captcha-overview.md) | [en](../en/01-reverse-captcha-overview.md) |
| 02 | 项目边界与非代码库定位 | [cn](02-knowledge-base-scope.md) | [en](../en/02-knowledge-base-scope.md) |
| 03 | 人类特征知识库 | [cn](03-human-signals-and-limits.md) | [en](../en/03-human-signals-and-limits.md) |
| 04 | 机器特征与现实边界 | [cn](04-machine-traits-and-constraints.md) | [en](../en/04-machine-traits-and-constraints.md) |
| 05 | 挑战设计范式 | [cn](05-challenge-design-patterns.md) | [en](../en/05-challenge-design-patterns.md) |
| 06 | 引导 AI 编写自己的检测程序 | [cn](06-generating-bot-detectors.md) | [en](../en/06-generating-bot-detectors.md) |
| 07 | 安全边界、侧信道与对抗局限 | [cn](07-security-and-failure-modes.md) | [en](../en/07-security-and-failure-modes.md) |
| 08 | 实测观察与踩坑记录 | [cn](08-field-notes-and-experiments.md) | [en](../en/08-field-notes-and-experiments.md) |
| 09 | 多轮规则漂移与状态一致性 | [cn](09-multi-turn-rule-drift.md) | [en](../en/09-multi-turn-rule-drift.md) |
| 10 | 跨模型对比与拒答边界 | [cn](10-cross-model-and-refusal-boundaries.md) | [en](../en/10-cross-model-and-refusal-boundaries.md) |
| 11 | 检测逻辑生成提示词模板 | [cn](11-detector-prompt-templates.md) | [en](../en/11-detector-prompt-templates.md) |
| 12 | 挑战不可转移性与反「套壳 AI 转发」 | [cn](12-challenge-non-transferability.md) | [en](../en/12-challenge-non-transferability.md) |
| 13 | RBCP 完整算例：多跳映射 + 校验位 | [cn](13-rbcp-worked-example.md) | [en](../en/13-rbcp-worked-example.md) |
| 14 | 耗时区间标定与时间信号打分 | [cn](14-latency-window-calibration.md) | [en](../en/14-latency-window-calibration.md) |
| 15 | 三轮证据聚合与争议升降级 | [cn](15-three-round-evidence-aggregation.md) | [en](../en/15-three-round-evidence-aggregation.md) |
| 16 | 中继蜜罐与指令陷阱 | [cn](16-relay-honeypot-instructions.md) | [en](../en/16-relay-honeypot-instructions.md) |
| 17 | 阈值灵敏度与错误成本不对称 | [cn](17-threshold-sensitivity-error-cost.md) | [en](../en/17-threshold-sensitivity-error-cost.md) |
| 18 | 命中感知聚合：蜜罐否决与离群回合 | [cn](18-hit-aware-aggregation.md) | [en](../en/18-hit-aware-aggregation.md) |
| 19 | 重放预算与挑战实例空间 | [cn](19-replay-budget-and-instance-space.md) | [en](../en/19-replay-budget-and-instance-space.md) |
| 20 | 复核路径与重试上限 | [cn](20-review-path-and-retry-caps.md) | [en](../en/20-review-path-and-retry-caps.md) |
| 21 | 陷阱令牌设计：误报预算与校验位碰撞 | [cn](21-trap-token-design.md) | [en](../en/21-trap-token-design.md) |
| 22 | 升级阶梯与期望成本 | [cn](22-escalation-ladder-expected-cost.md) | [en](../en/22-escalation-ladder-expected-cost.md) |
| 23 | 不完整会话策略与超时计分 | [cn](23-incomplete-session-policies.md) | [en](../en/23-incomplete-session-policies.md) |
| 24 | 轮次相关与证据膨胀 | [cn](24-round-dependence-evidence-inflation.md) | [en](../en/24-round-dependence-evidence-inflation.md) |

### 机器可读文档（/bot）

面向 AI Agent 的高密度契约文件：[index](../bot/index.md) · [human-signals](../bot/human-signals.md) · [challenge-specs](../bot/challenge-specs.md) · [detector-playbook](../bot/detector-playbook.md) · [experiment-cases](../bot/experiment-cases.md)

---

## 1. 核心理念：为什么要反向校验

传统 CAPTCHA 假设「人类聪明、机器笨拙」；在 Agent 协作、机器间接口与自动化工作流中，这一假设可以反转：

- **机器协作效率优先**：纯机器通道希望减少自然语言寒暄、模糊歧义与人工介入等待。
- **过滤人工误入与低效绕过**：当某些端点、协议或自动化流程本就面向机器调用方时，需要区分「具备快速结构化解析/推理能力的实体」与「手动操作或慢速试探的人类」。

---

## 2. 项目边界：知识库而非完整代码库

本仓库聚焦**可迁移的方法论与知识条目**，而非绑定单一语言或框架的 SDK：

- **我们提供**：概念模型、人类行为与认知特征清单、挑战范式（多跳映射 / 语义类比 / 校验位），以及用于生成检测规则的提示词模板。
- **我们不提供**：商业级风控 SLA、密码学身份认证，以及沉重的运行时依赖。

---

## 3. 教机器认识人类：人类特征知识库

要编写「识别/筛除人类」的逻辑，机器首先需要一份结构化的**人类行为与认知画像**：

### 3.1 交互与时序信号
- **反应与操作延迟**：阅读、理解规则、切换窗口、复制粘贴或手动输入通常需要数秒到数十秒，且方差很大。
- **输入节奏不均匀**：人类输入包含停顿、回退、错字修正与上下文跳跃，缺乏自动化请求的高并发与稳定节拍。

### 3.2 认知与心算瓶颈
- **多步规则叠加易出错**：当字符映射、算术偏移、进制拆分与校验位计算层层叠加时，人类心算极易出错或严重变慢。
- **长密集符号串引发疲劳**：面对没有自然语言锚点的符号串，人类注意力会衰减。

### 3.3 格式纪律与输出惯性
- **自然语言偏好**：人类倾向于解释、加注或使用非严格格式，难以在无工具辅助下长期保持零冗余的单行/结构化输出。

---

## 4. 机器特性与现实限制

机器并非全能；检测器必须把 **LLM 的真实能力与限制**纳入假设：

- **强项**：快速模式归纳、强跨上下文类比、对临时规则与压缩表达的快速适应、良好的结构化格式对齐。
- **限制**：
  1. **算术与多步推理并非 100% 精确**：无工具时，复杂计数或取模仍可能出错；展开长推理也会增加延迟。
  2. **安全护栏敏感**：暗示「绕过限制 / 隐藏意图 / 探测安全状态」的输入容易触发拒答或防御性解释。
  3. **无法直接感知外部「强制/风控开关」**：除非网关/协议显式传递，或可通过行为差异观测，模型无法带外得知外层安全过滤是否触发。

---

## 5. 挑战设计范式（从编码到灵活推理）

本仓库提炼了若干典型挑战范式，在**抗静态脚本**与**机器可解性**之间取得平衡：

1. **多跳符号映射 + 校验位（RBCP 思路）**：多步变换加取模校验位，既提高心算成本，也验证校验确实执行过（例如区分 `PASS` 与 `FAIL`）。完整手工核验算例：[中文 13](13-rbcp-worked-example.md) · [en/13](../en/13-rbcp-worked-example.md)。
2. **语义类比与最小压缩**：给出少量隐含压缩/变换风格的示例，考察跨上下文的归纳能力。
3. **干扰项过滤与动态规则**：注入噪声/空项或临时调整规则，考察实体是否按上下文过滤有效信号，而非依赖僵化正则。
4. **时间与格式的组合约束**：把响应时间窗口与严格输出格式纳入联合评估，避免依赖单一指标。耗时区间应以可信机器基线标定：[中文 14](14-latency-window-calibration.md) · [en/14](../en/14-latency-window-calibration.md)。
5. **多轮规则复用 / 静默变异**：跨轮绑定同一规则（并静默变异），考察跨轮记忆与抗漂移能力。
6. **会话绑定累积（反中继）**：把期望答案绑定到服务端会话状态，使单轮转发给外部 LLM 无法复现（提高转移成本，而非密码学安全）。
7. **三轮证据聚合**：要求重复出现接受证据，中间争议分数进入复核，仅持续失败才拒绝。
8. **中继蜜罐 / 指令陷阱**：嵌入隐藏指令，要求附加一个只有自动化语言处理器才会计算并追加的令牌；命中即为 LLM 中继的单向证据，并纳入联合打分：[中文 16](16-relay-honeypot-instructions.md) · [en/16](../en/16-relay-honeypot-instructions.md)。
9. **命中感知聚合（蜜罐否决）**：三轮计数规则可能把孤立的蜜罐命中「投」过去；仅作用于接受的否决（确认命中时 `accept → review`）可补上这一缺口而不引入新的硬判据，其价值由 `p > C_fr / (C_fa + C_fr)` 判断：[中文 18](18-hit-aware-aggregation.md) · [en/18](../en/18-hit-aware-aggregation.md)。
10. **重放预算（实例空间规模）**：精确重复重放的成功概率为 `1 − (1 − 1/S)^q`；静态题库（`S = 64`）的 1% 预算为 0，多态 RBCP 家族（`S = 12288`）为 123：[中文 19](19-replay-budget-and-instance-space.md) · [en/19](../en/19-replay-budget-and-instance-space.md)。
11. **带重试上限的复核路径**：`review` 最多通过一批额外的三轮批次来裁决，蜜罐命中跨批次粘滞（协议 RP-1）：[中文 20](20-review-path-and-retry-caps.md) · [en/20](../en/20-review-path-and-retry-caps.md)。
12. **陷阱令牌设计（误报预算）**：蜜罐命中是单向证据，但令牌本身不得在干净答案上误触发——`FP/session = p_s/T` 为游离后缀设定预算，而 mod-10 令牌与 mod-5 校验位在 50% 的会话中碰撞；用不相交字母表与尾锚定匹配修复：[中文 21](21-trap-token-design.md) · [en/21](../en/21-trap-token-design.md)。
13. **升级阶梯（探测层 + 完整层）**：以阈值 `θ_a`/`θ_e` 的单轮探测做廉价接受/拒绝，仅中间带支付完整层成本；期望成本 `E = c1 + (π·e_r + (1−π)·e_m)·c2`，当 `e_r > e_m` 时健康：[中文 22](22-escalation-ladder-expected-cost.md) · [en/22](../en/22-escalation-ladder-expected-cost.md)。
14. **不完整会话策略**：用 P0（缺失记零）、P1（要求 k 轮）或 P2（先验插补）映射部分观测（超时、掉线）；优先 P1，使部分数据永不自动接受：[中文 23](23-incomplete-session-policies.md) · [en/23](../en/23-incomplete-session-policies.md)。
15. **轮次相关与证据膨胀**：正相关 ρ 会压缩有效样本量 `n_eff = n / (1+(n−1)ρ)`；ρ=0.4、n=3 时 n_eff≈1.67（膨胀 1.8×）——报告 n_eff，保持单调规则：[中文 24](24-round-dependence-evidence-inflation.md) · [en/24](../en/24-round-dependence-evidence-inflation.md)。

---

## 6. 引导 AI 编写自己的检测器

本仓库的一个核心用法，是把第 3–5 章的知识喂给代码生成模型或 Agent，让它为具体场景**生成检测脚本或验证策略**（例如对接口延迟、格式合规率与校验位命中率打分的函数），而非手工编写僵化规则。权重与阈值可按场景调整：在带标注的题库上权衡误接受与误拒绝成本来选取接受阈值——[中文 17](17-threshold-sensitivity-error-cost.md) · [en/17](../en/17-threshold-sensitivity-error-cost.md)。

---

## 7. 安全边界、侧信道与对抗局限

- **不是强密码学认证**：文本或推理挑战无法替代签名、令牌或访问控制；攻击者仍可通过「把挑战转发给另一个 LLM 求解」绕过。
- **警惕状态泄漏侧信道**：把「安全检查是否触发」直接映射为公开信号，会被用来探测风控边界。状态判定应留在可信服务端/网关侧，并采用多维联合打分。

---

## 8. 实测观察与实验

跨模型测试中反复出现的典型现象（模板与完整清单见[中文 08](08-field-notes-and-experiments.md) · [en/08](../en/08-field-notes-and-experiments.md)）：

- **未指派分支展开**：模型倾向于展开从未走过的分支，产出冗长的中间步骤。
- **安全词拒答**：暗示「绕过 / 隐藏 / 探测」的措辞容易触发防御性解释或拒答。
- **中间步骤拖慢速度**：展开长推理会显著拉长响应时间，落入人类延迟区间。
- **语义类比压缩**：同一压缩示例上的归纳能力在不同模型间差异显著。

---

## 9. 路线图与贡献

- 补充更多面向 AI 的「人类行为与认知特征」条目。
- 提炼可复用的挑战模板、反例（触发安全拒答或算术错误的措辞）与评估指标。
- 通过 Issue / PR 分享跨模型观察与新挑战设计。

```
reBOTCHA/
├── README.md                  # 英文主入口（总览 + 目录 + 章节/bot 导航）
├── en/                        # 英文完整章节（语义权威源）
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
├── cn/                        # 中文完整章节（与 en/ 严格对齐）
│   ├── README.md              # 中文主入口（本文件，与根 README 镜像）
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
├── bot/                       # 面向 AI Agent 的高密度浓缩契约
│   ├── index.md               # BOT 入口与抓取指引
│   ├── human-signals.md       # 人类特征与盲区（机器可读契约）
│   ├── challenge-specs.md     # 挑战范式与校验规则
│   ├── detector-playbook.md   # 检测逻辑生成与联合打分
│   └── experiment-cases.md    # 可运行测试案例（输入 / 预期 / 观察点）
└── prompts/                   # 仓库自我迭代控制核心
    ├── rules.md               # 迭代宪法、审计标准、Git 自动化约束
    └── iterate.md             # 每次迭代触发时执行的主指令
```