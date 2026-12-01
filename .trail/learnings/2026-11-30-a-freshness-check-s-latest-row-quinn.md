---
title: "A freshness check's latest row is missing when the newest day has several breakdown rows, so rankings built from it drop apps"
author: Quinn
date: 2026-11-30
branch: main
cost: { minutes: 11, tokens: 154913 }
id: l-32b7ba26
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play_reporting.py
  - tools/mobile-release-automation/mra/play.py
---

## Watch out
`mra play freshness` reports `store_performance.latest_row` only when the newest date in the chosen breakdown file has exactly one row. With several rows (SoundLatch on 2026-11-24 had 5 traffic-source rows) the key is absent; only `latest_rows_count` and the aggregated `store_listing_conversion` rate remain. A portfolio ranking built from `latest_row` silently drops those apps: the 2026-11-30 portfolio audit dropped SoundLatch, the highest-traffic app in the 30-day data, this way.

A single latest row is also one day of one breakdown file (country or traffic_source, picked per app), so it is not a traffic figure to rank apps or plan listing tests on. Rank from the 30-day store_performance CSVs instead.
Until promote() takes several track pairs and sets ERROR_IF_IN_REVIEW, a multi-form-factor promotion needs PlayClient.edit + set_track_release directly. A committed `completed` track still waits on Play review, and on a Console Publish click if managed publishing is on; the API shows neither.

## In the code
tools/mobile-release-automation/mra/play_reporting.py `_compact` (L727-735) sets `latest_row` only for a single row.
tools/mobile-release-automation/mra/play.py `promote` (L720-764) opens `play.edit(commit=not dry_run)` without changes_in_review_behavior; listing writes in mra/play_management.py pass LISTING_REVIEW_BEHAVIOR="ERROR_IF_IN_REVIEW".

## Decided
2026-11-30 production promotion of JetLag, PressDeck and MotionGuard used one Play edit per app holding both `production` and `wear:production`, committed with changesInReviewBehavior=ERROR_IF_IN_REVIEW, after a validate-only pass of the same edit. Each release copied the internal release's notes and was named "<versionCode> (<versionName>)" to match existing production names.

## Tried and ruled out
`mra play promote` (and both MCP play_promote tools) moves one track per commit and commits with no changesInReviewBehavior, so Play's default CANCEL_IN_REVIEW_AND_SUBMIT applies. Promoting phone then Wear that way would cancel the first release's fresh review and resubmit. With ERROR_IF_IN_REVIEW instead, the second commit would be refused. Promote also drops release notes unless --notes is passed and sets no release name.
