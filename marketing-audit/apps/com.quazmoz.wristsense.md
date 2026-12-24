# Marketing & Growth Audit — WristSense (`com.quazmoz.wristsense`)

**Portfolio Role:** #14 Active App & Paywall-Expectation Rating Recovery Case (47 active devices, **2.50★**, **4.49% conv**)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristSense`  
**Play Track State:** `wear:production:completed` (`1.1.13`, code `27`), `wear:internal:completed` (`27`), `internal:draft` (empty phone track draft). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristsense` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `WristSense: Sensor Dashboard` — Clean `[Brand]: [Core Function]`, 28/30 utilization, policy-compliant.
- **Short Description (`78/80` chars) — TRUST/EXPECTATION BUG:** `Wear OS sensor dashboard: dB meter, compass, level, barometer, lux & altitude.` — **CRITICAL ISSUE:** `dB meter` is listed **FIRST** (and `barometer, lux & altitude` take half the string), YET `1.1.13` moved `dB meter`, `barometer`, `lux`, and `altitude` behind **WristSense Pro**! Free users tapping the app expecting a free dB meter/barometer feel bait-and-switched — directly fueling the **2.50★** rating and **4.49%** conversion!
- **Full Description (`3,584/4,000` chars):** Very honest and detailed (`FREE SENSOR TOOLS` vs `WRISTSENSE PRO`), explicitly names one-time Pro (`pro_unlock`) and no subscription.
- **Release Notes (`1.1.13`, localized in 9 locales):** Transparent about moving sound meter to Pro and making magnetic field / G-force / rotation free.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Sensors`, `Compass`, `Level`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **Localization Gap:** Code ships **18 locales** (`values-ar`, `values-da`, `values-hi`, `values-hu`, `values-in`, `values-ms`, `values-nl`, `values-pl`, `values-pt-rPT`, `values-zh-rCN` shipped in code!), while Play only lists **9** locales — **9 shipped markets lack Play listings!**
- **Website Parity:** `consultant.quinnfavo.com/apps/wristsense` aligns on platform, price, Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/ytd-2g--5s0?feature=share` (strip `?feature=share` query param on Play!).
- **Cannibalization Watch:** Overlaps in Pro with `BaroGuard` (barometer), `dbGuard` (dB meter), `WristLux` (lux meter), and `WatchCheck` (hardware tester). **Position WristSense explicitly as the all-in-one live instrument dashboard** (free Compass + Bubble Level + G-Force + Magnetometer + Rotation, optional Pro upgrade for dB/Barometer/Lux/Charts), while keeping `BaroGuard`/`dbGuard`/`WristLux` as deep single-purpose specialist tools!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`28/30` chars — keep current):** `WristSense: Sensor Dashboard`
- **Short Description Variant A (`79/80` chars — fixes bait-and-switch!):** `Wear OS compass, bubble level, G-force & gyro free; Pro adds dB, baro & lux.`
- **Short Description Variant B (`78/80` chars):** `Free Wear OS compass, level, magnetic & G-force dashboard + Pro sensor charts.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Turn your Wear OS watch into a live instrument dashboard—100% standalone, offline, with zero ads and zero subscriptions.** Read **Compass (with bearing target), Bubble Level, Magnetic Field (µT), G-Force, Rotation Rate, and full Sensor Inventory free**—or unlock one-time Pro for sound dB, barometer, altitude, ambient lux, and trend charts.
  > - **Custom Watch-First Dashboard:** Pin only the sensors you care about, view quick stats via **Wear OS Tile** and **Watch Face Complication**, and export readings via Share.
  > - **Hardware-Honest:** Automatically detects which physical sensors your watch actually contains (`Sensor Inventory`).

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/ytd-2g--5s0?feature=share` — PASS).
- **Local Asset Checks:** All `58` local assets have `alpha=False` (`454x454` verified on `bubble_level.png` — **PASS**). **Creative Conversion Tip:** Make Wear Screenshot 1 show the **FREE Compass + Bubble Level instrument cluster** (not a Pro-locked dB screen!) so free installers experience zero disappointment on first open.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files call `ReviewManagerFactory` (only manual `PlayRatingLauncher.kt:28`). Add a gentle post-session review prompt after 5 sensor sessions to lift **2.50★ → 4.2★+**.
2. **Onboarding & Time-to-Value:** Standalone (`wear_standalone=true`), customizable dashboard (`DashboardEditScreen.kt`), only requests `RECORD_AUDIO` if user uses the dB meter.
3. **Wear OS Surface Visibility:** Implements `WristSenseTileService` + `WristSenseComplicationService`.
4. **Monetization & Store Labels:** Clean one-time Play Billing (`pro_unlock`), zero ads (`"In-app purchases"` only), `restorePurchases()` wired (`ProScreen.kt:104`, `BillingRepository.kt:212`). **Note:** Moving `dB meter` from free to Pro in `1.1.13` likely upset early free users — consider grandfathering existing users or offering a 60-second live preview of Pro sensors so users verify hardware compatibility before buying!
5. **Retention & Re-engagement:** Solid **58% net retention** (`16` uninstalls vs `38` installs), showing users who stick like the tool!
6. **Viral / Cross-Promo Loops:** Has `ACTION_SEND` sharing (`SensorDetailScreen.kt:508-512`)! `AboutScreen.kt:49` displays plain text `"Quazmoz"` — turn that into a subtle `"More Watch Tools by Quazmoz"` link (`8067447984067693441`) cross-promoting `WatchCheck`, `WristRevive`, and `BaroGuard`!
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs logged (**clean!**).
- **Battery & Wake Lock Watch:**
  1. `WristSenseComplicationService` sets **`UPDATE_PERIOD_SECONDS=600` (every 10 minutes!)** in `app/src/main/AndroidManifest.xml` — 144 wakeups/day! Move to `0` (event-driven on cache update) or `>=1800` to protect watch battery!
  2. `SensorRepository.kt:118,131` and `ReadingCache.kt:135` have `while (true)` loops — verify sensor listeners unregister immediately on `onPause`/background!
- **2027 Readiness & Bloat:** `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs. **Drawable Bloat:** `mipmap-xxxhdpi/ic_launcher_foreground.png` (`241.5 KB`) + `mipmap-xxhdpi/ic_launcher_foreground.png` (`141.7 KB`) = **383 KB** of `607 KB` total drawables (convert to VectorDrawable/WebP!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; historical reviews & `N` `MISSING_FROM_MCP`. **Priority #1:** Read the **2.50★** reviews in Play Console, reply clearly explaining the free sensor suite vs one-time Pro, fix the Short Description `"dB meter"` bait-and-switch, and wire `ReviewManager`!
- **KPI Baseline:** `47` active devices | `30` 30d installs | **4.49% conversion** (`178` visitors -> `8` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **2.50★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Wear OS compass, bubble level, G-force & gyro free; Pro adds dB, baro & lux.`).
  2. **Wear Screenshot 1 test:** Free Compass + Bubble Level gauge screen vs sensor list screen.
- **Custom Store Listings (2):**
  1. **Wear OS Compass & Bubble Level** (`wear os compass`, `smartwatch spirit level`) — aligns 100% with the FREE tier!
  2. **9 Unlocalized Code Markets** (`zh-CN`, `nl-NL`, `pl-PL`, `ar`, `hi-IN`, `da-DK`, `hu-HU`, `id`, `ms`).
- **Editorial / Featuring Path:** **Blocked by 2.50★ rating.** Rescue to `4.2★+` first.
