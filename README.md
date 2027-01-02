# Layman

**Layman turns plain words into a plan, a next command, and a verified Codex run — for people who don't write prompts.**

[中文说明](README.zh-CN.md) · [Install](#install) · [First use](#first-use)

## A 30-second demo

*Illustrative Codex conversation, paraphrased. For an offline plan, use `layman plan --brief`.*

> **You** · `$layman` I want to remember what I ate today. Where should I start?<br>
> **Layman** · Start with a Save button and today's list. Use `$layman-auto` to build it and check that meals stay on the list after a refresh.<br>
> **You** · `$layman-auto` Make a page where I can save meals and see today's list. Check that my meals are still there after a refresh.<br>
> **Codex** · Built the page and tested it in a browser.<br>
> **Layman** · After saving “Noodles” and refreshing, I saw “Noodles” exactly once on today's list. Other browsers are untested.

For Codex Plus child tasks, Layman **automatically picks the model and reasoning effort** using `heuristic-v1` (uncalibrated). The defaults are Fast (GPT-6 Luna/low), Balanced (GPT-6.2 Sol/medium) and Deep (GPT-6.3 Astra/high).

## Install

Choose one way to use [layman-agent 1.0.0 on PyPI](https://pypi.org/project/layman-agent/) with Python 3.11+.

| Method | Command |
| --- | --- |
| Install in the current environment | `pip install layman-agent` |
| Install as an isolated CLI | `pipx install layman-agent` |
| Run once without installing globally | `uvx --from layman-agent layman` |

Try `layman plan --brief` or `uvx --from layman-agent layman plan --brief` and type your idea. Offline planning works without Codex, login or setup.

For the demo above, install with pip or pipx, sign in to Codex CLI with ChatGPT, run `layman setup --mode plus` and restart Codex.

[GitHub v1.0.0-rc.3](https://github.com/Drippinblood333/layman/releases/tag/v1.0.0-rc.3) · [Standalone installation](docs/INSTALL.md#standalone-installation) · [Install from source](docs/INSTALL.md#source-installation) · [15-minute trial](docs/RC_TESTING.md)

[Six-month product roadmap (中文, Dec 2026–May 2027)](docs/ROADMAP_2026-12_2027-05.md)

![Layman illustrated walkthrough](docs/assets/layman-demo.gif)

[Installation](docs/INSTALL.md) · [Architecture](docs/ARCHITECTURE.md) · [Product direction](docs/PRODUCT_DIRECTION_2026-08-12.md) · [Security](docs/SECURITY.md) · [Benchmarks](docs/BENCHMARKS.md) · [Release status](docs/V3_RELEASE_CHECKLIST.md)

## One outcome, four entry points

Our goal is a lightweight way to clarify ideas, craft prompts, and choose a model and reasoning effort. See [portable platforms and verification status](docs/PORTABLE_CORE.md#english) for Claude Code, Gemini CLI, Antigravity, WorkBuddy, the DeepSeek API preset and manual app templates.

Layman preserves your request, suggests next steps, and sets file, tool, and output budgets. It asks for clarification when it recognizes certain vague phrases.

| Entry point | What the user gets |
|---|---|
| `$layman` | Idea-to-result guidance or execution in plain language |
| `$layman-status` | Evidence-based project stage and the single best next task |
| `$layman-auto` | One unchanged task executed through the easiest reliable Plus route |
| `$layman-router` | Setup, diagnosis, recovery, and explanation for API routing |

Layman composes only the modules needed for the task: context selection, workflow, model routing, safety, tool limits/output targets, and verification guidance. A project is never called release-ready merely because test or CI files exist.

## Plus and API modes

Plus execution requires ChatGPT sign-in. Separate API routing requires an API key. Check the reported evidence before trusting a successful exit. Token optimization is experimental, and savings in the default workflow remain unproven.

| Capability | ChatGPT login | OpenAI API key |
|---|---:|---:|
| Understand project progress | Yes | Yes |
| Turn an idea into a scoped outcome | Yes | Yes |
| One-task automatic Codex execution | Yes, Experimental | Requires ChatGPT login |
| Context, compaction, file/tool limits, and final-output target | Yes, Experimental | For `model="auto"`: exact-text dedup opt-in, route-specific verbosity, and hard output cap |
| Transparent Responses `model="auto"` routing | No | Yes, Beta |
| Local usage and fallback dashboard | Demo only | Yes |

A ChatGPT subscription does not include API billing. Layman never retries a Plus task through an API key and never presents subscription calibration as measured API invoice savings.

## First use

Source installs need only runtime dependencies. Use the [full virtual environment paths](docs/INSTALL.md#source-installation) without activating the environment. The shorthand `layman` below assumes the executable is on your PATH.

In Codex, ask in ordinary language:

```text
Use $layman to turn my meal-tracking app idea into the smallest working version.
Use $layman-status to explain how far this project has progressed.
Use $layman-auto to implement the next task and verify it.
```

The equivalent CLI accepts the clipboard in these examples, or standard input when `--clipboard` is omitted, so task text need not be placed in command history:

```powershell
layman status
layman plan --brief --clipboard
layman run --dry-run --clipboard
layman run --clipboard
```

`plan --brief` shows clarification, permissions, budgets, next steps and acceptance/
stop conditions without internal routing diagnostics. It does not execute a task
or verify readiness. Omit `--brief` for the unchanged full JSON interface.

An independent CLI/MCP task containing only "continue" or "继续" does not identify
the previous goal. Layman asks for the original task, remaining outcome and latest
verification before starting a new execution. Supply a concise summary, not the
whole conversation. Concrete continuation requests and quoted text are unchanged;
this does not pause a separately saved ongoing goal or request new permission.

Before execution, Layman checks native resolved configuration without retaining its
text. Existing developer instructions are left to Codex rather than overwritten
by Layman's guidance. If the check is unavailable, Layman also avoids an override;
original task text, sandbox and hard budgets remain unchanged. Results identify
the instruction policy, not the instruction contents.

API users can preview every Codex configuration change before applying it:

```powershell
layman setup --mode api
layman codex enable --dry-run
layman codex enable --apply
layman start
```

`layman uninstall` removes the Layman plugin and local marketplace, then restores Layman-managed Codex settings. Local usage data and backups remain unless `--purge-data` is explicitly supplied. Purging is refused unless Codex references are removed, the data directory carries a Layman ownership marker, Layman created that directory, and every remaining entry is on the managed-path manifest.

## How optimization works

- **Understand:** inspect bounded repository structure without retaining file contents and distinguish evidence from proof.
- **Select:** choose only the relevant workflow and context modules.
- **Route:** select fast, balanced, or deep model effort with a deep floor for high-risk work.
- **Execute:** use an ephemeral Plus task or the compatible local Responses API route. Layman Auto blocks destructive local execution by default; the API proxy does not inspect or control downstream tool side effects.
- **Verify:** instruct Codex to run the smallest meaningful test or manual check and report the evidence; callers must inspect that evidence before treating the result as verified.
- **Explain:** return outcome, verification, remaining risk, and one next step instead of full logs.

API context deduplication remains opt-in with `metadata.layman_context_mode="safe"`. It removes only exact old prose duplicates and preserves the current user message, system/developer instructions, code blocks, and tool content. Telemetry excludes prompts, code, tool arguments, API keys, and answer text.

Plus/Codex and the API proxy share the same automatic routing defaults.

| Tier | Model | Reasoning effort | API verbosity |
| --- | --- | --- | --- |
| Fast | `gpt-6-luna` | Low | Low |
| Balanced | `gpt-6.2-sol` | Medium | Low |
| Deep | `gpt-6.3-astra` | High | Medium |

The Codex catalog marks `gpt-reserve` as API-supported. We found no [official API price](https://platform.openai.com/pricing/) for it on 2026-12-29, so Fast stays on Luna.

Routing with `heuristic-v1` remains uncalibrated pending the repository's 30-case blinded adaptive-reasoning evaluation, which requires explicit spend approval and human review.

### Repeated tool output compression (experimental, opt-in)

An opt-in, reversible repeated-log encoder is available for automatic API tool outputs and as `layman compact-output`. It follows RTK's repeated-lines-with-counts strategy without vendoring its code. [Offline measurements](docs/BENCHMARKS.md#lossless-repeated-tool-output-offline-only) establish exact reconstruction and smaller synthetic log bytes, not total task-token savings. It does not automatically intercept Plus shell tools.

Experimental: exact text restoration does not guarantee equally correct model answers. In a [paired synthetic log-extraction pilot](docs/LOSSLESS_LOG_PILOT_V2_2026-10-18.md), raw input passed the answer gate and encoded input failed it. Lower usage therefore did not qualify as verified savings. Leave encoding off unless your own task-quality checks pass.

A [separate clarified-contract pilot](docs/INDEPENDENT_LOG_CONTRACT_PILOT_2026-10-18.md) has two passing synthetic extraction pairs with lower total tokens. This limited result does not establish general coding or invoice savings, or erase earlier failures.

### GPT-6 stable-prefix caching (opt-in)

GPT-6 cache writes cost money, so Layman does not guess what is stable or enable explicit caching globally. For a repeated API workload, put the shared prefix first, mark its final `input_text`, `input_image`, or `input_file` block, and supply a non-secret key. Layman removes its own control metadata before forwarding the request, adds the 30-minute explicit policy, and reports cache reads/writes in the local dashboard.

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
      {"type": "input_text", "text": "Repeated project instructions", "prompt_cache_breakpoint": {"mode": "explicit"}},
      {"type": "input_text", "text": "The current request"}
    ]
  }]
}
```

Use this only after a representative benchmark shows repeated prefixes and net savings. Ordinary one-off tasks keep normal implicit caching.

## Relationship to other open-source projects

| Project | Primary optimization layer | Layman 1.0 approach |
|---|---|---|
| Caveman | Visible answer compression | Concise outcome/verification/risk output target |
| RTK | Shell and tool output compression | Tool-output budgets; external adapter planned instead of vendoring Rust |
| Spec Kit | Specification-driven workflow | Smallest-outcome and acceptance-criteria workflow selection |
| Superpowers | Composable development skills | Progressive, task-specific skill loading |
| Claude Code Router | Provider and model routing | Codex-first Plus and Responses routing with safety floors |

Layman does not vendor code from these projects in 1.0. It combines compatible capabilities through its own control layer, keeping future adapters isolated and license-auditable. See [architecture](docs/ARCHITECTURE.md) and [third-party notices](THIRD_PARTY_NOTICES.md).

## Honest validation status

- The full local unit and integration suite passes; the release checklist records the dated evidence.
- The deterministic routing matrix contains 300 cases, including the high-risk deep floor.
- The fresh [2026-10-09 Plus calibration](docs/PLUS_CALIBRATION_2026-10-09.md) completed 36/36 executions with complete usage and no failures or tool calls. Auto routing used 1.70% more aggregate total tokens than the always-deep baseline; median paired reduction was zero. Human quality scores remain absent, so this is execution coverage, not quality acceptance or release readiness.
- The historical 30-pair report records hidden validation of 30/30 versus Direct's 29/30 and 19.54% more paired-median total tokens for Layman. It uses an older measurement protocol and is not pooled with current results. The [current implementation-task pilot](docs/TOKEN_PILOT_2026-10-09.md) also cannot close the public savings gate.
- Token optimization therefore remains Experimental. Layman claims no fixed savings percentage.
- API routing remains Beta until a release-grade live API benchmark exists.

See the [latest Plus calibration](docs/PLUS_CALIBRATION_2026-10-09.md), [historical negative token report](docs/TOKEN_OPTIMIZATION_2026-07-16.md), [release gates](docs/RELEASE.md), [recovery guide](docs/RECOVERY.md), and [contributing guide](CONTRIBUTING.md). Licensed under [MIT](LICENSE).
