# Layman 跨平台核心 / Portable core

[English](#english)

Layman 用大白话梳理想法，划定第一个任务的范围，给出可复制的提示词、验收清单和停止条件。档位映射采用 `heuristic-v1`（未校准）。

| 入口 | 模型和推理强度 | 作用范围 |
| --- | --- | --- |
| Claude Code 插件 | 仅推荐 | 用户自行选择 |
| Gemini CLI 扩展 | 仅推荐 | 用户自行选择 |
| [WorkBuddy 技能包](../portable/workbuddy/README.md) | 仅推荐 | 无法切换当前会话设置 |
| Codex Plus 的 `$layman-auto` | 自动选择 | 单独启动的子任务 |
| API 路由器的 `model="auto"` | 自动选择 | 当前 API 请求，默认使用 OpenAI |
| DeepSeek API 预设 `LAYMAN_ROUTER_PRESET=deepseek` | `model="auto"` 自动选择 | 当前 API 请求，按高峰价估算 |
| [ChatGPT App 模板](../portable/manual/chatgpt-app.md) | 手动模式 | 复制粘贴，自行选择 |
| [DeepSeek App 模板](../portable/manual/deepseek-app.md) | 手动模式 | 如有思考模式开关，用户自行切换 |

**验证状态（2027-01-02）**

- Gemini CLI 0.71.1 扩展已通过官方 `extensions validate`，并已实际安装和启用。MCP 的 `plan` 已通过本地源码路径运行成功。因测试账号 OAuth 过期且 API key 免费层不可用（403），会话内模型调用尚未完成。
- Claude Code 插件清单已按官方文档核对，尚未实际安装。WorkBuddy 技能包按[官方规范](https://open.workbuddy.cn/en/docs/skill)制作，尚未在真实 WorkBuddy 中安装或测试。
- Codex Plus 子任务已有[执行记录](PLUS_CALIBRATION_2026-10-09.md)。API 路由仍处于 Beta 阶段。DeepSeek 预设仅通过模拟测试，未调用真实 API。
- 两个 App 仅提供[手动模板](../portable/manual/README.md)。Layman 不在应用内运行，不会自动切换设置。

## DeepSeek API 预设

在路由器进程中设置 `LAYMAN_ROUTER_PRESET=deepseek`，向路由器发送 `model="auto"` 请求。显式配置路径和 `LAYMAN_ROUTER_CONFIG` 优先于预设。路由器会转发请求的授权头，请使用对应上游的密钥。

[预设](../services/layman-router/src/layman_router/deepseek_config.yaml)使用 [DeepSeek Responses API](https://api-docs.deepseek.com/api/create-response/)。按 `heuristic-v1`（未校准），fast 和 balanced 都用 `deepseek-flash`，推理强度分别为 `none`（关闭思考）和 `high`。deep 用 `deepseek-v4-pro` 和 `max`。费用始终按[高峰价](https://api-docs.deepseek.com/quick_start/pricing)估算，非高峰价为其一半。

## Claude Code 和 Gemini CLI 安装与限制

以下操作从包含 `portable/` 的仓库根目录开始。使用 MCP 时，宿主需要能找到 `uvx`。无需启动后台服务。

**PyPI 已发布**（[layman-agent](https://pypi.org/project/layman-agent/) 1.0.0）：两个清单的 `uvx --from layman-agent layman mcp-server` 可直接使用，无需改本地路径。也可以用 [GitHub Releases](https://github.com/Drippinblood333/layman/releases) 发行包或本地源码。

如需用本地源码，把清单里 `--from` 后的 `layman-agent` 换成本地路径即可。“本地路径”指本仓库中 `services/layman-router` 的绝对路径。拿到并校验 GitHub Release 的 wheel 后，也可以用该 `.whl` 文件的绝对路径。只替换 `--from` 后的一个字符串，保留引号。修改后的 `args` 数组示例如下。

```json
["--from", "/home/me/layman/services/layman-router", "layman", "mcp-server"]
```

### Claude Code 插件

1. 默认直接用 PyPI 包，无需改动。只用技能时，移除本地 [`.mcp.json`](../portable/claude-code/.mcp.json)。
2. 运行 `claude --plugin-dir ./portable/claude-code`，为本次会话[加载本地插件](https://code.claude.com/docs/en/plugins/overview)。下次启动时仍需该参数。

### Gemini CLI 扩展

1. 默认直接用 PyPI 包，无需改动。只用 [GEMINI.md](../portable/gemini-cli/GEMINI.md) 时，删除本地 [`gemini-extension.json`](../portable/gemini-cli/gemini-extension.json) 的整个 `mcpServers` 字段。
2. 在终端运行 `gemini extensions install ./portable/gemini-cli`，在新会话中使用[本地扩展](https://geminicli.com/docs/extensions/reference/)。

试着问：“请用 Layman 帮我规划一个记餐小工具。我想保存一顿饭，刷新后还能看到。请给出第一条提示词、模型建议和验收方法。”

[通用技能](../portable/skills/layman/SKILL.md)可独立使用。启用 MCP 后，宿主通过标准输入输出启动现有的 `layman mcp-server`。规划使用 `plan`，需要项目背景时可用 `inspect_project`。`run` 会启动独立的 Codex 任务，规划流程不调用它。

## English

Layman clarifies an idea in plain language, scopes the first task and provides a copyable prompt, acceptance checks and stop conditions. Tier mapping uses `heuristic-v1` (uncalibrated).

| Entry point | Model and reasoning effort | Scope |
| --- | --- | --- |
| Claude Code plugin | Recommend only | User chooses |
| Gemini CLI extension | Recommend only | User chooses |
| [WorkBuddy skill package](../portable/workbuddy/README.md) | Recommend only | Cannot switch session settings |
| Codex Plus `$layman-auto` | Auto-select | Separate child task |
| API router `model="auto"` | Auto-select | Current API request, OpenAI by default |
| DeepSeek API preset `LAYMAN_ROUTER_PRESET=deepseek` | Auto-select with `model="auto"` | Current API request, peak price estimates |
| [ChatGPT App template](../portable/manual/chatgpt-app.md) | Manual mode | Paste and choose settings yourself |
| [DeepSeek App template](../portable/manual/deepseek-app.md) | Manual mode | Toggle thinking yourself if available |

**Verification status (2027-01-02)**

- The Gemini CLI extension passed `extensions validate` on Gemini CLI 0.71.1 and was installed and enabled. MCP `plan` ran from local source. The in-session model call remained unverified because the test account's OAuth had expired and the API key free tier was unavailable (403).
- The Claude Code manifest was checked against the official docs. Installation is untested. The WorkBuddy package follows the [official skill specification](https://open.workbuddy.cn/en/docs/skill) and has not been installed or tested in real WorkBuddy.
- Codex Plus has [child task execution results](PLUS_CALIBRATION_2026-10-09.md). API routing remains in Beta. The DeepSeek preset is mock-tested only. No live DeepSeek API call was made.
- Both apps use [manual templates](../portable/manual/README.md). Layman does not run inside either app or switch any settings.

### DeepSeek API preset

Set `LAYMAN_ROUTER_PRESET=deepseek` for the router process and send requests to the router with `model="auto"`. An explicit config path or `LAYMAN_ROUTER_CONFIG` takes precedence. The router forwards the request's authorization header, so use the key for the selected upstream.

The [preset](../services/layman-router/src/layman_router/deepseek_config.yaml) targets the [DeepSeek Responses API](https://api-docs.deepseek.com/api/create-response/). Under `heuristic-v1` (uncalibrated), fast and balanced both use `deepseek-flash` with effort `none` (thinking off) and `high`, respectively. Deep uses `deepseek-v4-pro` with `max`. Estimates always use [peak prices](https://api-docs.deepseek.com/quick_start/pricing). Off-peak rates are half as much.

### Claude Code and Gemini CLI installation and limits

Start at the root of a checkout containing `portable/`. MCP requires `uvx` on the host's PATH. No daemon is needed.

**Published on PyPI** ([layman-agent](https://pypi.org/project/layman-agent/) 1.0.0): both manifests' `uvx --from layman-agent layman mcp-server` works as-is, no local path edit needed. [GitHub Releases](https://github.com/Drippinblood333/layman/releases) and source checkouts also work.

To use a source checkout instead, replace `layman-agent` after `--from` with the absolute path to this checkout's `services/layman-router` directory. If you have a verified GitHub Release wheel, you can use the absolute path to that `.whl` instead. Replace only the quoted value after `--from`. For example, the edited argument list might look like this.

```json
["--from", "/home/me/layman/services/layman-router", "layman", "mcp-server"]
```

### Claude Code plugin

1. The PyPI package works by default; no edit needed. For the skill alone, omit your local copy of [`.mcp.json`](../portable/claude-code/.mcp.json).
2. Run `claude --plugin-dir ./portable/claude-code` to [load the local plugin](https://code.claude.com/docs/en/plugins/overview) for this session. Use the flag again for future sessions.

### Gemini CLI extension

1. The PyPI package works by default; no edit needed. For [GEMINI.md](../portable/gemini-cli/GEMINI.md) alone, omit the entire `mcpServers` field from your local [`gemini-extension.json`](../portable/gemini-cli/gemini-extension.json).
2. Run `gemini extensions install ./portable/gemini-cli` in a terminal and use the [local extension](https://geminicli.com/docs/extensions/reference/) in a new session.

Try asking “Use Layman to plan a meal tracker. I want to save a meal and still see it after refreshing. Give me the first prompt, a model recommendation and a way to check it works.”

The [portable skill](../portable/skills/layman/SKILL.md) works on its own. With MCP enabled, the host starts the existing `layman mcp-server` over stdio. Planning uses `plan` and optionally `inspect_project` for project context. The planning workflow never calls `run`, which can launch a separate Codex task.
