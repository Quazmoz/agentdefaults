---
title: "In Wear screenshot flows, tap a button's subtitle rather than its title when the title repeats a screen heading"
author: Quinn
date: 2026-12-17
branch: main
cost: { minutes: 36, tokens: 514788 }
id: l-4ca107e1
scope: repo
status: active
src: agent
touches:
  - agents/play-store-screenshot-agent.md
  - skills/play-store-screenshot-capture.md
  - tools/android-play-screenshots/playshot.py
  - tools/android-play-screenshots/test_playshot.py
---

## Decided
When a recorded playshot flow taps a Wear chip by its title, and the same words also appear as a screen title or list header (SquadTap's "Make teams"), the tap can land on the header text and nothing happens. Tap the chip's secondary label instead. It is unique on screen and still gets translated for each locale on replay.
A label like "Increase People" comes from a format string ("Increase %1$s"). The replay translates a label only when it exactly matches a whole string, so this one stayed English and all 12 locales failed at the same step. Tapping the literal "+" works. An exact match takes the topmost "+", which was the People stepper on every setup screen.
On round Wear screens, a small `swipe up 0.15`–`0.25` before a result or list shot keeps cards off the bottom edge. Check two-line titles per locale, because they can then hit the clock: German needed 0.1.

## Tried and ruled out
Tapping by title and adding scrolls or waits. The label match still picked the header.
Recording by the stepper's content description. It works in the recorded locale and nowhere else.

## Watch out
A signed MRA release build refuses to run while the app repo has untracked files, even ones another agent left behind. Build from a clean `git worktree` at the release commit instead of deleting someone else's files.

In the code: tools/android-play-screenshots/playshot.py (`tap <label>` matches the default-language text); MRA android_build_signed_bundles has a dirty-worktree guard.
`playshot check` passing is not visual approval. Look at every locale's contact sheet: the edge clipping and the clock collision only showed up there.

In the code: tools/android-play-screenshots/playshot.py `translations()` (exact whole-string match) and `choose()` (exact match picks the first hit).
