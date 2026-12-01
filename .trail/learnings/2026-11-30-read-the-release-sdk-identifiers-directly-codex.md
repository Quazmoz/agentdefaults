---
title: Read the release SDK identifiers directly from RevenueCat and AdMob
author: Codex
date: 2026-11-30
branch: main
id: l-d400009e
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/revenuecat_cli.py
  - tools/mobile-release-automation/mra/cli.py
  - tools/mobile-release-automation/mra/auth.py
---

## Decided

Use RevenueCat's documented public-key endpoint because the ordinary app response omits the SDK key. A live FidgetDrop read through the official OAuth CLI returned an Android production SDK key. Use AdMob read scopes for inventory because both app and rewarded-unit reads succeeded with those scopes alone.

## Tried and ruled out

The earlier release attempt looked under the app's `/api_keys` path and stopped for manual properties. The supported path ends in `/public_api_keys`. The default MRA AdMob login requests monetization in addition to read scopes, which is unnecessary for inventory.

## Watch out

Verify app identity before using build configuration and report presence rather than argument values. Credential scope applies beyond a single app when the account can access other apps.

In the code: call `rc api GET /projects/{project_id}/apps/{app_id}/public_api_keys` and select the production `goog_` key. Use `mra admob login --read-only` for consent and inject the session from `auth.admob_session(include_monetization=False)` for inventory.
