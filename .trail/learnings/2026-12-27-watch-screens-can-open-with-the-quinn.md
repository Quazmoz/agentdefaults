---
title: Watch screens can open with the heading cut off at large fonts because the list centers its second item
author: Quinn
date: 2026-12-27
branch: main
cost: { minutes: 1, tokens: 1949 }
id: l-9ac95cc1
scope: repo
status: active
src: agent
touches:
  - agents/android-wearos-release-engineer.md
---

## Decided
- Google rejects Wear apps when a heading meets the round edge at the largest system font (seen on WearRelay and WalkReset). Judge three positions: the view as the screen first opens, the true top after scrolling back, and the end. The opening view can be cut even when the true top is clean.
- Anchor scaling lists to their first item. In normal layouts the resting position should stay the same; it differs when a large font makes the second item tall enough to push the heading into the edge. Applied on 2026-12-27 to 16 apps in local working copies; the re-crawl confirming the fix had not finished when this was written.
- Check layouts by character position read from the accessibility tree, at 192dp and 227dp with font scale 1.3.

In the code: applies to work done under `agents/android-wearos-release-engineer.md`; the app code is in the separate app repos. `rememberScalingLazyListState()` defaults to `initialCenterItemIndex = 1`; use `rememberScalingLazyListState(initialCenterItemIndex = 0)`. First seen on WristNote's QuickAccessSetupScreen.

## Tried and ruled out
- `uiautomator dump` for a crawl: it waits for the screen to go idle, so apps with live readings made it take many seconds per screen. A small instrumentation service reading the accessibility tree took about 25 ms.
- Looking for text pixels outside the circle in emulator screenshots: the capture is masked to the circle, so nothing shows there.

## Watch out
- Some lists report that they can scroll back even at their natural top. Scroll back until nothing moves before calling a position the top.
- After a tap that only changes the current screen, the list keeps its scroll position, so rows cut at the edge there are not defects.
- The portfolio audit returned older track versions than a direct track read. Read tracks directly before choosing version codes.
