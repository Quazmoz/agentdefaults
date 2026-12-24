# Marketing & Growth Audit — WristDash (`com.quazmoz.wristdash`)

**Portfolio Role:** #41 App & High-Upside Fresh Launch (Home Assistant Wear OS Dashboard `1.4.0`) Blocked by Website Lag, Missing Video & Short Copy  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristDash`  
**Play Track State:** `production` (`1.4.0`, `121`) & `wear:production` (`1.4.0`, `122`). 177 countries (`restOfWorld=true`). No GCS bulk stats recorded yet (brand-new launch!). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristdash` — **CRITICAL MISMATCH:** Website STILL marks WristDash as **`releaseStatus: "development"`, `price: "Coming soon"`, `playStoreUrl: null`, `hasTile: null`, `hasComplication: null`** even though `1.4.0` is LIVE in 177 countries!

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`26/30` chars):** `WristDash: Watch Dashboard` — Generic subtitle misses **Home Assistant** / **Smart Home**! Someone searching `"Home Assistant Wear OS"` won't immediately spot WristDash by title alone!
- **Short Description (`47/80` chars) — SEVERELY UNDERUTILIZED (33 CHARS WASTED!):** `Control Home Assistant from your Wear OS watch.` — Misses sensors, lights/scenes/climate, Quick Actions Tile, demo mode, and one-time Pro!
- **Full Description (`1,799/4,000` chars):** Honest, clear (`Home Assistant instance + long-lived access token`, confirmation for locks/garage doors, Quick Actions Tile up to 7 controls, Complication). **Missing:** Live **sensors** (temperature, humidity, battery, power — listed in `1.4.0` release notes!), **Demo Home mode** (huge zero-friction onboarding win!), and **Free (6 controls in 2 panels) vs one-time Pro (`wristdash_pro_lifetime`) / zero ads / zero subscription** transparency!
- **Release Notes (`1.4.0`, localized in 8 locales):** Great launch summary!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools** or **House & Home**; tags: `Home Assistant`, `Smart Home`, `Dashboard`, `Wear OS`.

### 2026 AI Discovery & MASSIVE Localization / Website Gaps
- **CRITICAL Website Parity Bug:** Immediately update `consultant/src/data/publicAppRegistry.ts` from `development / Coming soon` to `live`, `Free + one-time Pro`, `hasTile: true`, `hasComplication: true`, `accountRequired: false`, and live Play URL!
- **MASSIVE Localization Gap (30 Code Locales vs Only 8 Play Listings):** Code ships **30 locales** (`ar`, `fil`, `zh-TW`, `cs`, `da`, `el`, `fi`, `hi`, `hu`, `in`, `ms`, `nb`, `nl`, `pl`, `pt-PT`, `ro`, `sv`, `th`, `tr`, `uk`, `vi`, `zh-CN` + 8 listed) — **22 shipped languages lack Play listings!**

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars):** `WristDash: Home Assistant Dash` *(or `WristDash: Smart Home for Wear`, `30/30` — verify Google/Nabu Casa trademark phrasing; `"WristDash: HA Watch Dashboard"`, `29/30`, or `"WristDash: Home Controls Wear"`, `29/30` if keeping brand-safe!)*
- **Short Description Variant A (`79/80` chars):** `Wear OS dashboard & Tile for Home Assistant lights, scenes, climate & sensors.`
- **Short Description Variant B (`78/80` chars):** `Control Home Assistant lights, locks, scenes & sensors from Wear OS. 1x Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Control your Home Assistant lights, scenes, scripts, climate, covers, and live sensors straight from a custom Wear OS dashboard and Quick Actions Tile—with zero ads, zero cloud relay, and zero subscriptions.** No server handy? Try the built-in **Demo Home** before connecting.
  > - **Custom Watch Panels & Safety:** Organize favorites into panels, require confirmation on sensitive locks/garage doors, pin up to 7 shortcuts to the **Quick Actions Tile**, and launch via **Watch Face Complication**.
  > - **Honest One-Time Pro (`wristdash_pro_lifetime`):** Free for up to 6 controls across 2 panels (sensors included); one-time lifetime Pro removes all limits. Requires a Home Assistant instance, long-lived token, and paired Android phone.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`6/8` — PASS), Wear Screenshots (`8/8` — PASS), **Demo Video: MISSING (`""`)!**
- **Local Asset Checks:** Zero alpha defects across `77` local assets (**PASS**). Plan 3 foldable phone screenshots before April 2027.
- **Recommended 30s YouTube Shorts Demo:** Tap WristDash Tile → toggle living-room lights & check office temperature sensor → show confirmation guard on Garage Door! Instant hit on `r/homeassistant` & `r/WearOS`!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** Both `mobile/build.gradle.kts` and `wear/build.gradle.kts` include `review`, yet zero Kotlin files invoke `ReviewManagerFactory`! Prompt gently after 10 successful Home Assistant control triggers so WristDash hits `3.0★+` / `4.5★+` fast for new-launch featuring!
2. **Onboarding & Time-to-Value:** Includes `WelcomeScreen.kt`, `SetupScreen.kt`, `TroubleshootingScreen.kt`, and **built-in Demo Home** (awesome zero-friction try-before-setup!).
3. **Wear OS Surface Visibility:** `QuickActionsTileService` + `LaunchComplicationService` (`UPDATE_PERIOD_SECONDS=0`).
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`wristdash_pro_lifetime`), **zero ads** (`"In-app purchases"` only), `queryPurchasesAsync` restore (`ProBilling.kt:172`).
5. **Viral / Cross-Promo Loops:** `AboutScreen.kt:76` prints `"Quinn Favo (Quazmoz)"` — add a `"More Smart-Home Watch Apps by Quazmoz"` link (`8067447984067693441`) and **cross-promote WristDash directly inside `WebHookDeck` (182 active, 5.0★), `FlickDeck` (66 active, 5.0★), and `WristBridge` (45 active)!**
6. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Fresh launch — zero crashes/ANRs logged.
- **2027 Policy & Battery Watch:** Like `WebHookDeck`, connects to LAN Home Assistant URLs — verify Android 17 `ACCESS_LOCAL_NETWORK` behavior before targeting API 37 (Aug 25, 2027). Audit `OrganizerViewModel.kt:157`, `TileSelectorScreen.kt:185`, `DashboardScreen.kt:272` (`while (true)` loops). Both modules target `36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables `301.5 KB`.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** Brand-new launch (`0` reviews yet).
- **KPI Baseline:** Fresh launch (no bulk rows yet) — prime window to capture early momentum!
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current `47`-char string vs Variant A (`Wear OS dashboard & Tile for Home Assistant lights, scenes, climate & sensors.`).
  2. **Wear Screenshot 1 test:** Vibrant Quick Actions Tile (Lights / Climate / Garage / Temp 71°F) vs setup screen.
- **Custom Store Listings (3):**
  1. **Home Assistant Wear OS Quick Tile** (`home assistant wear os tile`, `smart home watch dashboard`).
  2. **Home Assistant Sensor Monitor on Watch** (`home assistant temperature sensor wear os`).
  3. **22 Unlocalized Code Markets** (`nl-NL`, `pl-PL`, `sv-SE`, `da-DK`, `no-NO`, `zh-CN`, `zh-TW`, `tr-TR`, `cs-CZ`, `fi-FI`, `ro`, etc. — Home Assistant is HUGE in Netherlands, Germany, Poland, and Nordics!).
- **Editorial / Featuring Path:** **PRIME NEW-LAUNCH FEATURING CANDIDATE (`<4` months old!)** — fix website `"development"` status, record 30s Shorts demo, expand Short Description, wire `ReviewManager`, launch on `r/homeassistant` to hit `≥10` 5★ ratings, and submit Play new-launch featuring nomination!
