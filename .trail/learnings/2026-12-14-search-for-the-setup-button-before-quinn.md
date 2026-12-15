---
title: Search for the setup button before scrolling a Wear guide by hand
author: Quinn
date: 2026-12-14
branch: main
id: l-5dd49d95
scope: repo
status: active
src: agent
touches:
  - skills/play-store-screenshot-capture.md
  - agents/play-store-screenshot-agent.md
  - tools/android-play-screenshots/playshot.py
  - tools/android-play-screenshots/test_playshot.py
---

## Decided
Use a label search for a known setup action below the visible watch list. It spends one navigation call and records the default-language label, letting a fresh locale replay search for its translation even if the text changes the list height. On WristNote Wear build 322, Start, Got it, then Continue reached Home on the large round emulator. The flow reached the same screen after a fresh French start, and both test captures passed the format and provenance checks.

## Tried and ruled out
Alternating a manual swipe and a screen inspection while looking for the end of the guide exhausted the command budget. Reopening at that point returned to the same unfinished guide. The app already has a reachable Continue edge button, so this path needs no new skip action or deep link.

## Watch out
The 15-call, four-failure, and three-abandon limits still apply. Repeating the exact refused command returns the same refusal without consuming a second screen allowance. A screenshot clears that refused command. The December 13 CountCue learning describes the older behavior where a repeated refusal spent another allowance.

In the code: the capture skill gives the WristNote labels, playshot.py sends STOP and FAIL diagnostics to stdout and keeps the refused command in its per-emulator budget, and test_playshot.py covers the status codes and repeat handling.
