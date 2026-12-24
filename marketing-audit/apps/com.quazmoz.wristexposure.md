# Marketing & Growth Audit — WristExposure (`com.quazmoz.wristexposure`)

**Portfolio Role:** #37 Active App & Outdoor UV/Wind-Chill Wear Utility with Broken Website Links & Missing Video (2 active, 5.56% conv)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristExposure`  
**Play Track State:** `wear:production:completed` (`0.4.4`, code `8`) & `wear:internal:completed` (`8`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristexposure` — **BROKEN LINK ON PLAY:** `details.contactWebsite` points to **`https://consultant.quinnfavo.com/privacy/wristexposure`** (the privacy page, NOT `/apps/wristexposure`!)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`30/30` chars):** `WristExposure: UV Index & Cold` — Full 30/30 utilization, clean `[Brand]: [Core Function]`, policy-compliant!
- **Short Description (`75/80` chars):** `UV Index and wind chill on your Wear OS watch, with a Tile and complication` — Clear, specific, policy-compliant!
- **Full Description (`2,533/4,000` chars):** Strong honest data-freshness design (*"never shows zero in its place"*, current/aging/cached badges, clear outdoor use cases). **Missing upfront:** Explicit **Free vs one-time Pro (`wristexposure_pro`)** boundary and **no-account / no-ads / no-subscription** statement!
- **Release Notes (`0.4.4`):** **Only 1 locale (`en-US`)** despite 8 Play listings; version `0.4.4` reads pre-1.0.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Weather**; tags: `UV Index`, `Weather`, `Wind Chill`, `Wear OS`.

### 2026 AI Discovery & CRITICAL Website / Localization Parity
- **DOUBLE Website Parity Failure:**
  1. Play `details.contactWebsite` points to `/privacy/wristexposure` instead of `/apps/wristexposure`!
  2. On `consultant.quinnfavo.com/apps/wristexposure`, **`price`, `purchaseModel`, `accountRequired`, AND `videoUrl` are ALL `null`/blank!!**
- **MASSIVE Localization Gap (24 Code Locales vs Only 8 Play Listings):** Code ships **24 locales**, while Play lists only **8** — **16 shipped languages** (`ar`, `fil`, `zh-TW`, `hi`, `hu`, `in`, `ms`, `nl`, `pl`, `pt-PT`, `ru`, `th`, `tr`, `uk`, `vi`, `zh-CN`) lack Play listings!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars — keep current):** `WristExposure: UV Index & Cold`
- **Short Description Variant A (`79/80` chars):** `Live UV Index, sun safety & wind-chill alerts on Wear OS—Tile, comp & 1x Pro.`
- **Short Description Variant B (`78/80` chars):** `Wear OS UV Index & cold wind-chill tracker with Tile, complication & no subs.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Check real-time UV Index and wind-chill cold severity right from your Wear OS watch before a run, hike, ski trip, or beach day—standalone, no account, no ads, and no subscription.**
  > - **Honest Environmental Readings:** Local UV rating (Low → Extreme) plus air temperature, wind speed, and wind-chill severity—clearly labeled current, aging, or cached (never fakes `0` when data is unavailable).
  > - **Glanceable Watch Surfaces:** Includes a **Wear OS Tile** and **Watch Face Complication**, plus optional threshold alerts and expanded controls via one-time Pro (`wristexposure_pro`).

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`7/8` — PASS), **Demo Video: MISSING (`""`)!**
- **CRITICAL LOCAL ASSET DEFECT:** `artifacts/play-store-graphics/feature-graphic-1024x500.png` (`653.7 KB`) has **`alpha=True`** AND sits in a non-canonical `artifacts/` folder! Flatten alpha to 24-bit RGB PNG and move to canonical `play-store/feature-graphic/`.
- **Recommended 30s YouTube Shorts Demo:** Show the UV Index Complication on a sunny outdoor wrist → tap into the Tile → swipe between UV Index & Wind Chill cards!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero Kotlin files call `ReviewManagerFactory` (only manual `PlayRatingLauncher.kt`).
2. **Onboarding & Time-to-Value:** Standalone (`wear_standalone=true`), uses `ACCESS_COARSE_LOCATION` only (NOT fine location — clean under Jan 27, 2027 fine-location policy!).
3. **Wear OS Surface Visibility:** `WristExposureTileService` + `WristExposureComplicationService` (`UPDATE_PERIOD_SECONDS=0`).
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`wristexposure_pro`), zero ads (`"In-app purchases"` only), `restorePurchases()` wired (`MainRoute.kt:455`, `ProEntitlementManager.kt:104`).
5. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — natural outdoor sensor cluster with **`BaroGuard`**, **`WristLux`**, and **`JetLag`**!
6. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **2026–2027 Readiness & Bloat:**
  - **`targetSdk=35`** (`app/build.gradle.kts`) — bump to `36`!
  - `build.gradle.kts` mentions `ndk` — verify no unaligned `.so` native libs exist (16 KB page-size rule mandatory for Wear OS since Sept 15, 2026!).
  - Audit `AndroidSensorRepository.kt:56,238` and `WeatherRepository.kt:34` (`while (true)` / `while (isActive)`) for background battery hygiene.
  - `isMinifyEnabled=true`, `isShrinkResources=true`. `mipmap-xxxhdpi/ic_launcher_foreground.png` (`124.9 KB` of `367.5 KB`) convertible to vector/WebP.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `2` active devices | `4` 30d installs | `5.56%` conversion (`54` visitors -> `3` acq) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Live UV Index, sun safety & wind-chill alerts on Wear OS—Tile, comp & 1x Pro.`).
  2. **Wear Screenshot 1 test:** Bold UV Index dial (`UV 8 • VERY HIGH • SPF Needed`) vs dual menu card.
- **Custom Store Listings (2):**
  1. **Summer / Sun Safety UV Index Watch** (`wear os uv index complication`, `sunscreen uv watch app` — strong seasonal peak April–August!).
  2. **Winter Skiing / Running Wind-Chill Watch** (`wear os wind chill watch`) + publish 16 unlocalized code languages!
- **Editorial / Featuring Path:** Fix `contactWebsite` URL + website blank fields + bump `targetSdk=36` + ship `1.0.0` + add Shorts video before summer UV search season peaks!
