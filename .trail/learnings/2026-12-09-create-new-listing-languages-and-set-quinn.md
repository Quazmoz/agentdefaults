---
title: "Create new listing languages and set the production release in the same Play edit, and check the live listing before applying the repo copy"
author: Quinn
date: 2026-12-09
branch: main
cost: { minutes: 18, tokens: 466263 }
id: l-73308ef4
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
---

## Decided
When a production promotion also adds listing languages for the first time, put everything in one Play edit in this order: write every listing (existing and new), replace the screenshot sets, then set the production track with release notes in every language. Play accepted release notes in the 20 languages that the same edit had just created. WearRelay 1.1.0 shipped this way on 2026-12-09: 21 listings, 63 Wear screenshots, and vc26 on wear:production with notes in 21 languages, all in one commit. Read-back matched, and the release lifecycle showed IN_REVIEW.

Save a snapshot of the live state during the dry run, and have the commit run refuse if that state changed. Then a declined or timed-out approval dialog can be retried with no second dry run.

## Tried and ruled out
Applying the repo's en-US listing JSON as-is. The live title had been changed in Play Console and was not in the repo, so applying the JSON would have overwritten it. Read the live listing first, keep fields set in the Console unless the operator says otherwise, and sync the JSON afterward.

## Watch out
The MRA approval dialog closes after about 2 minutes. A timeout returns human_approval_required and commits nothing. Tell the operator before you re-run, and don't retry in a loop. Play release notes are limited to 500 characters per language. Translations into Latin and Cyrillic scripts ran 10 to 30% longer than English and had to be cut, so count every language before the dry run. The dry run of the full edit (about 150 requests) took about 3 minutes and hit no 503 errors.

In the code: PlayClient.edit(commit, changes_in_review_behavior="ERROR_IF_IN_REVIEW") from tools/mobile-release-automation/mra/play.py. Order inside the edit: PUT /edits/{e}/listings/{lang}, then DELETE + PlayManagementClient._upload per locale, then PlayClient.set_track_release(e, "wear:production", [vc], release_notes=..., release_name=...), then in-edit read-back, then POST :validate. Lifecycle check: GET /tracks/{track}/releases.
