---
title: "A portfolio growth scan should read 60 days of Play bulk CSVs, because traffic splits and written reviews are missing for most apps"
author: Quinn
date: 2026-12-15
branch: main
cost: { minutes: 71, tokens: 457317 }
id: l-3ef87693
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play_reporting.py
  - tools/mobile-release-automation/mra/growth_batch.py
---

## Decided
The 2026-12-15 "which apps are struggling" scan read Play bulk-report CSVs straight from the reporting bucket for every profile: store_performance traffic_source (visitors, acquisitions, search term), installs overview (daily user installs/uninstalls, active devices) and ratings overview (cumulative average). It used two 30-day windows ending at the newest report date, which was 2026-12-11 (about 4 days of lag). Apps were sorted into four problems: discovery (too few visitors), listing conversion, retention (uninstalls close to or above installs), and rating.
On 2026-12-16 an owner-approved 39-action growth batch (en-US rewrites, title changes, 14 new locales, 9 locale fixes across 16 apps) ran through `mra --yes play growth-batch-apply`. Every action commits its own Play edit with ERROR_IF_IN_REVIEW. WristCapture's five locales and Morrowstead's en-US update plus new locales committed back to back for the same app, and Play accepted each one. A fresh listing commit did not trip changes_in_review for the next commit on that app within minutes.

When action 28 failed with HTTP 503 "create edit failed", nothing had been committed for it, because the edit was never opened. After a read-only `growth-batch-check` showed 27 already_applied and 12 ready, re-running apply with the same manifest bytes and SHA finished the rest. Already-applied items are no-ops, so this re-run stays inside the original approval; no new manifest was needed.

## Tried and ruled out
Written reviews as the "why": play_list_reviews returned an empty list for SoundLatch, WristPet, IntervalTimer, WristNote and MedTick, because the API only serves recent reviews that have text. The ratings CSV gives a cumulative average with no count, so a 1.0 can be a single rating.
Regrouping locales into one edit per app (the 2026-10-22 adapter idea) before running. The stock batch already sets ERROR_IF_IN_REVIEW, and back-to-back same-app commits were accepted, so the private adapter wasn't needed. Changing the manifest's order would also have changed its SHA and required a new approval.

## Watch out
Play buckets every traffic slice below its privacy threshold into "Other". In this scan only SoundLatch and WristNote had any search or source split, so a search-versus-explore diagnosis isn't possible for the rest. Low-volume apps show conversion swings of 0-40% from a handful of visitors, so judge them by visitor counts, not rates. Release notes and listings are the claim evidence; code on main can be ahead of production.

In the code: tools/mobile-release-automation/mra/play_reporting.py list_objects/_download/decode_report; object names stats/store_performance/store_performance_<pkg>_<yyyymm>_traffic_source.csv, stats/installs/installs_<pkg>_<yyyymm>_overview.csv, stats/ratings/ratings_<pkg>_<yyyymm>_overview.csv. Image counts came from PlayManagementClient(pkg).client.edit(commit=False) GET /listings/en-US/{phoneScreenshots,wearScreenshots,featureGraphic}, one edit per app.
The API showed no review state for listing-only changes. Only release lifecycle states (GET /tracks/{track}/releases, releaseLifecycleState) identified in-review apps: CountCue, RallyCue, WearRelay and WristNote on 2026-12-16. A right-after-503 read-only check can itself die on a dropped connection; wait a couple of minutes before retrying. Image replacement is not part of the batch: play_replace_image_set needs a dry run for the `before` hashes, then a commit with expected_current, which raises MRA's native approval.

In the code: tools/mobile-release-automation/mra/growth_batch.py apply() stops on the first failure and _apply_action() re-inspects each action (already_applied → no-op). Manifests and the REVIEW.md diff were kept in the session scratchpad, not the repo.
