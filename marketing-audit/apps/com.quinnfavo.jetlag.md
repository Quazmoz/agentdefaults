# Marketing & Growth Audit — JetLag (`com.quinnfavo.jetlag`)

**Portfolio Role:** #20 Active App & Privacy-First World Clock / Travel Weather Companion (24 active devices, 9.23% conv, 0 ratings)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/JetLag`  
**Play Track State:** `production` (`1.11.5`, `54`) & `wear:production` (`1.11.5`, `55`); newer `1.11.9` (`62`/`63`) sitting on `internal` & `wear:internal`. Country availability: **172 countries** (`restOfWorld=None` — 5 fewer than siblings!). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/jetlag` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`; **Note:** `contactPhone: '+18458599272'` exposed publicly in Play details!)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`29/30` chars):** `JetLag: World Clock & Weather` — Strong 29/30 utilization, clean `[Brand]: [Core Function]`, policy-compliant.
- **Short Description (`72/80` chars):** `Weather, local time, forecasts & travel planning on Android and Wear OS.` — Clean, leaves 8 chars unused — **misses JetLag's #1 Ask Play differentiator: `"no GPS/location needed"` + `"time-zone overlap"`!**
- **Full Description (`2,099/4,000` chars):** **Excellent transparency** — opens immediately with *"Plan across cities without giving JetLag your device location"*, details exact Free vs Pro (`jetlag_pro`) limits, and explains optional 12-hour rewarded ad Pro clearly!
- **Release Notes (`1.11.5`):** **Only 1 locale (`en-US`)** despite 8 Play listings.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Travel & Local** or **Weather**; tags: `World Clock`, `Weather`, `Time Zones`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **MASSIVE Localization Gap (24 Code Locales vs Only 8 Play Listings):** Code ships **24 locales** (`ar`, `fil`, `zh-Hant`, `hi`, `hu`, `in`, `ms`, `nl`, `pl`, `pt-PT`, `sv`, `th`, `tr`, `uk`, `vi`, `zh-CN` + 8 listed), while Play only has **8** listings — **16 shipped languages lack Play metadata** on a *global travel app*!!
- **Website Parity:** `consultant.quinnfavo.com/apps/jetlag` matches platform, price (`Free + optional rewarded access + one-time Pro`), Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/aSuu5imEDwk`.
- **Contact & Country Hygiene:** Verify `contactPhone: +18458599272` exposure (differs from `SimpleCounter`'s `+14123533810`) and review why 5 countries are omitted (`172` vs `177`).

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars — keep current):** `JetLag: World Clock & Weather`
- **Short Description Variant A (`79/80` chars):** `World clock, time-zone overlap & city weather on Android + Wear OS. No GPS/sub.`
- **Short Description Variant B (`78/80` chars):** `Compare time zones & city forecasts on phone and Wear OS—no GPS, no account.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Track world cities, compare work/call overlap hours, and check local weather across Android and Wear OS—without granting GPS location or creating an account.** Designed for frequent flyers, remote global teams, and families across time zones.
  > - **Free Forever Essentials:** 2 saved cities, live local time & weather, 6-hour & 3-day forecasts, phone↔watch sync, **Wear OS Tile**, and **Watch Face Complication**—no forced banners.
  > - **One-Time Pro (`jetlag_pro`) or Optional 12-Hour Rewarded Pass:** Unlock unlimited cities, 24-hour/7-day forecasts, Travel Overlap Planner, and background weather refresh—no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`7/8` — PASS), Wear Screenshots (`4/8` — meets 4+ minimum; add 2 more showing Tile + Complication), Demo Video (`https://youtube.com/shorts/aSuu5imEDwk` — PASS!).
- **Local Asset Checks:** `play-store/icon-512.png` (`512x512`, `alpha=False`, `258.7 KB`) and `play-store/feature-graphic-1024x500.png` (`1024x500`, `alpha=False`, `612.3 KB`) **PASS**. Zero alpha defects across 78 local assets. Add 3 foldable phone screenshots before April 2027.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app-phone/src/main/kotlin/com/quinnfavo/jetlag/app/phone/review/PlayReviewClient.kt:16` (bounded 5s timeout — clean!).
2. **Onboarding & Time-to-Value:** Manual city picker (zero location permission wall!), plus dedicated `InstallWatchHelperScreen.kt` for smooth phone→watch installation.
3. **Wear OS Surface Visibility:** Standalone watch (`wear_standalone=true`) + `JetlagTileService` + `MainComplicationService`. No Phone Home Screen Widget (`has_app_widget=False` — a 2-city world-clock + weather phone widget would significantly boost daily phone retention!).
4. **Monetization & Store Labels:** Play Billing (`jetlag_pro`) + RevenueCat (`app96fb53ea83`) + AdMob Rewarded (`ca-app-pub-1229681629360299~7060751800`). Store labels: `"Contains ads"` + `"In-app purchases"`. Restore wired (`ProScreen.kt:88`, `PlayBillingGateway.kt:206`). **Manifest Leak Flag:** `app-wear/src/main/AndroidManifest.xml` declares `com.google.android.gms.permission.AD_ID` even though rewarded ads are phone-only!
5. **Retention & Re-engagement:** High uninstall churn (`13` uninstalls vs `15` installs in 30d) — likely caused by the 2-city free cap (remote workers/travelers often track 3 cities: Home + Work + Destination!) OR the 15 historical crashes! Testing a **3-city free cap** could boost retention and Pro overlap-planner upgrades.
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — cross-promote **`WristConvert`** (travel unit/currency/temp converter!) and **`BaroGuard`**!
7. **Instrumentation:** RevenueCat + AdMob SDKs; verify Data Safety (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **URGENT Historical Crash Spike:** Bulk `stats/crashes` (`2026-10-02`–`2026-11-29`) logged **15 crashes, 0 ANRs** on just ~24 active devices! Release notes for `1.11.5` mention fixing a release-only weather snapshot crash, and `1.11.9` is waiting on `internal` — verify zero crashes in `1.11.9` and promote!
- **Battery & Wake Lock:** `MainComplicationService` sets `UPDATE_PERIOD_SECONDS=1800` (30 min — reasonable for weather/time). Audit `BillingRefreshThrottle.kt:23`, `CityListScreen.kt:94`, `TravelPlannerScreen.kt:89` (`while (true)` loops) for lifecycle cancellation.
- **2027 Readiness & Bloat:** Both modules use `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables only `6.6 KB` (**ultra-lean!**). No fine-location permission (clean under Jan 27, 2027 location policy!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `24` active devices | `10` 30d installs | `9.23%` conversion (`65` visitors -> `6` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`World clock, time-zone overlap & city weather on Android + Wear OS. No GPS/sub.`).
  2. **Phone Screenshot 1 test:** Multi-city Time-Zone Overlap Planner ("Best call window: NYC ↔ Tokyo ↔ London") vs plain weather card.
- **Custom Store Listings (3):**
  1. **Remote Team Time-Zone Overlap Planner** (`time zone overlap app`, `world clock remote team`).
  2. **Privacy Weather App (No GPS Required)** (`weather app no location permission`).
  3. **16 Unlocalized Global Travel Markets** (`zh-CN`, `zh-TW`, `nl-NL`, `sv-SE`, `pl-PL`, `tr-TR`, `hi-IN`, `ar`, `id`, `vi`, `th`, etc.).
- **Editorial / Featuring Path:** Verify crash-free `1.11.9`, publish localized listings, cross `≥5` ratings (`4.0★+`), then target Travel/Productivity Wear OS spotlights.
