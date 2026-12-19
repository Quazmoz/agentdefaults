---
title: "Wear listing rewrites must name the complication in every locale, and post-rejection edits must be committed unsent"
author: Quinn
date: 2026-12-19
branch: main
cost: { minutes: 8, tokens: 128724 }
id: l-5ce7fa0e
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
---

## Decided
Compound Tally was rejected on 2026-12-19 under the Wear App Quality Guidelines because its listing never mentioned the complication. The 12-16 ASO rewrite had covered the Tile but not the complication. The fix added one localized Tile + complication bullet to all 29 locales in a single edit, with a drift check against the live text inside the edit and read-back afterwards.

## Tried and ruled out
Committing with ERROR_IF_IN_REVIEW after a rejection fails with "Changes cannot be sent for review automatically". The edits:validate endpoint also rejects a changesNotSentForReview query parameter. What worked was staging the PUTs in a dry run (commit=False), then committing with changes_not_sent_for_review=True. The operator then sends it for review in the Console.

## Watch out
Before rewriting a Wear listing, grep the manifest for BIND_COMPLICATION_PROVIDER and BIND_TILE_PROVIDER and keep both surfaces named in every locale. Many older translations sit near 4000 characters, so adding a line may mean replacing a redundant bullet. Count UTF-16 units. Fixing a listing-only rejection does not need a new AAB.

In the code: tools/mobile-release-automation/mra/play.py PlayClient.edit(commit, changes_not_sent_for_review=True); mra/growth_batch.py commits one edit per locale with ERROR_IF_IN_REVIEW, so it cannot do this multi-locale post-rejection fix.
