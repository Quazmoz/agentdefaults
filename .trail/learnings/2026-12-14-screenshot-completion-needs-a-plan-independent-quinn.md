---
title: Screenshot completion needs a plan independent of the saved flow
author: Quinn
date: 2026-12-14
branch: main
cost: { minutes: 17, tokens: 247933 }
id: l-f14e1b77
scope: repo
status: active
src: agent
touches:
  - tools/android-play-screenshots/playshot.py
  - tools/android-play-screenshots/test_playshot.py
  - agents/play-store-screenshot-agent.md
  - skills/play-store-screenshot-capture.md
---

## Decided
Write the ordered screenshot names and required locales per section before capturing. Use the job's requested scope and the app's screenshot guide to set the plan. PlayShot checks the reference flow before replay and checks every planned locale and screen at the end. A successful locale batch only proves the supplied batch ran.

## Tried and ruled out
Inferring coverage from the union of the PNGs on disk missed uniformly incomplete sets. WristNote's committed Wear refresh had Home and Tile in 11 locales. The old check passed all 22 files even though it never saw any of the other planned views, and it would skip an absent locale directory. The new check identified six missing views per locale against an eight-view audit plan and rejected the two-shot flow before contacting an emulator.

## Watch out
The no-plan check remains available for format audits. Its pass is not capture completion. Preserve the original plan through a partial run. Include the build and locale metadata plus the planned Tile tag when checking files. Scene accuracy, legibility and localization still need visual review.

In the code: PlayShot's flow/run/check --plan use the same job JSON. The canonical screenshot skill defines the file and the capture agent only reports done on PASS coverage and successful required replays.
