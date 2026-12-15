---
title: "Play title migrations need the operator's Publishing overview read per app, and a release-lifecycle quota hit is not a blocker"
author: Quinn
date: 2026-12-13
branch: main
cost: { minutes: 23, tokens: 235796 }
id: l-88967257
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
---

## Decided
For the 2026-12-13 portfolio title migration, Publishing overview evidence came from the operator, per app, through one multi-select question listing the candidate apps. Unchecked apps were skipped. MRA's skill forbids scripting the Console, and the API cannot see listing-only, policy or experiment changes. Releases that the API itself showed IN_REVIEW or DRAFT (CountCue, WearRelay, WristSense, TrafficDeck, plus several stale production drafts) were skipped before asking.

Each app got one edit with every changed locale. A scratch adapter verified the manifest SHA-256, raised MRA's native approval dialog (human_approval.request) before committing, compared every live listing field and track to the manifest snapshot inside the edit, PUT only the changed titles with all other fields preserved, and committed with ERROR_IF_IN_REVIEW. A separate read-only process then compared every locale. 29 titles across 6 apps were committed this way, all matching on read-back.
On 2026-12-13, six apps had title-only listing edits committed with ERROR_IF_IN_REVIEW. About 40 minutes later, internal-track publish-set commits for the same six apps, also using ERROR_IF_IN_REVIEW, were accepted. Read-back showed the new internal versions, production unchanged and the new titles intact. So a fresh listing submission did not block a later internal upload here, and no review had to be cancelled.

## Tried and ruled out
Taking a repo's proposed short description as-is: BaroGuard's proposal was drafted against older copy and would have dropped "vertical speed" from the live 12-02 description. Read the live field before treating repo copy as an improvement.

## Watch out
After about 40 apps' lifecycle reads, GET /tracks/{track}/releases returns 403 "Listing releases quota exceeded" for most packages for at least 15 minutes. That is a rate limit. Listings and tracks still read through edits, and ERROR_IF_IN_REVIEW still guards the commit. JetLag's android-ci.yml runs on every push to main, so a docs commit there needs [skip ci]. WristNote's search conversion doubled after the 11-28 title rewrite; the operator still chose to retitle it on 12-13, so compare against both baselines.

In the code: tools/mobile-release-automation/mra/play.py PlayClient.edit(commit, changes_in_review_behavior="ERROR_IF_IN_REVIEW"); mra/human_approval.py request(title, detail); store_performance_<pkg>_<yyyymm>_traffic_source.csv in the reporting bucket has a Search term column.
Shells started by agents on this Mac have no Java. Export JAVA_HOME to Android Studio's JBR (/Applications/Android Studio.app/Contents/jbr/Contents/Home) before Gradle or `mra-agent signing build`, or every gate fails with "Unable to locate a Java Runtime". WatchCheck's verifyReleaseSigning used to reject the MRA signing broker; since bad8470 it also accepts android.injected.signing.store.file. Before reporting a checkout as synced, re-check that no other session is editing it: WristNote and DriftCue were edited mid-run.

In the code: tools/mobile-release-automation/mra/play.py publish_track_bundles commits with ERROR_IF_IN_REVIEW; mra/android_signing.py build_signed_bundles reads JAVA_HOME.
