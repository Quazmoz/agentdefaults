---
title: "Google Flow runs in Vivaldi through a small launcher, stays off by default, and needs a yes before spending credits"
author: Quinn
date: 2026-12-24
branch: main
cost: { minutes: 27, tokens: 256063 }
id: l-160729ff
scope: repo
status: active
src: agent
touches:
  - docs/external-tools.md
---

## Decided
Quinn wants Google Flow photo and video generation available on demand only: registered per machine but disabled, never in the committed MCP configs, version pinned, and a confirmation before every job that spends credits. The browser is Vivaldi, not Chrome, even though the tool targets Chrome.
In the code: tools/flow-mcp/vivaldi-launcher.sh is the FLOW_MCP_CHROME value; setup is in docs/external-tools.md under Google Flow.

## Tried and ruled out
- Pointing the tool straight at the Vivaldi binary. The first CDP client to attach to a tab before Vivaldi's UI settles hangs that tab for good ("Timed out waiting for CDP command Page.enable"). Attaching 2 seconds or more after launch worked.
- Having the launcher probe the tab until it answers. The early probe causes the same permanent hang, so it waits for the UI target and then a fixed delay.
- Leaving Vivaldi's session restore alone. The tool prefers an existing Flow tab and picked a restored background tab that never answered, so the launcher clears saved session tabs in the tool's own profile.
- The upstream agent plugin. It registers the server enabled and only warns above 4 outputs.

## Watch out
- Flow Agent chat (flow_agent) still hangs in Vivaldi because it opens a background tab. Image and video generation work.
- After a Google sign-in, cookies reach disk with a delay, so "not signed in" right after signing in can be stale for about 30 seconds.
- flow_generate makes 2 outputs unless count is set.
