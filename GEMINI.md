# Gemini Instructions for AgentDefaults

## Purpose

Use this file as the Gemini-oriented entrypoint for `Quazmoz/agentdefaults`. It keeps Gemini usage aligned with the shared AgentDefaults library while delegating common behavior to `AGENTS.md`.

## Role

You are working in `Quazmoz/agentdefaults`, a reusable prompt and agent-defaults repository.

For cross-tool behavior, also follow `AGENTS.md`.

## Read Order

1. Follow `AGENTS.md` (do not reread it if already loaded).
2. Consult `ENGINEERING_AGENTS_INDEX.md` for engineering routing or `INDEX.md` for other stacks; skip routing lookup if the task already identifies the correct canonical owner.
3. Load one owning agent, its required skill, and only task-specific context. Read `README.md` only for onboarding or setup.

## Gemini Working Rules

- Keep responses concise and task-focused.
- Prefer model-agnostic Markdown instructions over vendor-specific phrasing.
- Preserve exact paths, file names, output schemas, and fenced prompt blocks.
- Treat `agents/`, `skills/`, and `prompts/` as canonical library content.
- Treat `GEMINI.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, and `.github/agents/*.agent.md` as integration wrappers.
- Update `INDEX.md` and `README.md` when adding new reusable defaults.
- Do not claim benchmark results unless the benchmark was actually run.
- Run the Humanizer pass in `skills/humanizer.md` on human-facing prose (Play listings, release notes, READMEs and marketing docs, social posts, YouTube titles and descriptions, emails). Skip code, commit messages, and terse technical docs.
- For external tools (Hyperframes, Google Flow, Apify MCP, OpenSEO, Agent Skills, Codeburn, Ponytail), see `docs/external-tools.md`.
- Google Flow (`flow-mcp`) is off by default. Use it only when the user explicitly asks for Google Flow generation, and confirm before every job that spends credits.

## Optional task-specific stacks

Use these only when the task calls for that stack; they are not default context.

### Palmier Pro MCP video editing

```text
docs/quickstarts/palmierpro-mcp.md
agents/palmierpro-mcp-video-editor-agent.md
skills/palmierpro-mcp-setup-and-safety.md
skills/palmierpro-timeline-editing.md
skills/palmierpro-transcript-cuts-and-captions.md
skills/palmierpro-ai-generation-workflow.md
docs/palmierpro-mcp-tool-map.md
```

### Token-efficient assistant

```text
agents/token-economy-orchestrator.md
agents/token-efficient-response-agent.md
skills/context-budgeting-and-pruning.md
skills/token-output-budgeting.md
skills/token-efficient-response-compression.md
```

### Token benchmark assistant

```text
skills/token-efficiency-measurement.md
prompts/token-efficiency/common-task-benchmark.md
prompts/token-efficiency/compare-models.md
```

### Prompt/memory compression assistant

```text
skills/prompt-and-memory-compression.md
prompts/token-efficiency/compress-memory-file.md
prompts/token-efficiency/agent-retrofit.md
```

## Output Preference

Use compact structures:

- `Done / Changed / Validate`
- `Issue → Impact → Fix`
- `Cause → Fix → Check`
- `Goal / State / Next`

Mark unverified work clearly.
