# Marketing & Growth Audit — WristLux (`com.quazmoz.wristlux`)

**Portfolio Role:** #32 Active App & Paid Sensor Specialist (5 active, **15.79% paid conversion**, 0 ratings)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristLux`  
**Play Track State:** `wear:production:completed` (`1.0.7`, code `8`); newer `1.0.10` (`11`) on `wear:internal`. Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristlux` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`27/30` chars):** `WristLux: Watch Light Meter` — Clean `[Brand]: [Core Function]`, 27/30 utilization, policy-compliant.
- **Short Description (`58/80` chars) — UNDERUTILIZED BY 22 CHARS!** `Wear OS light meter: live lux, modes, Tile & complication.` — Leaves 22 valuable characters blank where **foot-candles, plants/grow-lights, photo scouting, offline, no ads** should drive clicks!
- **Full Description (`1,423/4,000` chars):** Clear, honest use cases (desk, reading, plant/grow-light, photo/video, outdoor/evening), lux + foot-candles, Hold reading, session min/max/avg, calibration, standalone. Missing explicit **paid-once / zero-ads / zero-permissions** trust block and honest note about watch ambient-light-sensor hardware requirement.
- **Release Notes (`1.0.7`) — GENERIC FILLER:** `"Improved app stability... Fixed minor bugs and edge cases"` in **only 1 locale (`en-US`)** despite 29 Play listings! Replace with concrete user value when promoting `1.0.10`.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Light Meter`, `Lux Meter`, `Photography`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **Localization Gap:** Code ships **36 locales** vs **29 Play listings** (7 additional languages already in code: `bg`, `bn-BD`, `ca`, `el-GR`, `hr`, `ms`, `fil`, `zh-TW`, `pt-PT`).
- **Website Parity:** `consultant.quinnfavo.com/apps/wristlux` matches platform, `Paid download`, Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/RBhmpvGzl98`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `WristLux: Wear OS Light Meter` *(or keep `WristLux: Watch Light Meter`, `27/30` chars).*
- **Short Description Variant A (`79/80` chars):** `Wear OS lux & foot-candle light meter for plants, desks & photo. Offline, Tile.`
- **Short Description Variant B (`78/80` chars):** `Standalone Wear OS ambient light meter (lux/fc), hold, stats & Tile. Zero ads.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Check ambient light in lux or foot-candles right from your Wear OS watch—ideal for houseplant/grow-light placement, desk ergonomics, and photo/video scouting—with zero permissions, zero ads, and zero subscriptions.**
  > - **7 Practical Reference Modes:** General, Desk, Reading, Plant, Photo, Outdoor, and Evening targets, plus Hold Reading, calibration offset, and live Min/Max/Avg session stats.
  > - **Watch-First Glanceability:** Standalone offline operation (requires a watch ambient light sensor) with **Wear OS Tile** and **Watch Face Complication**. Pay once—no ads or accounts.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`5/8` — PASS; add 2 more showing **Plant Mode** and **Photo Scouting / Foot-Candles**!), Demo Video (`https://youtube.com/shorts/RBhmpvGzl98` — PASS).
- **Local Asset Checks:** `store-assets/feature-graphic-1024x500.png` (`513.9 KB`, `alpha=False`) and all `143` local assets have `alpha=False` (**PASS**).

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files invoke `ReviewManagerFactory`!
2. **Onboarding & Time-to-Value:** Instant zero-permission launch (`permissions=[]`!), standalone (`wear_standalone=true`).
3. **Wear OS Surface Visibility:** `WristLuxTileService` + `LuxComplicationService`.
4. **Monetization & Store Labels:** Pure **Paid download** (`0` IAPs, `0` ads). Respectable **15.79% paid conversion** (`19` visitors -> `3` acq) — problem is tiny discovery volume (`19` visitors/mo), not conversion!
5. **Retention & Re-engagement:** Tile + Complication (`2` uninstalls vs `4` installs).
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — cross-promote with **`BaroGuard`**, **`dbGuard`**, **`WristExposure`**, and **`WristSense`**!
7. **Instrumentation:** Zero analytics, zero permissions.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **Battery & Wake Lock:** Zero permissions, zero `WakeLock`, zero foreground service; `LuxComplicationService` sets `UPDATE_PERIOD_SECONDS=1800` (reads cached value — verify it never wakes the light sensor in background!).
- **2027 Readiness & Bloat:** `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs. **Drawable Bloat:** `mipmap-xxxhdpi/ic_launcher_foreground.png` (`220.3 KB`) + `mipmap-xxhdpi/ic_launcher_foreground.png` (`126.9 KB`) = **`347 KB`** of `661.1 KB` drawables (convert to vector/WebP!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `5` active devices | `3` 30d installs | **15.79% paid conversion** (`19` visitors -> `3` acq) | Rating: `<5`.
- **Store Listing Experiments (1):**
  1. **Short Description test:** Current `58`-char string vs Variant A (`Wear OS lux & foot-candle light meter for plants, desks & photo. Offline, Tile.`).
- **Custom Store Listings (2):**
  1. **Houseplant & Grow-Light Lux Meter** (`plant light meter wear os`, `grow light lux watch` — passionate hobbyist niche!).
  2. **Photography & Cinematography Incident Light Reference** (`wear os light meter photography`, `foot candle meter watch`).
- **Editorial / Featuring Path:** Promote `1.0.10` with real release notes, fix Short Description, wire `ReviewManager`, and drive cross-promo traffic from `WatchCheck` / `BaroGuard` / `WristSense`!
