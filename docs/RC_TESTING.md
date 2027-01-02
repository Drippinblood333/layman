# Layman v1.0.0-rc.3 自助试用（约 15 分钟）/ Self-serve RC trial (~15 minutes)

谢谢你帮忙试用！目标只有两个：装得上、用得顺。哪里卡住，就在哪里告诉我们——卡住本身就是最有价值的反馈。

Thanks for trying the release candidate! The only goals are: it installs, and it feels smooth. Wherever you get stuck is exactly what we want to hear — getting stuck is the most valuable feedback.

## 开始前 / Before you start

- 需要已安装并登录 Codex CLI（ChatGPT 订阅）。试用会占用你自己的 Codex 订阅额度，不用付费 API，也不会产生额外费用。
- 不用你的私人项目，找个空目录就行。可以随时停下，不用做完。
- You need Codex CLI installed and signed in (ChatGPT subscription). The trial uses your own Codex subscription allowance — no paid API, no extra charges.
- Use an empty folder, not a private project. You can stop at any point; finishing is not required.

## 第 1 步：安装 / Step 1: Install

### 首选 PyPI 1.0.0 / Recommended for the trial

有 Python 3.11+ 时，运行下面的一行命令安装 Layman。

With Python 3.11+, install Layman from PyPI in one command.

```bash
pip install layman-agent
```

然后运行 `layman setup --mode plus` 安装 Codex 插件，重启 Codex 并直接进入第 2 步。

Then run `layman setup --mode plus` to install the Codex plugin. Restart Codex and skip to step 2.

### 指定 GitHub 候选版 / Testing the exact GitHub release candidate

要验证 [v1.0.0-rc.3 独立安装包](https://github.com/Drippinblood333/layman/releases/tag/v1.0.0-rc.3)，请跳过 PyPI，按系统选一条命令。脚本会下载并校验安装包，配置 Plus 模式。

To test the exact [v1.0.0-rc.3 standalone build](https://github.com/Drippinblood333/layman/releases/tag/v1.0.0-rc.3), skip PyPI and choose one command below. The script downloads and verifies the package and sets up Plus mode.

**Windows PowerShell**

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/Drippinblood333/layman/main/install.ps1))) -Version v1.0.0-rc.3 -Mode plus
```

**macOS / Linux**

```bash
curl -fsSL https://raw.githubusercontent.com/Drippinblood333/layman/main/install.sh | LAYMAN_VERSION=v1.0.0-rc.3 LAYMAN_MODE=plus sh
```

装完重启 Codex，开一个新任务。
After installing, restart Codex and open a new task.

## 第 2 步：检查 / Step 2: Check

```bash
layman doctor
```

看它报什么。如果报错，把报错信息记下来（路径、密钥打码），直接跳到第 4 步反馈——这就是我们要找的卡点。
See what it reports. If it errors, note the message (redact paths and keys) and jump to step 4 — that stuck point is what we're looking for.

## 第 3 步：做个小任务 / Step 3: Try a small task

在 Codex 新任务里，把下面这句原样发出去（用一个空目录）：
In a new Codex task, in an empty folder, send this as-is:

```
$layman-auto 帮我做一个待办清单小工具：能添加待办、能列出全部待办，空标题不许保存。做完验证一下，告诉我结果。
```

看三件事：它有没有先把计划说清楚、有没有告诉你下一步、结果对不对。
Watch three things: does it explain the plan first, does it tell you the next step, and is the result right?

## 第 4 步：反馈（2 分钟）/ Step 4: Feedback (2 minutes)

请在反馈表的“其他想说的”中注明安装方式（PyPI 1.0.0 或 GitHub rc.3），方便复现问题。

In “Anything else?”, mention which package you tried (PyPI 1.0.0 or GitHub rc.3) so we can reproduce issues.

https://github.com/Drippinblood333/layman/issues/new?template=rc-feedback.yml

请不要填写 API 密钥、私人提示词、个人信息或私人项目代码。
Please do not include API keys, private prompts, personal data, or private project code.

## 说明 / Notes

- GitHub 候选版的已知限制见发布页说明。
- 你的反馈会如实标注为“RC 异步自助试用”，不会包装成别的证据。
- See the GitHub release page for known limitations of the candidate.
- Your feedback is recorded honestly as an asynchronous self-serve RC trial, nothing more.
