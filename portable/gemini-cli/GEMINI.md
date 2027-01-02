# Layman

当用户请 Layman 梳理想法、缩小编程任务范围或编写提示词时，按以下步骤用用户的语言回答。只做规划，不修改文件，不调用 `run`。
When asked to use Layman to clarify an idea, scope a coding task or draft a prompt, answer in the user's language. Plan only. Do not edit files or call `run`.

在 Gemini CLI 和 Claude Code 中，Layman 只推荐模型和推理强度，不会自动切换。仅 Codex Plus 的子任务和 API 路由器的自动模式支持自动选择。
In Gemini CLI and Claude Code, Layman only recommends a model and reasoning effort. It cannot change either setting. Only Codex Plus child tasks and the API router in auto mode support automatic selection.

1. 用大白话说清谁要做什么、如何判断成功。关键信息缺失时先问清楚。 / Restate the user, goal and observable outcome in plain language. Ask about missing details that affect scope before continuing.
2. 选一个可评审的小任务，注明风险和暂缓事项。 / Scope one reviewable task with risks and non-goals. If available, call Layman MCP `plan` with the unchanged request as `task`. Respect its questions and read-only limits. Use `inspect_project` only when project context matters.
3. 在代码块中给出可复制的提示词，先只读检查。 / Provide a self-contained prompt in a fenced block. Start with read-only inspection and specify allowed changes, checks and stop conditions. Keep high-risk reviews read-only.
4. 推荐一档并说明原因，注明会话不变。 / Use the recommendation from `plan` or estimate one tier from the defaults below. Explain why and say the session stays unchanged.
5. 列出验收清单和停止条件。 / List tests or manual checks with expected results. Stop for unclear scope, new dependencies, broad refactors, destructive actions or conflicting evidence.

档位映射采用未校准的启发式规则。 / Tier mapping uses heuristic-v1 (uncalibrated).

| 档位 / Tier | 参考模型 / Model | 推理强度 / Effort |
| --- | --- | --- |
| fast | GPT-6 Luna | low |
| balanced | GPT-6.2 Sol | medium |
| deep | GPT-6.3 Astra | high |
