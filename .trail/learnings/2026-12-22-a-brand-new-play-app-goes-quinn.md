---
title: "A brand-new Play app goes to internal testing as an API draft, then the Console preview shows blockers the API does not"
author: Quinn
date: 2026-12-22
branch: main
cost: { minutes: 1, tokens: 4321 }
id: l-3f40d569
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/mcp_play_mutations.py
  - skills/mra-mcp-tool-usage.md
---

## Decided
For an app that does not exist in Play yet: create it in the Console through a dedicated Vivaldi window, create the MRA profile, upload the signed bundle to internal as a draft, pick the tester lists, then publish from the Console release preview. The two create-app declarations (Developer Program Policies and US export laws) are certifications by the operator, so get an explicit yes first.
Tester lists: the reference app (WalkReset) uses both "Default" and "License testers (auto-generated)", so the new app got the same two.

## Tried and ruled out
Trusting the API dry run and commit as proof the release can roll out. Both passed for a bundle with Play Billing Library 7.1.1, and only the Console preview reported the error (8.0.0 or later required). Moving to 9.1.0, the version most portfolio apps use, compiled with no code changes.
Working in a tab inside the operator's own Vivaldi window: the tab goes to the background and tester lists and dialogs stop loading. A separate window fixed it.

## Watch out
A bundle that was committed as a draft still uses up its version code, so the fix needs the next one.
When other sessions edit the same app checkout, build from a separate git worktree at the tested commit.

In the code: `play_publish_bundles` in `tools/mobile-release-automation/mra/mcp_play_mutations.py` with status="draft"; recipe in `skills/mra-mcp-tool-usage.md`. Console paths create-new-app and tracks/internal-testing?tab=testers. The app's billing version is playBilling in its gradle/libs.versions.toml. Seen on Trailvex (com.trailvex.app, MRA profile trailvex) on 2026-12-22.
