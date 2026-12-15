# Claude Code Instructions for AgentDefaults

@AGENTS.md

## Purpose

This is the thin Claude Code adapter for `Quazmoz/agentdefaults`. The imported `AGENTS.md` supplies shared repository rules; this file adds only Claude-specific routing and usage guidance.

Do not duplicate canonical agent behavior here.

## Engineering Routing

For engineering tasks, select exactly one primary owner before loading task-specific context. Follow the shared routing rules in `AGENTS.md`; use `ENGINEERING_AGENTS_INDEX.md` for ambiguous or overlapping routes:

| Primary task | Canonical agent | Required skill |
|---|---|---|
| GitHub Actions workflows/actions, reusable workflows, runner/token/OIDC/artifact/cache trust, Actions release automation, debugging, or qualification | `agents/github-actions-engineer.md` | `skills/github-actions-engineering.md` |
| Google Play release automation, RevenueCat monetization configuration, or AdMob inventory: uploading bundles to testing tracks, promoting releases, products, entitlements, offerings, packages, apps, and ad units | `agents/mobile-release-automation-engineer.md` | `skills/mobile-release-automation-orchestration.md` |
| DevOps/platform/infrastructure/CI/CD/Kubernetes/SRE outside a narrower specialist route | `agents/principal-devops-engineer.md` | `skills/production-devops-engineering.md` |
| Cybersecurity-focused DevOps review, hardening, incident analysis, or security-sensitive release work | `agents/devsecops-security-engineer.md` | `skills/devsecops-security-engineering.md` |
| DevOps/platform documentation, docs-as-code, runbooks, Markdown, Mermaid, diagrams | `agents/devops-documentation-engineer.md` | `skills/devops-documentation-engineering.md` |
| Behavior-preserving codebase de-slop/refactoring, stale comments/docstrings, duplication, dead residue, abstraction inflation, brittle tests, dependency/config drift, or practical efficiency cleanup | `agents/codebase-maintenance-engineer.md` | `skills/codebase-de-slop-and-refactoring.md` |
| AI/LLM/agent/RAG/MCP/eval/inference/prompt work | `agents/principal-ai-engineer.md` | `skills/production-ai-engineering.md` |
| Materially cross-domain AI + platform work | `agents/principal-ai-devops-engineer.md` | `skills/production-ai-devops-engineering.md` |

Preserve specialist routing from `ENGINEERING_AGENTS_INDEX.md`, including `agents/github-actions-engineer.md`, `agents/devsecops-security-engineer.md`, `agents/devops-documentation-engineer.md`, `agents/codebase-maintenance-engineer.md`, `agents/mobile-release-automation-engineer.md`, `agents/agent-architect-builder.md`, and `agents/automation-platform-selection-advisor.md`.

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
