---
title: The public Play API cannot access the dedicated Foldable Screenshots section
author: Quinn
date: 2026-12-03
branch: foldable-api-observation
id: l-25d37bb8
scope: repo
status: active
src: agent
---

## Decided
Google Play Console offers a dedicated Foldable Screenshots section. As of 2026-12-03, Android Publisher v3 discovery (revision 20261203) does not expose that image type for list, upload, or delete. Treat a requested MRA upload to that section as a platform constraint until the official API changes.

## Tried and ruled out
Used MRA for a read-only listing image probe against com.quazmoz.fidgetdrop. The published phoneScreenshots category returned eight images in the same edit, while foldableScreenshots failed HTTP 400 INVALID_ARGUMENT on the AppImageType enum. The edit was discarded. The official API documentation and live discovery enum agree.

## Watch out
Phone or tablet categories do not populate the dedicated Foldable Screenshots section. The release lifecycle endpoint also does not reveal listing-only pending changes. Before any manual work, recheck the app's Publishing overview and foldable section. Current references are the official AppImageType enum and Google Play Console Help article 9866151.

In the code: tools/mobile-release-automation/mra/play_management.py delegates image listings and uploads to the Android Publisher v3 image resource.
