---
title: MRA tool guidance for agents lives in one shared skill whose tool table is checked against the server
author: Quinn
date: 2026-12-06
branch: main
cost: { minutes: 8, tokens: 193912 }
id: l-4bfdad04
scope: repo
status: active
src: agent
touches:
  - skills/mra-mcp-tool-usage.md
  - ".github/skills/mra-tools/SKILL.md"
  - scripts/validate-mobile-release-automation-stack.py
---

## Decided
GitHub Copilot's MRA skill is a short adapter that points to one shared canonical skill, so Claude, Codex and Copilot all read the same tool contract. The skill's tool catalog has one table row per MCP tool, and the mobile stack validator diffs those rows against the tools the secure server registers. Adding, renaming or removing a tool without updating the table fails validation.

No .vscode/mcp.json is committed. It would offer a server that depends on one operator's local venv, Keychain and macOS approval dialog to everyone who opens the repo. The setup snippet lives in the Copilot skill instead.

## Tried and ruled out
Taking risk tiers from tool docstrings: they are inconsistent. Tiers were read from code instead: which tools call the approval gate and which risk tags they set.

## Watch out
The legacy mcp_server.py is excluded from the parity check because it isn't the supported surface. The Copilot cloud coding agent cannot use MRA at all, since it has no Keychain, Bitwarden session or approval dialog. VS Code's own Allow prompt for a tool call is not MRA approval.

In the code: skills/mra-mcp-tool-usage.md (rows `| \`tool\` |` under "## Tool Catalog"); .github/skills/mra-tools/SKILL.md; scripts/validate-mobile-release-automation-stack.py mcp_tool_names() and check_mcp_tool_catalog() parse server.tool() decorators and register() bodies in tools/mobile-release-automation/mra/*.py.
