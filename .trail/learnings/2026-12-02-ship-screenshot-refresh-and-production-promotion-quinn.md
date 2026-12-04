---
title: Ship screenshot refresh and production promotion in one Play edit
author: Quinn
date: 2026-12-02
branch: main
cost: { minutes: 16, tokens: 123990 }
id: l-81f53e04
scope: repo
status: active
src: agent
---

## Decided
When a release needs new store screenshots and a production promotion submitted together, stage every locale's image set and the production track release in one edit and commit once with ERROR_IF_IN_REVIEW. BaroGuard 2.4.8 did this for 29 locale carousels and wear:production vc33 in a single commit: dry run validated, commit accepted, read-back matched all hashes, and the release lifecycle reads IN_REVIEW.

## Tried and ruled out
Chaining the MRA tools play_replace_image_set (one commit per locale) and play_promote (its own commit). Each commits with ERROR_IF_IN_REVIEW, so once the first commit sends changes to review, every later commit is refused as changes_in_review. Dropping the guard would cancel and resubmit the review on every commit.

## Watch out
Uploading localized captures before the build that contains those translations is live is safe here only because the release is in the same submission. Read every locale's current set first and refuse drift inside the edit. A locale that has its own screenshot set does not fall back to en-US, so a refresh has to cover every listing locale, not just the translated ones.

In the code: reuse PlayClient.edit(commit, changes_in_review_behavior="ERROR_IF_IN_REVIEW"), play_management.local_screenshot_set and PlayManagementClient._upload, then PlayClient.set_track_release and an explicit :validate before commit. GET applications/{pkg}/tracks/{track}/releases gives releaseLifecycleState.
