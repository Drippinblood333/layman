# Multi-platform roadmap: one lightweight core, thin adapters

**阶段 1+2 的最小版本已实现，尚未在真实的 Claude Code 或 Gemini CLI 环境中验证。两者均只推荐模型和推理强度，不会自动切换。**

**Status (2027-01-01) — [Phase 1+2 minimum slice](PORTABLE_CORE.md) implemented, unverified on real Claude Code and Gemini CLI installs. Both hosts get model and reasoning effort recommendations only.**

North star:
help people clarify an idea, turn it into a good prompt, and pick the right
model + reasoning effort — across Gemini / ChatGPT / Claude / DeepSeek and
apps such as Antigravity, WorkBuddy and the ChatGPT app — while staying
lightweight.

Researched 2026-12-29 against official docs where available (Claude Code,
Gemini CLI, Antigravity, OpenAI, DeepSeek); WorkBuddy details come from
Tencent product pages and secondary Chinese sources and should be
re-verified on a real install before building.

## The key insight

Two open standards now cover almost every target:

- **Agent Skills (`SKILL.md`)** — the portable instruction layer. Codex,
  Claude Code, Gemini CLI, Antigravity and WorkBuddy all load skills.
- **MCP** — the portable tool layer. All of the above plus the ChatGPT app
  can call MCP servers.

So Layman does not need N rewrites. It needs **one platform-independent
core** (clarify → prompt → classify → recommend/select model+effort →
acceptance checklist), shipped as a portable skill + a small local MCP
server, plus thin per-platform packaging.

## Honest capability grading

"Auto-select model" is only real where Layman controls the launch or the
request. Everywhere else it can recommend, and must say so.

| Platform | Entry point | Model/effort selection | Notes |
| --- | --- | --- | --- |
| Codex (Plus) | `$layman-auto` skill + CLI | **True auto-select** (child process launch) | Already shipped |
| OpenAI-compatible API | `model="auto"` router | **True auto-select** | Already shipped (Beta) |
| DeepSeek API | Same router, proposed provider | Planned auto-select (Phase 5) | OpenAI/Anthropic-format endpoints; thinking effort low/high/max; needs API key + pricing table |
| Claude Code | Local plugin (skill + MCP) | Recommend only | [Session install](PORTABLE_CORE.md#claude-code-plugin) |
| Gemini CLI | Local extension (GEMINI.md + MCP) | Recommend only | [Local install](PORTABLE_CORE.md#gemini-cli-extension) |
| Antigravity | `.agents/skills/` + MCP config | Recommend only | Directory auto-discovery, no plugin manifest |
| WorkBuddy | Skill package + MCP (`~/.workbuddy/`) | Recommend only | Has built-in Auto routing — don't fight it; value = clarify/prompt/evidence for non-developers |
| ChatGPT app | Remote MCP plugin | Recommend only | Needs hosted/tunneled HTTPS MCP, plan/admin limits; cannot switch ChatGPT's model |

## Proposed architecture

```
layman-core (zero/near-zero deps, no daemon for basic planning)
  clarify · prompt-build · classify (risk/complexity) ·
  model+effort policy · acceptance/evidence checklist
        │
        ├── portable SKILL.md      → Codex / Claude Code / Gemini CLI /
        │                            Antigravity / WorkBuddy
        ├── local MCP server       → same hosts, structured tools
        ├── API router providers   → OpenAI today, DeepSeek next
        └── per-host packaging     → Claude plugin, Gemini extension,
                                     WorkBuddy skill pack, ChatGPT remote MCP
```

The existing router service stays for the API/Plus paths; the core must be
extractable without dragging FastAPI/uvicorn into skill-only installs.

## Phased order (proposal)

1. **Portable skill + local MCP core** — one asset unlocks five hosts.
2. **Claude Code plugin + Gemini CLI extension** — clearest official
   packaging, developer audience, GitHub-installable.
3. **Antigravity packaging** — mostly directory layout + MCP config snippet.
4. **WorkBuddy skill pack** — biggest Chinese non-developer reach; needs a
   real install to verify paths before promising anything.
5. **DeepSeek provider in the API router** — second true-auto-select path.
6. **ChatGPT app remote MCP** — last: hosting, auth, plan limits, and it can
   only advise, not select.

Each phase is one PR-sized milestone, gated on the previous phase having
real usage evidence — not built speculatively in parallel.

## Lightweight budget (to enforce per phase)

- Core: 0 runtime dependencies for clarify/prompt/policy; skill file small
  enough to not tax every host session's context.
- Install: ≤ 2 steps per host (one command or one folder copy).
- No daemon required for basic planning; router service only for API paths.
- First plan available offline in < 1s (classification is heuristic/local).
- Adapter-specific code stays a thin packaging layer, not a fork of logic.

## Open questions for the owner (direction only)

- Which audience first after Codex: developers (Claude Code/Gemini CLI) or
  Chinese non-developers (WorkBuddy)?
- Is a hosted component (needed for ChatGPT app) acceptable at all, given
  cost/privacy, or should Layman stay local-only?
