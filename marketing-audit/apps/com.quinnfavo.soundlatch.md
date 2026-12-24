# Marketing & Growth Audit — SoundLatch (`com.quinnfavo.soundlatch`)

**Portfolio Role:** Flagship Breakout (6,298 active devices = ~68% of entire Quazmoz portfolio)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/SoundLatch`  
**Play Track State:** `production:completed` (`v1.0.6`, code `19`), `internal:completed` (`19`), 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP` (*Play Console > Publishing overview*).  
**Website:** `https://consultant.quinnfavo.com/apps/soundlatch` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`30/30` chars):** `SoundLatch: Keep Speaker Awake` — Full 30-char utilization, clean `[Brand]: [Core Function]` structure, zero banned policy tokens.
- **Short Description (`74/80` chars):** `Keep compatible speakers awake during silence with guided device profiles.` — Policy-clean, value-prop first, room for 6 more chars to name Bluetooth/soundbar intent directly.
- **Full Description (`3,252/4,000` chars):** Strong structured headings (`FREE AND PRO`, `FIND A MODE THAT FITS YOUR DEVICE`), honest capability framing, zero tag-stuffing or competitor names.
- **Release Notes (`1.0.6`, localized in 14 locales):** User-facing, specific, high quality (covers new languages, clearer Pro paywall, Android TV dashboard, output confirmation fixes).
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Grow users > Store presence > Store settings*). Recommended primary category: **Music & Audio** (or **Tools**); tags: `Audio`, `Bluetooth`, `Utilities`, `Speakers`.

### 2026 AI Discovery (Ask Play & Guided Search) & Website Parity
- **Critical Search-Intent Mismatch Discovered (`stats/store_performance/*_traffic_source.csv`):**
  - SoundLatch received **19,210 visitors** and **8,945 acquisitions** in the last 30 days (**46.56% conversion**).
  - Top explicit search terms: `"bluetooth"` (`3,162` visitors, **73.8% conv**) and `"Bluetooth"` (`611` visitors, **63.5% conv**).
  - **Brutal Diagnosis:** Thousands of generic `"bluetooth"` searchers install SoundLatch (12,131 daily device installs / 13,011 install events in 30 days), then **8,337 uninstall events** occur in 30 days alongside a **3.31★** total average rating (`ratings_*_overview.csv`, `2026-12-21`). Users expecting a general Bluetooth pairing/volume tool—or expecting non-Digital-Silence keep-awake modes for free—uninstall and rate poorly.
- **Ask Play / Semantic Gaps:** Full description clearly explains Free vs Pro and no-subscription model, but does **not** explicitly state *"Not a Bluetooth pairing or volume booster app"* upfront to pre-qualify generic `"bluetooth"` traffic and protect star rating.
- **Website Parity Errors (`consultant/src/data/publicAppRegistry.ts`):**
  1. `platformCategory` is **blank (`null`)** on the website despite live Android Phone + Tablet + Android TV support.
  2. `videoUrl` is **blank (`null`)** on the website even though YouTube demo `https://youtu.be/u0DiutS2kNE` is attached on Play.
- **Localization Gap:** Code ships **18** `res/values-*` locales (`values-b+zh+Hant`, `values-th`, `values-tr`, `values-vi` are in code), while Play has only **14** localized listings. Missing Play metadata for **4 shipped languages**: `zh-TW`, `th`, `tr-TR`, `vi`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `SoundLatch: Keep Audio Awake` *(Alternative keeping exact speaker hook, `30/30` chars: `SoundLatch: Keep Speaker Awake` — keep current title unless testing broader soundbar/headphone intent.)*
- **Short Description Variant A (`79/80` chars):** `Stop Bluetooth speakers & soundbars from sleeping during quiet audio. No sub.`
- **Short Description Variant B (`78/80` chars):** `Prevent Bluetooth speaker & soundbar auto-off in silence. Free test, 1x Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Stop Bluetooth speakers, soundbars, headphones, USB DACs, and Android TV outputs from auto-shutting off during quiet moments.** SoundLatch plays a controlled keep-awake audio stream so notifications, podcasts, and screen readers never clip the first second of audio. *(Note: SoundLatch keeps already-connected audio outputs awake; it is not a Bluetooth pairing manager or volume booster.)*
  > - **Device-Specific Modes:** Start free with Digital Silence, or test Near-Silent Signal, Periodic Pulse, and Compatibility Mode via the built-in Compatibility Wizard before unlocking one-time Pro.
  > - **Phone, Tablet & Android TV:** Includes Home Screen Widget, Quick Settings Tile, persistent notification controls, and Android TV remote dashboard.
  > - **Local-First & No Account:** Zero subscriptions, zero cloud accounts, offline operation.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US` via `edits.listings.images`):**
  - App Icon: `1` uploaded (`512x512` compliance: verify no baked corners/badges in Console).
  - Feature Graphic: `1` uploaded (`store-assets/feature-graphic-1024x500.png`: verified `1024x500`, 24-bit RGB PNG, `alpha=False`, `502.1 KB` — **PASS**).
  - Phone Screenshots: `8/8` (**PASS** for 4+ featuring eligibility).
  - 10-inch Tablet Screenshots: `4` (**PASS**); 7-inch Tablet: `0`; Android TV Screenshots: `2`.
  - Demo Video: `https://youtu.be/u0DiutS2kNE` attached (**PASS** — confirm public/unlisted & non-monetized).
- **Local Asset Defect Flagged:**
  - `play-store/tv-banner/SoundLatch Bluetooth TV banner 720.png` has an **alpha channel (`alpha_count=1`)**. Play Store TV banners (`1280x720`) require 24-bit PNG/JPEG without alpha.
- **Creative Conversion Fix:** Screenshot 1 must visually disqualify generic `"bluetooth"` searchers in <2 seconds with a bold headline like *"Stop Speaker Auto-Off"* showing a Bluetooth speaker + soundbar wave rather than generic Bluetooth icon imagery.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app/src/main/kotlin/com/quinnfavo/soundlatch/review/PlayReviewClient.kt:26` (`ReviewManagerFactory.create(context)`). **Audit Action:** Review trigger conditions immediately—with **3.31★** rating, ensure the review prompt fires **ONLY** after a verified successful keep-awake session (e.g., ≥15 min uninterrupted session or confirmed Compatibility Wizard pass), never after a failed test or paywall dismissal!
2. **Onboarding & Time-to-Value:** Multi-module Clean Architecture (`:feature:control`, `:feature:compatibility`, `:feature:profiles`, `:feature:paywall`). Good `"Test my speaker"` visibility improved in `1.0.6`. Watch out for first-run friction when Digital Silence fails on strict Bluetooth speakers and users immediately hit a Pro paywall before understanding the free Compatibility Wizard trial.
3. **Platform Surfaces:** Implements Quick Settings Tile (`app/src/main/kotlin/com/quinnfavo/soundlatch/quicksettings/SoundLatchTileService.kt:34`), Home Widget (`SessionWidget.kt:17`), and Android TV (`TvPaywallOverlay.kt`, `TvTestedDevicesScreen.kt`). No Wear OS module.
4. **Monetization & Store Labels:** Play Billing (`soundlatch_pro_lifetime` one-time product; `billing/src/main/kotlin/com/quinnfavo/soundlatch/billing/PlayBillingClient.kt:6`), no AdMob (`AD_ID` absent -> clean `"In-app purchases"` label, no `"Contains ads"`). Restore purchase wired in both `SettingsViewModel.kt:118` and `PaywallViewModel.kt:135`.
5. **Retention & Re-engagement:** `ScheduleReminderReceiver.kt` + `AlarmManager` scheduling + `RECEIVE_BOOT_COMPLETED` + Home Widget + Quick Settings Tile. Strong retention primitives; high 30d uninstall ratio (`8,337 / 13,011 = 64%`) signals expectation mismatch rather than missing utility features.
6. **Viral / Cross-Promo Loops:** Has ShareSheet for compatibility results (`feature/compatibility/src/main/kotlin/com/quinnfavo/soundlatch/feature/compatibility/ShareResult.kt:173`) — smart organic loop! **HUGE MISS:** Zero `"More by Quazmoz"` link to `https://play.google.com/store/apps/dev?id=8067447984067693441` in `SettingsScreen.kt` — SoundLatch has **6,298 active users** who could drive free installs to `PressDeck`, `MotionGuard`, `FetchAhead`, and Wear OS apps!
7. **Instrumentation:** Zero third-party analytics SDKs (clean Data Safety posture; Data Safety live read-back `MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals (Play Developer Reporting API, 28-day window):**
  - `crashRate`: avg `0.05%`, **max/latest day spike = `1.39%`** (`0.0139`, above the `1.09%` overall bad-behavior threshold! `userPerceivedCrashRate=0.0%`).
  - `anrRate` / `userPerceivedAnrRate`: avg `0.05%`, **max spike = `1.35%`** (`0.0135`, **nearly 3× the `0.47%` bad-behavior threshold!**).
  - Bulk crash log (`2026-11-10`–`2026-12-22`): **15 crashes, 25 ANRs** in 30 days.
  - `excessiveWakeupRate`: `0.0%` (healthy); `lmkRate`: `0.0%` (healthy).
- **Code Risk Scan:**
  - Foreground service (`playback/src/main/kotlin/com/quinnfavo/soundlatch/playback/service/ProtectionServiceLauncher.kt:51`) has explicit `startForegroundService` race comments (line 60) — audit the 25 ANRs in Play Console Vitals to confirm they aren't foreground-service start timeouts (`ForegroundServiceDidNotStartInTimeException`) or main-thread audio routing queries.
  - `while (isActive)` loops in `SystemStateMonitors.kt:72,155` and `ApplicationCoroutines.kt:68` — verify proper suspension/cancellation and no CPU spin during active playback.
- **2027 Readiness & Bloat:**
  - Release build enables R8 + resource shrinking (`app/build.gradle.kts`: `isMinifyEnabled=true`, `isShrinkResources=true`). Verify DEX optimization/shrinking/obfuscation ≥25% in App Bundle Explorer (`MISSING_FROM_MCP`).
  - Native libs: `0` (immune to 16 KB page-size native risk). Drawable raster bloat: `0.0 KB` (clean vector/Compose assets).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `GET /reviews` returned `0` reviews modified in the last 7 days. Historical reviews and total rating count `N` are `MISSING_FROM_MCP` (*Play Console > Ratings and reviews*). **Priority #1:** Inspect every 1★–3★ review driving the **3.31★** average — respond to all unanswered negative reviews and fix the top 2 failure/expectation complaints.
- **KPI Baseline:** `6,298` active devices | `12,131` 30d device installs | `46.56%` legacy store conversion (`19,210` visitors -> `8,945` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **3.31★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Stop Bluetooth speakers & soundbars from sleeping during quiet audio. No sub.`) measuring *retained 1-day installers* (not just raw installs) to cut `"bluetooth"` mis-installs.
  2. **Screenshot 1 test:** Explicit *"Speaker Auto-Off Fix"* visual with soundbar + Bluetooth speaker vs current frame 1.
- **Custom Store Listings (3):**
  1. **Soundbar / Home Theater (`soundbar auto standby`, `samsung/lg/bose soundbar sleep`)** — emphasize Android TV + Digital/Near-Silent modes.
  2. **Bluetooth Speaker Keep-Awake (`bluetooth speaker turns off automatically`)** — highlight free Compatibility Wizard.
  3. **Localized Top Markets (`zh-TW`, `tr-TR`, `th`, `vi`)** — match already-shipped app locales.
- **Editorial / Featuring Path:** **Blocked by 3.31★ rating.** Once rating reaches `4.2★+` and ANR spikes stay `<0.30%`, SoundLatch's Phone + Tablet + Android TV coverage makes it a strong **Apps Innovation Corner** candidate (if US-registered small team).
