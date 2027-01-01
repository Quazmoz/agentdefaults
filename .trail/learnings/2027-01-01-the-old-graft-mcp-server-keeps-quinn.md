---
title: The old graft MCP server keeps breaking CI by rewriting the Cursor hooks with machine paths
author: Quinn
date: 2027-01-01
branch: main
cost: { minutes: 38, tokens: 880188 }
id: l-7a8c24d0
scope: repo
status: active
src: agent
touches:
  - scripts/test-agent-tooling-policy.py
  - scripts/validate-agentdefaults-core.py
  - ".github/workflows/validate.yml"
  - tools/mobile-release-automation/mra/play.py
---

## Decided
- The Cursor hooks file must keep relative commands; the tooling policy test enforces it. When it shows up modified without anyone editing it, restore it instead of committing it.
- The source is a user-level `graft mcp` server (0.30.1) that starts with each session and "refreshes" agent wiring. Trail replaced Graft, so the lasting fix is removing that server from the user's own configuration.
- CI now runs the release-tool unit tests even when the contract suite fails, because one red step had hidden another.
- The screenshot check follows Play Console Help answer 9866151 as read on 2027-01-01: long side at most 2.3x the short side. The release tool had used 2x and refused native 1080x2400 phone captures that the capture tool accepts.
- Refusing to cancel an in-review submission is now the default for every Play edit commit, not something each caller adds. Tester updates and mapping-file uploads had been missing it.
- Promotion skips draft releases unless version codes are named, and the approval dialog shows the version codes passed from the dry run.

## Tried and ruled out
- Re-committing the relative version (several times in December): the next session rewrote it again.

## Watch out
- Markdown validation now asks git for its file list, so ignored audit folders no longer fail it locally.

In the code: .cursor/hooks.json, scripts/test-agent-tooling-policy.py, scripts/validate-agentdefaults-core.py, .github/workflows/validate.yml
- A network failure during a commit is reported as `outcome_unknown`: re-read live state before retrying.
- Running MCP servers keep the old code until they are restarted.

In the code: tools/mobile-release-automation/mra/play.py, play_management.py, mcp_play_mutations.py
