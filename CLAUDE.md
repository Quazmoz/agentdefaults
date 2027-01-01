# Claude Code Instructions for AgentDefaults

@AGENTS.md

## Purpose

This is the thin Claude Code adapter for `Quazmoz/agentdefaults`. The imported `AGENTS.md` supplies shared repository rules; this file adds only Claude-specific routing and usage guidance.

Do not duplicate canonical agent behavior here.

## Engineering Routing

Select exactly one primary owner from the routing table in the imported `AGENTS.md` before loading task-specific context. Use `ENGINEERING_AGENTS_INDEX.md` only for ambiguous or overlapping routes.

## Creative Routing

For local file-based YouTube editing, route to:

```text
agents/claude-code-video-editor-agent.md
+ skills/claude-code-video-editing.md
+ config/video-editing/channel-style.md
```

The native Claude Code entrypoint is `/youtube-edit`, defined by `.claude/skills/youtube-edit/SKILL.md`. Use [`docs/quickstarts/claude-video-editing.md`](docs/quickstarts/claude-video-editing.md) for setup and workflow details.

Do not route Palmier timeline work through this local stack. Palmier project/timeline editing remains owned by `agents/palmierpro-mcp-video-editor-agent.md` and its Palmier skills.

## Claude Code Working Rules

- The standalone `@AGENTS.md` import is the shared instruction layer. Do not duplicate it or preload every canonical agent or skill.
- Use only the selected stack and task-relevant evidence. All shared authority, safety, validation, and untrusted-data rules remain in effect. Claude tool permissions do not grant additional authority.
- For human-facing prose, use the native `/humanizer` skill according to AGENTS.md; skip it for code, commit messages, and terse technical docs.
- Run `python3 scripts/validate-agentdefaults.py` after changes; use the relevant specialist checks and acceptance cases when changing a stack.
- If diagnosing instruction loading, inspect Claude's loaded instructions and memory rather than assuming the import succeeded.

<!-- ponytail:start -->
## Implementation economy (Ponytail)

Prefer the simplest correct change: reuse repository code, standard library and existing platform/dependency capabilities before adding new code. These are defaults, not a ban on necessary abstractions, architecture, tests, accessibility or safeguards. Scale investigation and verification to risk. Use the optional Ponytail skills for dedicated simplification work. Native lifecycle modes require explicit session opt-in. Repository/task authority and evidence override optimization preferences.
<!-- ponytail:end -->

<!-- ponytail-graft-local:start -->
## Repository-local agent tools

This repository pins Ponytail and Graft under
`.agent-tools/ponytail-graft/`. Run every Graft command as
`node .agent-tools/ponytail-graft/bin/graft.cjs ...`; any bare `graft ...`
example in generated Graft guidance is shorthand for that repository-local
launcher. Never substitute a global `graft` or an unpinned `npx` invocation.
Ponytail governs implementation economy; Graft supplies repository evidence,
especially for Ponytail ladder rung 2 (reuse what already exists).
<!-- ponytail-graft-local:end -->
