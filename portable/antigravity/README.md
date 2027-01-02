# Layman for Antigravity

[English](#english)

用 `/layman` 把想法拆成一个小任务，得到可复制的提示词和验收清单。技能只做规划，只推荐模型和推理强度，不会自动切换。

**验证范围**

以下路径依据 2026 年 12 月的 Antigravity 文档。云端 `agy 1.5.18` 未登录，尚未在真实 Antigravity 中安装或试用。

## 安装

选择一个安装范围，再复制[技能目录](skills/layman/)。工作区路径相对于目标项目根目录。缺少的目录可先创建。

| 范围 | 将 `skills/layman` 整个复制到 | 可选 MCP 配置文件 |
| --- | --- | --- |
| 当前工作区 | `.agents/skills/` | `.agents/mcp_config.json` |
| 全局 | `~/.gemini/config/skills/` | `~/.gemini/config/mcp_config.json` |

1. 确认复制后的路径以 `skills/layman/SKILL.md` 结尾。只用技能即可规划。
2. 如需 MCP，确保 Antigravity 能找到 `uvx`。将 [mcp_config.json](mcp_config.json) 中的 `mcpServers.layman` 合并到上表对应文件的 `mcpServers` 下，保留其他服务。若文件不存在，直接复制整份配置。启动命令为 `uvx --from layman-agent layman mcp-server`。
3. 在 Antigravity 中试用 `/layman 帮我规划一个待办清单，空标题不能保存。给出第一条提示词和验收步骤。`

## English

Use `/layman` to turn an idea into one small task, a copyable prompt and acceptance checks. The skill only plans. It recommends a model and reasoning effort and leaves both settings unchanged.

**Verification**

These paths follow the December 2026 Antigravity documentation. The cloud environment was signed out of `agy 1.5.18`. Installation and use in Antigravity remain untested.

### Install

Choose one scope and copy the [skill directory](skills/layman/) from here. Workspace paths start at the root of your target project. Create missing directories as needed.

| Scope | Copy the entire `skills/layman` folder into | Optional MCP configuration |
| --- | --- | --- |
| Workspace | `.agents/skills/` | `.agents/mcp_config.json` |
| Global | `~/.gemini/config/skills/` | `~/.gemini/config/mcp_config.json` |

1. Check that the destination ends in `skills/layman/SKILL.md`. The skill can plan on its own.
2. For MCP, make sure Antigravity can find `uvx`. Merge the `layman` entry from [mcp_config.json](mcp_config.json) into the target file's `mcpServers` object, preserving other servers. If the file does not exist, copy the whole file. The server command is `uvx --from layman-agent layman mcp-server`.
3. In Antigravity, try `/layman Plan a to-do list that rejects blank titles. Give me the first prompt and steps to verify it.`
