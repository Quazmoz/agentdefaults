# Marketing & Growth Audit — DriftCue (`com.quazmoz.driftcue`)

**Portfolio Role:** #34 Active App & Differentiated Privacy-First Posture App (2 active, **14.29% conv** on 21 visitors, hidden earbud head-tracking!)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/DriftCue`  
**Play Track State:** `production:completed` (`0.1.6`, code `7`) & `internal:completed` (`7`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/driftcue` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`26/30` chars):** `DriftCue: Posture Reminder` — Clean `[Brand]: [Core Function]`, 26/30 utilization, policy-compliant (`"Neck & Posture"` or `"Text Neck"` captures huge pain-point intent!).
- **Short Description (`76/80` chars):** `Private phone-angle and desk-camera reminders that wait for sustained drift.` — Clear, honest, emphasizes on-device privacy + anti-nagging dwell time!
- **Full Description (`2,655/4,000` chars):** Strong privacy honesty (*"Camera monitoring is active only while the Desk Camera screen is visible"*, on-device pose landmarks, no subscription).
  - **HIDDEN FEATURE CHECK:** Codebase contains `EarbudHeadTrackingService.kt:493` (`app/src/main/AndroidManifest.xml`)! If spatial-audio earbud head-tracking posture detection is user-accessible (or shipping soon), it is a **massive viral differentiator** completely absent from the Play listing!
- **Release Notes (`0.1.6`):** Localized in all 8 Play locales (good!), **but version `0.1.6` reads very early alpha** to health/posture buyers!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Health & Fitness**; tags: `Posture`, `Ergonomics`, `Neck Health`, `Reminders`.

### 2026 AI Discovery & Localization / Website Parity
- **Localization Gap (15 Code Locales vs 8 Play Listings):** Code ships **15 locales** (`ar`, `zh-TW`, `hi`, `in`, `pt-PT`, `tr`, `zh-CN` shipped in code!), while Play lists only **8** — **7 shipped languages lack Play listings!**
- **Website Parity:** `consultant.quinnfavo.com/apps/driftcue` matches platform & price, **EXCEPT `videoUrl` is `null`** despite Play having `https://youtu.be/5fD0aBVyMdc`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `DriftCue: Text Neck & Posture` *(or keep `DriftCue: Posture Reminder`, `26/30` chars — `"Text Neck"` is a massive high-intent Android search phrase!)*
- **Short Description Variant A (`79/80` chars):** `Fix text neck & desk slouch privately: phone-angle + on-device camera cues. 1x`
- **Short Description Variant B (`78/80` chars):** `Private text-neck & desk posture alerts that wait for real slouching. No subs.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Correct "text neck" and desk slouching without nagging pop-ups or cloud cameras.** DriftCue calibrates to your natural posture, waits for sustained slouching, and gives a gentle local nudge—100% on-device with zero accounts, zero video uploads, and zero subscriptions.
  > - **Phone Angle Guard (Free):** Monitors phone tilt while you use other apps, with customizable dwell time, sensitivity, cooldowns, and 15-minute snooze.
  > - **Desk Camera Mode (One-Time Pro, `driftcue_pro`):** On-device pose-landmark check for head, shoulders, and hips—runs only while the Desk Camera screen is open, never records or uploads video.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS), **10-inch Tablet Screenshots: `2`** (below the 4+ minimum for tablet featuring — add 2 more!), Demo Video (`https://youtu.be/5fD0aBVyMdc` — PASS).
- **Local Asset Checks:**
  - All `12` local assets have `alpha=False`, **AND all 3 April 2027 foldable screenshots (`outer-10x16`, `inner-4x3`, `inner-1x1`) are already captured!**
  - **Icon Spec Flag:** `play-store/icon.png` is **`1254×1254` (`950.0 KB`)** — Google Play requires exact **`512×512`** (`<=1024 KB`) for icon uploads! Resize the repo asset to `512×512`.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files invoke `ReviewManagerFactory`! Prompt gently after 5 completed posture sessions!
2. **Onboarding & Time-to-Value:** Has `OnboardingScreen.kt` + `TodayScreen.kt` + live calibration; requests `CAMERA` only for Pro Desk Camera.
3. **Monetization & Store Labels:** Clean Play Billing one-time product (`driftcue_pro`), **zero ads** (`"In-app purchases"` only), `queryPurchasesAsync` restore (`GooglePlayBillingGateway.kt:62`).
4. **Retention & Re-engagement:** Ongoing notification snooze/stop controls + local history (`HistoryScreens.kt`). Adding a **Quick Settings Tile** ("Pause Posture Guard") and **Home Screen Widget** ("Today's Upright Time") would raise daily stickiness!
5. **Viral / Cross-Promo Loops:** Has `ACTION_SEND` diagnostics share (`MainActivity.kt:388,436`). Zero cross-promo link (`8067447984067693441`) — perfect ergonomic pair with **`WalkReset`** (walking breaks for desk workers!) and **`MedTick`**!
6. **Instrumentation:** Zero third-party analytics SDKs (huge privacy advantage for a camera posture app!).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **MASSIVE APK BLOAT FLAGGED:** `app/src/main/res/drawable-nodpi/driftcue_brand_icon.png` is **`950.0 KB`** (100% of drawable footprint!) — resize/compress to WebP/vector immediately to cut ~900 KB!
- **Battery & Wake Lock Watch:** Two foreground services (`PhoneAngleMonitoringService` + `EarbudHeadTrackingService`, `FOREGROUND_SERVICE_SPECIAL_USE`) + `while (true)` loops in `MonitorScreen.kt:924`, `SettingsScreen.kt:817`, `TodayScreen.kt:69` — verify sensor batching (`SENSOR_DELAY_NORMAL`) and clean teardown so background posture monitoring doesn't trip March 2026's **5% excessive partial wake lock / battery threshold**! Verify ML pose-landmark native `.so` libraries (if MediaPipe/ML Kit bundled via Gradle) are **16 KB page-size compliant**!
- **2027 Readiness:** `isMinifyEnabled=true`, `isShrinkResources=true`.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `2` active devices | `3` 30d installs | **14.29% conversion** (`21` visitors -> `3` acq) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Fix text neck & desk slouch privately: phone-angle + on-device camera cues. 1x`).
  2. **Phone Screenshot 1 test:** Clear side-by-side silhouette diagram ("Phone Too Low → Gentle Nudge • Zero Cloud Camera") vs plain UI card.
- **Custom Store Listings (2):**
  1. **Text Neck / Phone Tilt Guard** (`text neck reminder android`, `stop looking down at phone app`).
  2. **Privacy Desk Camera Posture Coach** (`offline posture camera app no subscription`) + publish 7 unlocalized code languages (`zh-CN`, `zh-TW`, `tr-TR`, `hi-IN`, `ar`, `id`, `pt-PT`)!
- **Editorial / Featuring Path:** Ship `1.0.0`, shrink the 950 KB drawable, verify if `EarbudHeadTrackingService` is ready to market (huge press/Reddit hook!), wire `ReviewManager`, and cross-promote with `WalkReset`!
