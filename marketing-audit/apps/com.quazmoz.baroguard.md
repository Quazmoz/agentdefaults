# Marketing & Growth Audit — BaroGuard (`com.quazmoz.baroguard`)

**Portfolio Role:** #12 Active App & High-Converting Paid Watch Sensor App (82 active devices, **22.86% paid conversion**, **3.00★**)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/BaroGuard`  
**Play Track State:** `wear:production:completed` (`2.4.8`, code `34`); newer `2.5.0` (code `35` — **Altimeter/Vario Session Log + 13 more languages!**) on `wear:internal`. Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/baroguard` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `BaroGuard: Wear OS Barometer` — Strong 28/30 utilization, clean `[Brand]: [Core Function]`, policy-compliant.
- **Short Description (`79/80` chars):** `Wear OS barometer with pressure trends, estimated altitude, and vertical speed.` — Strong 79/80 utilization; clearly names barometer, trends, altitude, vertical speed.
- **Full Description (`1,047/4,000` chars):** **Very thin (only 26% of max length)!** Honestly notes hardware requirements (`built-in barometer`, *"Pressure readings and alerts update while the app is open"* — great anti-1★ honesty!), **but** misses high-value outdoor/health sub-intents (**hiking altimeter, paragliding/climbing variometer, weather-front & migraine pressure-drop tracking, 4 watch-face complications, session ascent/descent logs in 2.5.0**).
- **Release Notes (`2.4.8`):** Localized in 12 of 29 Play locales; `2.5.0` on internal has strong session-log value updates ready to localize and promote.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Weather** or **Tools**; tags: `Barometer`, `Altimeter`, `Hiking`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **Localization Alignment:** Excellent parity — **28 code locales vs 29 Play listings** (once `2.5.0`'s +13 languages ship to `wear:production`! Currently `2.4.8` on production has fewer code locales than its 29 Play listings, so promoting `2.5.0` fixes that gap!).
- **Rating Friction Diagnosis (`3.00★`):** Common 1★ drivers for paid barometer apps are: (1) users installing on watches *without* a barometer (mitigated by `android.hardware.sensor.barometer` manifest feature — verify `android:required="true"`!), (2) users expecting background storm/migraine push alerts while app is closed (the description says *"while the app is open"* late in paragraph 3 — move that upfront!).
- **Website Parity:** `consultant.quinnfavo.com/apps/baroguard` matches platform & `Paid download`, **EXCEPT `videoUrl` is `null`** despite Play having `https://youtu.be/744jWZzCZAI`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars):** `BaroGuard: Barometer Altimeter` *(or keep `BaroGuard: Wear OS Barometer`, `28/30` chars — test adding `Altimeter` if search volume warrants).*
- **Short Description Variant A (`79/80` chars):** `Wear OS barometer, altimeter & variometer with 30-day trends, alerts & 4 comps.`
- **Short Description Variant B (`78/80` chars):** `Offline Wear OS barometer & hiking altimeter: hPa/inHg trends, CSV & no ads.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Track live barometric pressure, pressure-drop trends, estimated altitude, and vertical climb speed directly on your Wear OS watch—100% offline with zero phone companion, zero account, and zero ads.** Built for hikers, climbers, weather watchers, and barometric-pressure sensitivity tracking on watches with a built-in barometer sensor.
  > - **Barometer & 30-Day Trends:** Live readings in `hPa/mbar`, `kPa`, `inHg`, or `mmHg`, reference calibration, 24h / 7d / 30d local history, CSV export, and customizable threshold alerts (updates while the app is open).
  > - **Altimeter & Variometer Sessions:** Calibrate starting altitude, track live climb/descent rate, total ascent/descent, elevation graphs, and saved session logs (v2.5+).
  > - **Watch-First Glanceability:** Includes a **Wear OS Tile** plus **4 Watch Face Complications** (Pressure, Pressure-Only, Trend, and Change). Pay once—no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`8/8` — PASS), Demo Video (`https://youtu.be/744jWZzCZAI` — PASS).
- **Local Asset Checks:** All `66` local assets have `alpha=False` (**PASS**). Verify at least 1 Wear screenshot highlights the **elevation graph / variometer session log** and **pressure trend chart**.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files call `ReviewManagerFactory` (only manual `PlayRatingLauncher.kt:28-29`). With **82 paid users** converting at **22.86%** and stuck at **3.00★**, adding a polite review prompt after a user finishes a ≥5 min elevation session or views 7-day history will lift rating fast!
2. **Onboarding & Time-to-Value:** Standalone (`wear_standalone=true`), `OnboardingScreen.kt`, only requests `POST_NOTIFICATIONS` when alerts are enabled (`BaroGuardApp.kt:82`). Clean wrist-first flow.
3. **Wear OS Surface Visibility:** **Rich surface set** — `BaroGuardTileService` + **4 Complications** (`Pressure`, `PressureOnly`, `PressureTrend`, `PressureChange`). Promote all 4 complications in the Play listing!
4. **Monetization & Store Labels:** Pure **Paid download** (`0` IAPs, `0` ads). Strong 22.86% paid conversion proves clear niche demand!
5. **Retention & Re-engagement:** 30-day history, variometer session log (`2.5.0`), Tile, 4 Complications.
6. **Viral / Cross-Promo Loops:** Has CSV export via `FileProvider` + `ACTION_SEND` (`HistoryCsvShareIntent.kt:44-50`). **Missing** `"More by Quazmoz"` link (`8067447984067693441`) in `SettingsScreen.kt` — cross-promote `WristSense`, `WristExposure`, `WristLux`, and `dbGuard` to 82 paid sensor-enthusiast watch users!
7. **Instrumentation:** Zero third-party analytics, zero internet permission.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API volume threshold (`{}`); **zero crashes/ANRs** in bulk crash reports (`stats/crashes` absent = clean!).
- **Battery & Wake Lock Watch:** All **4 Complications** declare `UPDATE_PERIOD_SECONDS=1800` (30 min) in `app/src/main/AndroidManifest.xml`. If a user places 2–3 BaroGuard complications on a watch face simultaneously, verify they share cached readings rather than waking the barometer sensor repeatedly. Zero `WakeLock`s or foreground services.
- **2027 Readiness & Bloat:** `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables only `189.1 KB` (very lean!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; historical reviews & `N` `MISSING_FROM_MCP`. Inspect every review behind **3.00★** in Play Console, reply transparently, promote `2.5.0` from `wear:internal`, and add in-app review prompt!
- **KPI Baseline:** `82` active devices | `31` 30d installs | **22.86% paid conversion** (`70` visitors -> `16` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **3.00★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Wear OS barometer, altimeter & variometer with 30-day trends, alerts & 4 comps.`).
  2. **Wear Screenshot 1 test:** Live Pressure Trend Graph + hPa readout vs single numeric gauge.
- **Custom Store Listings (3):**
  1. **Hiking & Climbing Altimeter / Variometer** (`wear os altimeter`, `watch variometer hiking`).
  2. **Weather & Pressure-Drop / Migraine Watch** (`barometric pressure drop wear os`, `watch pressure trend`).
  3. **Aviation / Paragliding Vario** (`wear os variometer vertical speed`).
- **Editorial / Featuring Path:** **Blocked by 3.00★ rating.** Rescue to `4.2★+` after promoting `2.5.0` — paid conversion of `22.9%` proves strong product-market fit!
