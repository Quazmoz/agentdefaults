---
title: "Play screenshots: launch apps with the launcher intent, nudge round lists with short swipes, and keep scrolled screens out of multi-language sets"
author: Quinn
date: 2026-12-13
branch: main
cost: { minutes: 28, tokens: 383085 }
id: l-9658beda
scope: repo
status: active
src: agent
touches:
  - tools/android-play-screenshots/playshot.py
  - tools/android-play-screenshots/test_playshot.py
  - skills/play-store-screenshot-capture.md
---

## Decided
playshot now starts the app with the MAIN action and LAUNCHER category. CountCue sets android:intentMatchingFlags="enforceIntentFilter" on MainActivity, and on API 36 a bare `am start -n` is then refused as "Activity class ... does not exist" even though the app is installed.
`swipe up 0.1` / `swipe down 0.1` (0.1 to 0.7 of the screen) nudges a round-screen list so no line touches the edge. The default 60% swipe left half-visible labels at the top or bottom of most Wear scroll positions.
For a set replayed in several languages, prefer screens anchored at the top (deep links, first screen of a list). A shot deep inside a scrolled list only frames cleanly in a window of about 20 px, and translated labels that wrap move every row, so the same steps cut text in de/es/fr/it even when en-US was clean.

## Tried and ruled out
Tuning one scroll offset for CountCue's timer-editor Behavior section (Repeat, Haptic, Preview) to work in every language: each 0.1 swipe moves about 65 px, more than the clean window. The shot was replaced by the Sequences screen via countcue://sequences.
Tapping localized format-string labels in a replayed flow (CountCue quick-start chips "1m" come from "%1$dm", shown as "1分", "1분", "1Min"): the string-table translation cannot match them. Use tapxy for those, recorded on the first language.

## Watch out
The loop guard (15 commands without a screenshot, 3 STOPs locks the emulator) resets only when the emulator boots fresh. Explore an unfamiliar app with raw adb or deep links on a spare emulator first, then record the flow on a fresh target. Never loop the same playshot command in a shell for-loop: the repeat of a stopped command counts as another STOP.
When a timer app's flow needs a completed history entry, start a short timer early and add `wait 30` steps before the history screen: replays run much faster than the hand recording.

In the code: tools/android-play-screenshots/playshot.py launch() and swipe(); test_playshot.py test_launch_sends_launcher_action_and_category and test_swipe_distance; skills/play-store-screenshot-capture.md step table.
