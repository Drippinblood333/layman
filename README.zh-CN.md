# Layman

**不会写提示词？用大白话说出你的想法，Layman 会列出计划、给出下一条命令，再让 Codex 动手做并验证结果。**

[English](README.md) · [安装](#安装) · [开始使用](#开始使用)

## 30 秒看懂 Layman

*以下是 Codex 对话示例，回复经过简写。想离线看计划，可以用 `layman plan --brief`。*

> **你** · `$layman` 我想记下今天吃了什么，从哪儿开始？<br>
> **Layman** · 先做个保存按钮和一份今日清单。用 `$layman-auto` 做出来，再检查刷新后记录还在不在。<br>
> **你** · `$layman-auto` 做个网页，能记下每顿饭、列出今天吃过的东西。试试刷新后记录还在不在。<br>
> **Codex** · 网页做好了，我在浏览器里试了一遍。<br>
> **Layman** · 保存“牛肉面”后刷新页面，今日清单里仍有这条记录，而且只有一条。其他浏览器还没试过。

在 Codex Plus 子任务中，Layman 按 `heuristic-v1`（未校准）**自动选择模型和推理强度**，默认有快速（GPT-6 Luna／低）、均衡（GPT-6.2 Sol／中）和深入（GPT-6.3 Astra／高）三档。

## 安装

使用 Python 3.11+，从 [PyPI 获取 layman-agent 1.0.0](https://pypi.org/project/layman-agent/)，以下三种方式任选一种。

| 方式 | 命令 |
| --- | --- |
| 安装到当前环境 | `pip install layman-agent` |
| 安装到独立环境 | `pipx install layman-agent` |
| 临时运行，无需全局安装 | `uvx --from layman-agent layman` |

运行 `layman plan --brief` 或 `uvx --from layman-agent layman plan --brief`，按提示输入想法即可离线查看计划，无需安装 Codex、登录或运行 `setup`。

要体验上面的对话，请用 pip 或 pipx 安装 Layman，用 ChatGPT 账号登录 Codex CLI，运行 `layman setup --mode plus`，再重启 Codex。

[GitHub v1.0.0-rc.3](https://github.com/Drippinblood333/layman/releases/tag/v1.0.0-rc.3) · [独立安装包](docs/INSTALL.md#standalone-installation) · [源码安装](docs/INSTALL.md#source-installation) · [15 分钟自助试用](docs/RC_TESTING.md)

[半年产品规划（2026 年 12 月至 2027 年 5 月）](docs/ROADMAP_2026-12_2027-05.md)

![Layman 产品流程演示](docs/assets/layman-demo.gif)

[安装文档](docs/INSTALL.md) · [架构](docs/ARCHITECTURE.md) · [产品方向](docs/PRODUCT_DIRECTION_2026-08-12.md) · [安全](docs/SECURITY.md) · [评测](docs/BENCHMARKS.md) · [发布进度](docs/V3_RELEASE_CHECKLIST.md)

## 四个入口，一个结果

我们希望用轻量的方式帮你理清想法、写好提示词、选好模型和推理强度。Claude Code、Gemini CLI、Antigravity、WorkBuddy、DeepSeek API 预设及应用手动模板见[跨平台指南与验证状态](docs/PORTABLE_CORE.md)。

Layman 会保留你的原始要求，建议下一步，设置文件、工具和输出预算，遇到能识别的含糊说法时会追问。

| 入口 | 作用 |
|---|---|
| `$layman` | 用普通语言把想法推进到带可检查验证证据的结果 |
| `$layman-status` | 根据仓库证据解释项目阶段和最佳下一步 |
| `$layman-auto` | 通过 Plus 登录自动选择可靠路径并执行一次任务 |
| `$layman-router` | 安装、诊断、恢复和解释 API 自动路由 |

Layman 只组合当前任务必要的模块：上下文、工作流、模型路由、安全、工具限制/输出目标和验证指引。发现测试或 CI 文件不等于这些检查已经通过，因此不会据此把项目误报为“可以发布”。

## Plus 与 API 模式

使用 Plus 执行任务需要登录 ChatGPT，独立 API 路由另需 API Key。即使命令成功退出，也要检查验证证据。Token 优化仍属实验性功能，默认流程能否节省 Token 尚未得到验证。

| 能力 | ChatGPT 登录 | OpenAI API Key |
|---|---:|---:|
| 解释项目进度 | 支持 | 支持 |
| 把想法变成最小可用目标 | 支持 | 支持 |
| 单任务自动 Codex 执行 | 支持，实验性 | 仍需 ChatGPT 登录 |
| 上下文、压缩、文件/工具限制与最终输出目标 | 支持，实验性 | 对 `model="auto"` 支持显式文本去重、分档冗长度与硬输出上限 |
| Responses `model="auto"`透明路由 | 不支持 | 支持，Beta |
| 本地使用与回退面板 | 仅演示 | 支持 |

ChatGPT 订阅不等于 API 额度。Plus 任务失败时，Layman 不会自动切换到 API 计费，也不会把订阅校准结果说成实际 API 账单节省。

## 开始使用

普通使用只需安装运行依赖，无需安装测试、审计或打包工具。Layman 不会代装或升级 Codex。源码版请使用[安装文档](docs/INSTALL.md#source-installation)中的虚拟环境完整命令路径，无需激活环境。下方简写 `layman` 的示例仅适用于命令已加入 PATH 的安装方式。

在 Codex 中直接说人话：

```text
Use $layman to 把我的饮食记录想法做成最小可用版本。
Use $layman-status to 告诉我这个项目做到哪一步了。
Use $layman-auto to 完成下一项任务并汇报验证证据。
```

以下 CLI 示例从剪贴板读取任务；省略 `--clipboard` 时也可使用标准输入，因此无需把任务正文放进命令历史：

```powershell
layman status
layman plan --brief --clipboard
layman run --dry-run --clipboard
layman run --clipboard
```

`plan --brief` 只展示澄清问题、权限、预算、下一步、验收与停止条件，隐藏内部路由诊断。
它不会执行任务，也不代表已验证可执行；去掉 `--brief` 仍输出完整 JSON。

独立 CLI/MCP 执行若只收到“继续”，无法确定上次目标，会先请你补充原始任务、
剩余结果和最近验证，不启动模型、不猜任务。给出简短摘要即可，不必粘贴全部对话。
具体的继续任务和引号内文字不受影响；这不会暂停已保存的持续目标，也不是再次索取授权。

执行前会查询 Codex 原生解析后的配置，不保存正文。已有开发指令交由 Codex 保留，
不会被 Layman 的执行说明覆盖；查询不确定时也不覆盖。原始任务、沙箱和硬预算不变，
结果只报告采用了哪种指令策略，不显示用户指令内容。

安装与 API 配置见[安装文档](docs/INSTALL.md)。API 用户修改 Codex 配置前会看到差异预览和备份；`layman uninstall` 会先移除 Layman 插件与本地市场，再恢复受管配置，并默认保留本地数据与恢复备份。只有 Codex 引用已安全移除、目录带有效 Layman 所有权标记、该目录确由 Layman 创建且内容全部属于受管清单时，`--purge-data` 才允许删除。

## 优化闭环

1. 理解：有限度检查仓库结构，不保存文件正文，并区分“证据”和“已经验证”。
2. 选择：只加载任务需要的工作流与上下文模块。
3. 路由：选择 Fast、Balanced 或 Deep，高风险任务不得低于 Deep。
4. 执行：使用临时 Plus 任务或兼容 Responses API 路由；Layman Auto 默认阻断本地破坏性执行，但 API 代理不会检查或控制下游工具副作用。
5. 验证：要求 Codex 执行最小有效测试或人工检查并汇报证据；调用者应检查证据后再认定结果已验证。
6. 汇报：只保留结果、验证、风险和一个最佳下一步。

默认不保存 Prompt、代码、工具参数、API Key 或回答正文。API 去重仅在显式设置 `metadata.layman_context_mode="safe"` 时处理旧历史里的完全相同普通文本。

Plus/Codex 和 API 代理共用以下自动路由默认配置。

| 档位 | 模型 | 推理强度 | API 输出详细程度 |
| --- | --- | --- | --- |
| Fast | `gpt-6-luna` | 低 | 低 |
| Balanced | `gpt-6.2-sol` | 中 | 低 |
| Deep | `gpt-6.3-astra` | 高 | 中 |

Codex 目录将 `gpt-reserve` 标为支持 API，但截至 2026-12-29，[官方 API 价目表](https://platform.openai.com/pricing/)中未查到该模型的价格，因此 Fast 继续使用 Luna。

路由策略 `heuristic-v1` 仍未校准。只有在获得付费调用许可并完成人工复核后，30 个盲测留出任务才能用于下调模型或推理档位。

### 重复工具日志压缩（实验性，显式开启）

参考 [RTK](https://github.com/rtk-ai/rtk) 的重复日志计数策略，Layman 现在提供可完整还原的相邻重复行编码。API 请求设置 `metadata.layman_tool_output_mode="lossless_lines"` 后，只对 `model="auto"` 的字符串 `function_call_output.output` 尝试编码；风险判断仍使用原文。短输出、没有收益的输出、有效 JSON 和围栏代码原样保留，不删错误、不丢调用标识。

本地也可把 UTF-8 日志通过标准输入交给 `layman compact-output`，用 `layman compact-output --restore` 还原。命令不执行输入、不调用模型，也不存储日志。不要把过滤器的退出码当作上游测试成功；管道必须另外保留原命令的退出状态。

在明确行边界的新规范下，[两项独立合成日志提取对照](docs/INDEPENDENT_LOG_CONTRACT_PILOT_2026-10-18.md)已通过同一逐字段检查，出现有限的总 token 下降；这不代表一般开发任务或费用收益。旧失败记录仍保留，默认不开启。详见[全部测量](docs/BENCHMARKS.md#lossless-repeated-tool-output-offline-only)。

“无损”仅指文本可完整还原，不保证模型答案质量不变。在一次[合成日志提取对照](docs/LOSSLESS_LOG_PILOT_V2_2026-10-18.md)中，原文通过答案检查，压缩版未通过，因此即使用量更低，也不算已验证的节省。没有通过自己任务的质量检查前，请保持关闭。

### GPT-6 稳定前缀缓存（显式开启）

GPT-6 的缓存写入本身会产生费用，因此 Layman 不猜测哪些内容稳定，也不会全局开启显式缓存。对于确实重复的 API 工作负载，把共享前缀放在前面，给其最后一个 `input_text`、`input_image` 或 `input_file` 内容块加标记，并提供一个不含敏感信息的键。Layman 会在转发前移除自己的控制元数据，写入 30 分钟的显式缓存策略，并在本地面板展示缓存读取和写入量。

```json
{
  "model": "auto",
  "metadata": {
    "layman_prompt_cache": "explicit",
    "layman_prompt_cache_key": "docs-v1"
  },
  "input": [{
    "role": "user",
    "content": [
      {"type": "input_text", "text": "重复的项目说明", "prompt_cache_breakpoint": {"mode": "explicit"}},
      {"type": "input_text", "text": "当前请求"}
    ]
  }]
}
```

只有代表性基准证明前缀确实重复且净成本下降时才应开启；普通一次性任务继续使用默认隐式缓存。

## 与其他开源项目的关系

| 项目 | 主要能力 | Layman 的融合方式 |
|---|---|---|
| Caveman | 压缩最终回答 | 精简的结果/验证/风险输出目标 |
| RTK | 压缩命令和工具输出 | 工具输出预算；未来以外部适配器集成 |
| Spec Kit | 规格驱动开发 | 最小可用目标和验收标准工作流 |
| Superpowers | 可组合开发 Skills | 按任务渐进加载 Skills |
| Claude Code Router | 模型与提供商路由 | Codex-first 的 Plus/API 路由与安全下限 |

Layman 1.0 没有直接复制这些项目的代码，而是通过原创控制层组合兼容能力，避免代码大杂烩和许可证混乱。详见[架构](docs/ARCHITECTURE.md)与[第三方说明](THIRD_PARTY_NOTICES.md)。

## 诚实的验证状态

- 本地完整单元与集成测试以及 300 案例路由矩阵通过；发布日期证据见发布检查表。
- [2026-10-09 新版 Plus 校准](docs/PLUS_CALIBRATION_2026-10-09.md)已完成 36/36 次执行，用量完整，无失败或工具调用。自动路由总 Token 比固定深度模型基线多 1.70%，配对中位数没有节省。人工质量评分仍为空，因此这里只确认执行覆盖，不代表质量验收或发布就绪。
- 历史 30 组报告记录了 Layman 隐藏验证 30/30、Direct 29/30，以及 Layman 总 Token 配对中位数增加 19.54%。它采用旧测量协议，不与新结果合并；[当前实现任务试跑](docs/TOKEN_PILOT_2026-10-09.md)也未达到公开节省门槛。
- 因此 Token 优化仍为 Experimental，不宣传固定节省比例；API 路由在完成正式真实 API 基准前保持 Beta。

更多信息：[产品方向](docs/PRODUCT_DIRECTION_2026-08-12.md) · [安全](docs/SECURITY.md) · [评测](docs/BENCHMARKS.md) · [Token 负面结果](docs/TOKEN_OPTIMIZATION_2026-07-16.md) · [恢复](docs/RECOVERY.md) · [发布门禁](docs/RELEASE.md)。
