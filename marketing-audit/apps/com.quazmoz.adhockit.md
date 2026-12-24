# Marketing & Growth Audit — AdHocKit (`com.quazmoz.adhockit`)

**Portfolio Role:** #31 Active App & B2B/Event Operations Niche Utility (5 active, **37.5% conv** on tiny 8-visitor funnel)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/AdHocKit`  
**Play Track State:** `production:completed` (`0.3.12`, code `15`) & `internal:completed` (`15`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/adhockit` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`30/30` chars):** `AdHocKit: Event Check-In Tools` — Full 30/30 utilization, clean `[Brand]: [Core Function]`, policy-compliant.
- **Short Description (`78/80` chars):** `Event check-ins, equipment checkout, claims, counters and QR tools in one app.` — Clear, concrete multi-tool summary, policy-safe.
- **Full Description (`3,870/4,000` chars):** Detailed operational sections (`CHECK-IN`, `WHO HAS WHAT`, coat/bag claims, QR/CODE_128, CSV import/export, local-first). **Missing upfront:** Clear disclosure of **optional rewarded ads + one-time Pro (`adhockit_pro`)** (needed because `RewardedProManager.kt` + `AD_ID` gives Play a `"Contains ads"` badge!).
- **Release Notes (`0.3.12`, localized in 9 locales) — FACTUAL DISCREPANCY:** Release notes claim *"Now in ... Simplified Chinese"*, YET Play Store has **NO `zh-CN` listing** (only 9 locales: `de-DE`, `en-US`, `es-419`, `es-ES`, `fr-FR`, `it-IT`, `ja-JP`, `ko-KR`, `pt-BR`)! Also `0.3.12` reads pre-1.0 to event ops buyers.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Business** or **Productivity**; tags: `Event Management`, `Inventory`, `QR Scanner`, `Check-In`.

### 2026 AI Discovery & Parity Gaps
- **Website Parity Errors (`consultant/src/data/publicAppRegistry.ts`):**
  1. `price` says `'Free + one-time Pro'` — **OMITS optional rewarded ads** (`RewardedProManager.kt` + RevenueCat `app21633eed76` + `AD_ID`)!
  2. `videoUrl` is `null` despite Play having Shorts video `https://youtube.com/shorts/ouSjLabCg4w`.
- **Localization Gap:** Code ships **11 locales** including **`values-ar`, `values-hi`, `values-zh-rCN`** — none of those 3 are listed on Play!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars — keep current):** `AdHocKit: Event Check-In Tools`
- **Short Description Variant A (`79/80` chars):** `Offline event check-in, gear checkout, coat claims, QR scanner & CSV. No sub.`
- **Short Description Variant B (`78/80` chars):** `Local-first event ops toolkit: check-in, radio/key checkout, bag claims & CSV.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Run pop-up event check-ins, shared equipment handoffs (radios, keys, badges, tablets), coat/bag claims, and crowd counters on Android—offline, local-first, with zero enterprise setup or subscription.**
  > - **Built for Live Event Crews:** Scan QR & CODE_128 barcodes, track live "Who Has What" custody, import/export CSV rosters, and close out temporary workspaces cleanly.
  > - **Transparent Pricing:** Core local workspace free; unlock expanded Pro workflows via optional rewarded preview or a single one-time Lifetime Pro (`adhockit_pro`)—no banners, no subscriptions.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/ouSjLabCg4w` — PASS).
- **CRITICAL LOCAL ASSET DEFECT:** All **8 local phone screenshots** under `play-store/screenshots/en-US/phone/01-home.png` .. `08-closeout.png` (`1280x2856`) have **`alpha=True` (`alpha_count=8`)**! Flatten alpha to 24-bit RGB PNG before any upload!
- **Good news:** All **3 April 2027 foldable screenshots** (`outer-10x16`, `inner-4x3`, `inner-1x1`) are already captured locally with `alpha=False` (**PASS**).

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero Kotlin files invoke `ReviewManagerFactory`! Prompt gently right after a user closes out their first completed event workspace!
2. **Onboarding & Time-to-Value:** Has `OnboardingViewModel.kt` + 1-activity Compose navigation; requests `CAMERA` only when scanner opens.
3. **Monetization & Store Labels:** Play Billing (`adhockit_pro`) + RevenueCat (`app21633eed76`) + AdMob Rewarded (`RewardedProManager.kt:10-14`; note `mra_profile.admob_app_id` is `null` — reconcile MRA profile with actual AdMob App ID!). Store labels: `"Contains ads"` + `"In-app purchases"`. Restore wired (`MainActivity.kt:142`).
4. **Retention & Re-engagement:** Event apps are episodic — CSV template reuse and closeout summaries (`08-closeout.png`) drive repeat use.
5. **Viral / Cross-Promo Loops:** **Missing** direct `ACTION_SEND` share for closeout CSV reports (verify export path) AND `"More by Quazmoz"` link (`8067447984067693441`) — cross-promote **`HapticStageDirector`** (event stage timer!) and **`SimpleCounter`**!
6. **Instrumentation:** RevenueCat + AdMob SDKs; verify Data Safety (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero crashes/ANRs logged (**clean!**).
- **MASSIVE BINARY BLOAT FLAGGED:** `app/src/main/res/mipmap-nodpi/ic_launcher_artwork.png` is **`1,386.0 KB` (1.39 MB!)** — 100% of drawable bytes are a single huge uncompressed icon PNG! Compress to WebP/vector immediately to shave >1.2 MB off every download!
- **Battery & Wake Lock:** Uses WorkManager `SystemForegroundService`; audit `WhoHasWhatScreen.kt:429` & `RoomOperationsRepository.kt:942` (`while (true)` loops). `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `5` active devices | `1` 30d install (`0` uninstalls) | **37.5% conversion** (`8` visitors -> `3` acq — tiny `N`, strong intent match!) | Rating: `<5`.
- **Store Listing Experiments (1):**
  1. **Short Description test:** Current vs Variant A (`Offline event check-in, gear checkout, coat claims, QR scanner & CSV. No sub.`).
- **Custom Store Listings (2):**
  1. **Equipment / Tool / Radio Checkout Tracker** (`equipment checkout app offline`, `tool custody tracker qr`).
  2. **Volunteer & Church / Club Event Check-In** (`offline event check in app csv`, `coat check app android`) + add `zh-CN`, `ar`, `hi-IN` Play listings!
- **Editorial / Featuring Path:** Ship `1.0.0`, fix the 1.39 MB icon bloat & screenshot alpha, wire `ReviewManager`, and seed into r/eventplanning & volunteer coordinator forums (zero organic Play search volume today!).
