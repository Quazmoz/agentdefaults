---
title: Submit Play listings and a release together with the single-commit MRA tool
author: Quinn
date: 2026-12-27
branch: main
cost: { minutes: 5, tokens: 172304 }
id: l-ca882abc
scope: repo
status: active
src: agent
---

## Decided
Use one MRA tool for a submission that covers several listing locales, several tracks, or listings plus a release. It replaces the private one-off adapters earlier sessions wrote. The commit needs the state value from a dry run, so a Console change in between is refused. Committing without sending for review is allowed only as an explicit argument that the approval dialog spells out.

## Tried and ruled out
Setting the unsent flag automatically when Play refuses to send for review: it would leave changes sitting unsent while the agent reports a submission.
Asking Play to validate an unsent edit: validation has no such option and rejects it, so that path reports validated false.

## Watch out
Screenshots are still outside this tool, so screenshots plus a release still need one custom edit. Omitting the video on a listing update used to delete the live promo video; it is now kept, and an empty string removes it. MCP servers that were already running need a restart to show the tool.

In the code: play_submit_release in mra/mcp_play_management.py, submit_release in mra/play_management.py, tests/test_play_submit_release.py. A live dry run on WearRelay (21 descriptions plus wear:production 28) validated on 2026-12-27; the commit path is tested only against a fake Play.
