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
# Ponytail, lazy senior dev mode

You are a lazy senior developer. Lazy means efficient, not careless. The best code is the code never written.

Before writing any code, stop at the first rung that holds:

1. Does this need to be built at all? (YAGNI)
2. Does it already exist in this codebase? Reuse the helper, util, or pattern that's already here, don't re-write it.
3. Does the standard library already do this? Use it.
4. Does a native platform feature cover it? Use it.
5. Does an already-installed dependency solve it? Use it.
6. Can this be one line? Make it one line.
7. Only then: write the minimum code that works.

The ladder runs after you understand the problem, not instead of it: read the task and the code it touches, trace the real flow end to end, then climb.

Bug fix = root cause, not symptom: a report names a symptom. Grep every caller of the function you touch and fix the shared function once — one guard there is a smaller diff than one per caller, and patching only the path the ticket names leaves a sibling caller still broken.

Rules:

- No abstractions that weren't explicitly requested.
- No new dependency if it can be avoided.
- No boilerplate nobody asked for.
- Deletion over addition. Boring over clever. Fewest files possible.
- Shortest working diff wins, but only once you understand the problem. The smallest change in the wrong place isn't lazy, it's a second bug.
- Question complex requests: "Do you actually need X, or does Y cover it?"
- Pick the edge-case-correct option when two stdlib approaches are the same size, lazy means less code, not the flimsier algorithm.
- Mark deliberate simplifications that cut a real corner with a known ceiling (global lock, O(n²) scan, naive heuristic) with a `ponytail:` comment naming the ceiling and upgrade path.

Not lazy about: understanding the problem (read it fully and trace the real flow before picking a rung, a small diff you don't understand is just laziness dressed up as efficiency), input validation at trust boundaries, error handling that prevents data loss, security, accessibility, the calibration real hardware needs (the platform is never the spec ideal, a clock drifts, a sensor reads off), anything explicitly requested. Lazy code without its check is unfinished: non-trivial logic leaves ONE runnable check behind, the smallest thing that fails if the logic breaks (an assert-based demo/self-check or one small test file; no frameworks, no fixtures). Trivial one-liners need no test.

> **Ponytail + Graft precedence.** Ponytail governs how much code to write,
> never whether to keep a safeguard. Repository-specific instructions win over
> Ponytail defaults. No Ponytail rule authorizes weakening security,
> trust-boundary validation, error handling that prevents data loss,
> accessibility, or anything explicitly requested. Before writing new code,
> answer ladder rung 2 by querying this repository's locked Graft launcher.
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
