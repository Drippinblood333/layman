# Layman 跨平台核心 / Portable core

[English](#english)

在 Claude Code 和 Gemini CLI 中，Layman 用大白话梳理想法，划定第一个任务的范围，给出可复制的提示词、验收清单和停止条件。**它只推荐模型和推理强度，不会自动切换当前会话的设置。**

| 入口 | 模型和推理强度 | 作用范围 |
| --- | --- | --- |
| Claude Code 插件 | 仅推荐 | 用户自行选择 |
| Gemini CLI 扩展 | 仅推荐 | 用户自行选择 |
| Codex Plus 的 `$layman-auto` | 自动选择 | 单独启动的子任务 |
| API 路由器的 `model="auto"` | 自动选择 | 当前 API 请求 |

## 安装与限制

**两个清单都尚未在真实的 Claude Code 或 Gemini CLI 安装环境中验证。** 以下操作从包含 `portable/` 的仓库根目录开始。使用 MCP 时，宿主需要能找到 `uvx`。无需启动后台服务。

**PyPI 尚未发布。** 两个清单都预留了 `uvx --from layman-codex layman mcp-server`，现在请勿直接使用这个包名。当前的发行包安装渠道是 [GitHub Releases](https://github.com/Drippinblood333/layman/releases)。[仓库安装说明](INSTALL.md)仍标明暂无公开版本，因此目前可使用本地源码。

下文的“本地路径”指本仓库中 `services/layman-router` 的绝对路径。拿到并校验 GitHub Release 的 wheel 后，也可以用该 `.whl` 文件的绝对路径。只替换 `--from` 后的一个字符串，保留引号。修改后的 `args` 数组示例如下。

```json
["--from", "/home/me/layman/services/layman-router", "layman", "mcp-server"]
```

### Claude Code 插件

1. 在本地 [`.mcp.json`](../portable/claude-code/.mcp.json) 中将 `layman-codex` 替换为上述本地路径。只用技能时，改为移除这个文件。
2. 运行 `claude --plugin-dir ./portable/claude-code`，为本次会话[加载本地插件](https://code.claude.com/docs/en/plugins/overview)。下次启动时仍需该参数。

### Gemini CLI 扩展

1. 在本地 [`gemini-extension.json`](../portable/gemini-cli/gemini-extension.json) 中将 `layman-codex` 替换为上述本地路径。只用 [GEMINI.md](../portable/gemini-cli/GEMINI.md) 时，改为删除整个 `mcpServers` 字段。
2. 在终端运行 `gemini extensions install ./portable/gemini-cli`，在新会话中使用[本地扩展](https://geminicli.com/docs/extensions/reference/)。

试着问：“请用 Layman 帮我规划一个记餐小工具。我想保存一顿饭，刷新后还能看到。请给出第一条提示词、模型建议和验收方法。”

[通用技能](../portable/skills/layman/SKILL.md)可独立使用。启用 MCP 后，宿主通过标准输入输出启动现有的 `layman mcp-server`。规划使用 `plan`，需要项目背景时可用 `inspect_project`。`run` 会启动独立的 Codex 任务，规划流程不调用它。

## English

Layman clarifies an idea in plain language, scopes the first task and provides a copyable prompt, acceptance checks and stop conditions. **On Claude Code and Gemini CLI it only recommends a model and reasoning effort. It cannot switch either setting in the host session.**

| Entry point | Model and reasoning effort | Scope |
| --- | --- | --- |
| Claude Code plugin | Recommend only | User chooses |
| Gemini CLI extension | Recommend only | User chooses |
| Codex Plus `$layman-auto` | Auto-select | Separate child task |
| API router `model="auto"` | Auto-select | Current API request |

### Installation and limits

**The manifests have not yet been verified on a real Claude Code or Gemini CLI install.** Start at the root of a checkout containing `portable/`. MCP requires `uvx` on the host's PATH. No daemon is needed.

**PyPI publication is pending.** Both manifests reserve `uvx --from layman-codex layman mcp-server` for publication. Do not use the bare package name yet. [GitHub Releases](https://github.com/Drippinblood333/layman/releases) is the current distribution channel for release installs. The [installation guide](INSTALL.md) still lists no public release, so you can use the source checkout today.

Use the absolute path to this checkout's `services/layman-router` directory below. If you have a verified GitHub Release wheel, you can use the absolute path to that `.whl` instead. Replace only the quoted value after `--from`. For example, the edited argument list might look like this.

```json
["--from", "/home/me/layman/services/layman-router", "layman", "mcp-server"]
```

### Claude Code plugin

1. In your local copy of [`.mcp.json`](../portable/claude-code/.mcp.json), replace `layman-codex` with the absolute path above. For the skill alone, omit this file instead.
2. Run `claude --plugin-dir ./portable/claude-code` to [load the local plugin](https://code.claude.com/docs/en/plugins/overview) for this session. Use the flag again for future sessions.

### Gemini CLI extension

1. In your local copy of [`gemini-extension.json`](../portable/gemini-cli/gemini-extension.json), replace `layman-codex` with the absolute path above. For [GEMINI.md](../portable/gemini-cli/GEMINI.md) alone, omit the entire `mcpServers` field instead.
2. Run `gemini extensions install ./portable/gemini-cli` in a terminal and use the [local extension](https://geminicli.com/docs/extensions/reference/) in a new session.

Try asking “Use Layman to plan a meal tracker. I want to save a meal and still see it after refreshing. Give me the first prompt, a model recommendation and a way to check it works.”

The [portable skill](../portable/skills/layman/SKILL.md) works on its own. With MCP enabled, the host starts the existing `layman mcp-server` over stdio. Planning uses `plan` and optionally `inspect_project` for project context. The planning workflow never calls `run`, which can launch a separate Codex task.
