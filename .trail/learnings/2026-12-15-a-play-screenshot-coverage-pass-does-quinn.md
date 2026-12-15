---
title: A Play screenshot coverage pass does not mean the set is usable; look at every locale before upload
author: Quinn
date: 2026-12-15
branch: main
cost: { minutes: 27, tokens: 286964 }
id: l-e7fd6d8f
scope: repo
status: active
src: agent
touches:
  - tools/android-play-screenshots/playshot.py
---

## Decided
Before uploading a replayed Wear screenshot set, view every locale's images (a contact sheet per 3-4 locales is enough). RallyCue's 44-image set (11 locales x 4) passed `check --plan` coverage, but visual review found ko-KR's four shots all showing the onboarding practice screen, so its replay never left the guide. Two planned screens ("03-touch-and-undo", "04-match-complete") were also the same voice card at different scores, and 04 did not show a completed match.
After a `tap LABEL` that had to scroll to find its target, confirm the screen actually changed (score, next screen) before shooting. On RallyCue ko-KR, "I serve first" sat at y=447 on the 454 px round screen. The replayed tap did nothing, so the run ended on the wrong screen. A `swipe up 0.3` first, then the tap, worked. Three fallback "I won this point" taps found by scroll search all reported PASS and left the score unchanged; `tapxy` on the scoreboard column (read from `ui`) worked.

## Tried and ruled out
Trusting PASS coverage plus the per-image `visual_review: pending` field as upload readiness. Coverage checks filenames, size and versionCode, not which screen was captured.
Trusting PASS from `do tap` as proof the action happened, and taking two plain `swipe down` to return to the top of a Wear list: the list had not settled, and 02 captured the middle of the list.

## Watch out
A replay that misses one setup tap can still produce a full, correctly named set of the wrong screen. Scrolled shots on a round watch also clip button text in longer languages (de, ja, nl, pl here) and push the big score under the system clock. Scripting `do tap` in a shell loop to play many tennis points trips the 15-commands-without-a-shot guard and leaves STOPs on that emulator. Record long point sequences with a shot inside every 14 commands, or on a fresh emulator.

In the code: tools/android-play-screenshots/playshot.py `check --plan`, BUDGET = {"steps": 15, "fails": 4, "stops": 3}; contact sheet: `magick montage <pngs> -tile 4x -geometry 300x300+4+4`.
Longer translations push buttons onto the bezel, so a flow recorded in en-US can fail only in some locales. Check each locale's images, not just `check --plan` coverage.

In the code: tools/android-play-screenshots/playshot.py tap / tapxy / swipe; RallyCue start screen button `start_i_serve`.
