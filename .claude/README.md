# Claude Code Project Integration

## Purpose

Document the checked-in Claude runtime configuration separately from the canonical instruction layer. For installation, repair, and updates, use the [repository-local tooling guide](../prompts/ponytail-graft/README.md).

## Instruction and skill routing

`CLAUDE.md` imports `AGENTS.md`; follow shared selective routing and load only the owning canonical agent and needed skills. The runtime configuration does not replace those instructions or grant authority.

- `.claude/skills/youtube-edit/SKILL.md`: native `/youtube-edit` router to local file-based editing. See the [video editing quickstart](../docs/quickstarts/claude-video-editing.md).
- `.claude/skills/humanizer/SKILL.md`: native prose editing skill.
- `.claude/skills/ponytail*/SKILL.md`: installed Ponytail skill surfaces.

## Checked-in runtime hooks

The source of truth is `.claude/settings.json`.

| Claude event | Current command |
|---|---|
| UserPromptSubmit | `.agent-tools/ponytail-graft/bin/ponytail-hook.cjs track` |
| SessionStart (startup/resume/clear/compact) | `.agent-tools/ponytail-graft/bin/ponytail-hook.cjs activate` |
| SessionStart | `.trail/hook.cjs session-start` (shared learning hook) |
| SubagentStart | `.agent-tools/ponytail-graft/bin/ponytail-hook.cjs subagent` |

Ponytail lifecycle hooks return immediately unless `AGENTDEFAULTS_PONYTAIL_NATIVE=1` is explicitly set for the session. The shared Trail session-start hook remains active and can surface relevant learnings, including its offline fallback.

The checked-in settings contain no Graft status line, Graft hook entries, or Graft command allowlist. Bootstrap or local configuration may change the effective runtime. Inspect actual settings and installed tools before making compatibility claims.

Trail-code is the renamed successor to Graft and provides shared learnings. Use the existing Trail setup for this migrated repo. The pinned `node .agent-tools/ponytail-graft/bin/graft.cjs ...` launcher is a legacy compatibility path, not a replacement for Trail's learning integration. Do not initialize both graph integrations. See [tooling documentation](../docs/AGENT_TOOLING.md) for bootstrap and generated-file ownership.

## Troubleshooting and validation

Check loaded instructions, the selected canonical stack, effective permissions, hook configuration, and installed Node/tool versions in that order. Do not infer permissions from tool availability, weaken approval boundaries, or write secrets to settings/hook command lines.

Run `python3 scripts/validate-agentdefaults.py` after changes. Verify actual local Claude/runtime behavior separately when touching integration.
