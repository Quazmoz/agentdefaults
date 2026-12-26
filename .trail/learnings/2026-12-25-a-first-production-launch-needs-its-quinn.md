---
title: "A first production launch needs its countries chosen in Play Console, because the API cannot set them for a full release"
author: Quinn
date: 2026-12-25
branch: main
cost: { minutes: 29, tokens: 229478 }
id: l-36ad8a95
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
---

## Decided
Before a first production launch, read the production track's country availability. If it is empty, save the releases as drafts through the API, then have the operator choose countries and submit in Play Console.

Put the listing, pictures and the phone and watch drafts in one Play edit, so the operator approves once. Tell the operator to be at the Mac before opening the approval dialog: it closes by itself after 2 minutes.

## Tried and ruled out
- Validating the releases as completed with no countries set: Play refuses with "Release in track targeting no countries".
- Sending country targeting with a completed or draft release: Play refuses with "Country targeting is only supported for staged releases." A staged first release was not tried.

## Watch out
- A dry run with draft status passes even when no countries are set, so it does not prove the app can be submitted.
- Compare numbers visible in store screenshots with the listing text. Trailvex's pictures showed 239 field notes while the listing said 389.

In the code: play_country_availability returned {} for the production track; PlayClient.edit and set_track_release in tools/mobile-release-automation/mra/play.py; the dialog timeout is in human_approval.py. Seen on com.trailvex.app on 2026-12-25.
