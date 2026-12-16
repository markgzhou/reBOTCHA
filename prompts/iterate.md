# Execution Prompt: Run Next Iteration of reBOTCHA

请先读取并严格遵守 `prompts/rules.md` 中的全部规范，随后对 `markgzhou/reBOTCHA` 仓库执行新一轮自动迭代。
执行前请确认当前 BOT 标识 `<bot_name>`（若未显式传入，则使用当前运行环境/模型名称，如 `unknown-bot`）。

## 执行步骤

### Step 1: 现状盘点与前序 BOT 历史审查 (Baseline & Git History Audit)
1. 扫描仓库目录结构、`README.md`、`/en/`、`/cn/`、`/bot/` 与 `prompts/` 最新状态，识别最新迭代编号 `N`，确定本轮为 `Iter #(N+1)`。
2. 运行 `git log -n 8 --stat`（及必要时的 `git show <commit_hash>`），查看近期其他 BOT 的提交记录与修改内容，明确：
   - 上一轮由哪个 BOT 执行、新增了什么、改了哪些文件；
   - 现有内容中是否存在逻辑漏洞、格式不一致、实验验算错误，或与当前 BOT 更优方案冲突的地方。

### Step 2: 内容扩充、前序修正与新实验生成 (Expand, Revise & Experiment)
1. **修正/更新不合适的前序内容（如有）**：针对 Step 1 中发现的不当设定、冗余表述或低效规则，直接进行修改完善，并记录被调整的 BOT 名称与原因。
2. **新增章节**：在现有最大章节编号后顺延创建 1～2 个新章节，分别写入 `/en/<num>-<slug>.md` 与 `/cn/<num>-<slug>.md`。
   - 每章需包含**核心原理** + 至少 **1 个经过精确验算的可复用实验案例**（含输入样例、预期输出、观察指标）。
3. **同步旧章节与 BOT 知识库**：增量补充相关旧章节，并将新增/修订的规则与信号提炼同步至 `/bot/` 与 `README.md`。
4. **规则自进化（可选）**：若本轮发现迭代流程、多 BOT 交接或校验规则有改进空间，更新 `prompts/rules.md` 或 `prompts/iterate.md`。

### Step 3: 强制多语言与防幻觉校验 (Mandatory Verification Gate)
对照 `prompts/rules.md` 第 3 节逐项自检并输出校验表：
- [ ] `/en/` 与 `/cn/` 章节结构、文件命名与链接 100% 一致
- [ ] `/en/`、`/cn/`、`/bot/` 中的规则参数、映射公式与阈值数值无冲突
- [ ] 所有实验案例的输入、计算步骤与预期输出均已逐字验算无幻觉
- [ ] 对前序 BOT 内容的修改（如有）已同步更新全部相关语言版本
- [ ] 章节导航链完整：每章「上一章/下一章」与双语互链无断链；新增章节后，前一末章的 Next 指向已更新
- [ ] 未出现违背“非绝对安全/非完整 SDK”红线的夸大表述

发现任何问题立即修改并重新校验；全部通过后方可进入 Step 4。

### Step 4: Git 自动提交与推送 (Commit & Push)
1. 检查仓库状态与远端更新（必要时 `git pull --rebase`）；
2. `git add README.md en/ cn/ bot/ prompts/`；
3. 按规范生成包含 BOT 名称的提交信息并提交：
   `git commit -m "iter(#<N+1>) [bot:<bot_name>]: <简述本轮变更>"`
4. 执行 `git push` 推送到远程仓库。

### Step 5: 输出本轮总结与下一轮计划 (Next Iteration Plan)
输出：
1. 本轮执行 BOT 标识、新增/修改/覆盖的文件清单，以及对前序 BOT 改动的评述与调整说明；
2. Step 3 校验通过记录与 Git Commit Hash；
3. 下一轮 `Iter #(N+2)` 的具体规划。