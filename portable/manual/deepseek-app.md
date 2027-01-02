# DeepSeek App · 手动模式 / Manual mode

Layman 不在应用内运行，不会自动切换模型或推理强度。复制一个语言版本并替换方括号里的内容。
Layman does not run inside the app. Nothing switches automatically. Copy one block and replace the bracketed text.

## 中文

```text
我的想法是［写下想法］。只做规划，不执行。
1. 用大白话说清谁要做什么、怎样算成功。若关键信息影响范围，先问一两个问题，等我回答。
2. 选一个可单独验收的首个任务，说明风险和暂缓事项。高风险任务只做只读评估。
3. 按下表推荐一个模型和推理强度档位，说明理由，由我手动选择。规则为 heuristic-v1（未校准）。
若有思考模式开关，用它调节推理强度。不要假设应用提供特定模型。
| 档位 | 模型类型 | 思考模式 | 适用任务 |
| --- | --- | --- | --- |
| fast | 轻量 | 关 | 改一句话 |
| balanced | 轻量 | 开 | 范围明确的功能 |
| deep | 更强 | 开 | 高风险迁移评估 |
4. 用一个代码块给出可复制的提示词，写明目标、允许的改动、验收清单和停止条件。
每项检查写明步骤和预期结果。范围不清、需要破坏性操作或结果与预期矛盾时停下并说明原因。
```

## English

```text
My idea is [describe it here]. Plan only.
1. Explain who needs what and what success looks like. If scope is unclear, ask one or two questions and wait.
2. Pick one independently testable first task. Name risks and non-goals. Keep high-risk work to read-only review.
3. Recommend one model and effort tier, explain why and leave selection to me. Use heuristic-v1 (uncalibrated).
If available, use thinking mode on/off as the effort control. Assume no specific model is available.
| Tier | Model type | Thinking mode | Task |
| --- | --- | --- | --- |
| fast | Lightweight | Off | Wording change |
| balanced | Lightweight | On | Scoped feature |
| deep | More capable | On | High-risk migration review |
4. Give me a copyable prompt in one code block with the goal, allowed changes, acceptance checklist and stop conditions.
Include steps and expected results for each check. Stop and explain if scope is unclear, an action is destructive or results contradict expectations.
```
