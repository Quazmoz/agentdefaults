---
title: "On a first production launch the agent does the Play Console steps itself, and checks Google sign-in before submitting"
author: Quinn
date: 2026-12-26
branch: main
cost: { minutes: 18, tokens: 142126 }
id: l-e5f25519
scope: repo
status: active
replaces: l-36ad8a95
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
---

## Decided
Quinn corrected a handoff: when asked to submit an app for production, the agent finishes the Play Console steps in Vivaldi instead of listing them for the operator. The operator's only step is the MRA approval dialog, which closes after 2 minutes, so confirm they are at the Mac first.

Order that worked: one Play edit with listing, pictures and both drafts; choose countries on the production track (the watch track follows it); open each draft, Next, Save; check Google sign-in; then submit from Publishing overview.

Check Google sign-in before submitting. With managed publishing off the app goes live on approval, and here sign-in would have failed for everyone: no Android client for Play's signing certificate, and the consent screen was still in Testing.

## Tried and ruled out
- Setting countries through the API. Completed releases fail with "Release in track targeting no countries", and country targeting is refused with "only supported for staged releases."
- Reading the SHA-1 from the Console app signing page: the value is not in the page text. Reading it from Play's generated APK with apksigner worked.
- Saving Supabase's Google client IDs as shown. The box shows them on separate lines but only saves a comma-separated list, and reports "should not contain spaces" otherwise. Reload to confirm the save.

## Watch out
- A dry run with draft status passes with no countries set.
- Picture changes committed through the API go to review on their own, so submitting the releases asks to restart that review. That is expected.
- The Supabase project is shared by other apps: append the client ID, keep the Web client first.
- Compare numbers visible in store pictures with the listing text.

In the code: play_country_availability, PlayClient.edit and set_track_release in tools/mobile-release-automation/mra/play.py; dialog timeout in human_approval.py; Console page tracks/production?tab=countryAvailability. Seen on com.trailvex.app on 2026-12-26.
