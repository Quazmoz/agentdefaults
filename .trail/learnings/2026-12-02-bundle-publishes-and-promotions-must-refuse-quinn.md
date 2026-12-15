---
title: Bundle publishes and promotions must refuse to cancel a Play review in progress
author: Quinn
date: 2026-12-02
branch: main
cost: { minutes: 1, tokens: 1239 }
id: l-d04d1728
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
---

## Decided
Commit every bundle publish and track promotion with changesInReviewBehavior=ERROR_IF_IN_REVIEW, the same rule listing writes follow. Play's default commit behavior cancels any submission already in review and resubmits every pending change, so an "internal only" upload could silently restart a production review.

## Tried and ruled out
Relying on the operator to remember which app is in review: one app's repo carried a manual hold note for exactly this reason, but the CLI gave no protection to the other apps in the same batch.

## Watch out
With the guard, a commit during an active review fails as changes_in_review and nothing is committed; wait for the review or resolve it in Publishing overview, then re-read tracks and retry. The guard is skipped when --changes-not-sent-for-review is passed, since that commit does not send for review.

In the code: tools/mobile-release-automation/mra/play.py publish_bundles, publish_track_bundles and promote pass changes_in_review_behavior to PlayClient.edit; tests/test_play.py asserts the commit params.
