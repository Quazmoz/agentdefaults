# Marketing & Growth Audit — WristBridge (`com.quazmoz.wristbridge`)

**Portfolio Role:** #15 Active App & High-LTV Automation Complication Hub (45 active devices, 10.61% conv, 0 ratings yet)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristBridge`  
**Play Track State:** `production` (`1.0.0`, `100002`) & `wear:production` (`1.0.0`, `100001`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristbridge` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`26/30` chars):** `WristBridge: Complications` — Clean `[Brand]: [Core Function]`, 26/30 utilization, policy-compliant; 4 unused chars (`Watch` or `Wear` would clarify platform immediately for searchers!).
- **Short Description (`78/80` chars):** `Custom Wear OS complications from Tasker, Home Assistant, phone battery & APIs` — **Outstanding 78/80 copy!** Nails 4 high-intent power-user terms (`Tasker`, `Home Assistant`, `phone battery`, `APIs`) cleanly.
- **Full Description (`2,962/4,000` chars):** Super clear, concrete, honest about Free vs Pro (Phone battery, Tasker, Custom values free; Home Assistant, JSON APIs, Uptime Kuma / GitHub Actions templates Pro), stale-value resilience, and Wear OS Tile. **Missing upfront:** Explicit *"no banners or forced ads—only optional rewarded preview or one-time Lifetime Pro"* reassurance to offset Play's `"Contains ads"` badge!
- **Release Notes (`1.0.0`, localized in all 9 Play locales):** Crisp, user-facing, well localized.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools** (or **Personalization**); tags: `Wear OS`, `Complications`, `Tasker`, `Home Assistant`.

### 2026 AI Discovery & Localization / Website Parity
- **Localization Gap:** Code ships **15 locales** (`values-ar`, `values-b+zh+Hant`, `values-hi`, `values-in`, `values-tr`, `values-vi`, `values-zh-rCN` shipped in code!), while Play lists only **9** locales — **7 shipped languages lack Play metadata!**
- **Website Parity:** `consultant.quinnfavo.com/apps/wristbridge` matches platform, price (`Free + optional rewarded access + one-time Pro`), Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/SiYSaDoYpn0`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars):** `WristBridge: Watch Data Comps` *(or `WristBridge: Wear OS Data Tile`, `30/30`; best balance: keep `WristBridge: Complications` `26/30` or use `WristBridge: Watch Face Data`, `28/30` so non-jargon users also understand "complications"!)*
- **Short Description Variant A (`79/80` chars):** `Show phone battery, Tasker, Home Assistant & API data on any Wear OS watch face`
- **Short Description Variant B (`78/80` chars):** `Custom Wear OS watch face complications for phone battery, Tasker & JSON APIs.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Put live phone battery, Tasker variables, Home Assistant sensors, Uptime Kuma monitors, GitHub Actions builds, or any JSON API directly on any Wear OS watch face—with zero cloud relay, zero account, and zero forced ads.**
  > - **Free Everyday Sources:** Phone battery + charging state, Tasker variable bridge, custom manual labels, and **Wear OS Tile**—free forever.
  > - **One-Time Pro (`wristbridge_pro_lifetime`):** Unlock Home Assistant REST entities, arbitrary HTTPS JSON endpoints, and Uptime Kuma / GitHub Actions templates via optional rewarded preview or a single lifetime purchase (no subscription).
  > - **Built for Reliability:** Watch caches the last value so brief disconnects never blank your watch face; automatic stale indicators keep readings honest.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS), **Wear Screenshots: ONLY `3/8`!!** — **FLAG: Below the 4+ screenshot minimum for featuring/promotional eligibility!** Add at least 2 more square Wear OS screenshots (e.g., live watch face showing Phone Battery + Home Assistant complications, WristBridge Tile, and Complication Config picker). Demo Video: `https://youtube.com/shorts/SiYSaDoYpn0` (**PASS**).
- **Local Asset Checks:** `store-assets/play/app-icon.png` (`512x512`, `201.6 KB`, `alpha=True` — 32-bit PNG icon allowed by Play; confirm no baked corners). Zero alpha issues on all 71 other assets. Add 3 foldable phone screenshots before April 2027.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app/src/main/java/com/quazmoz/wristbridge/review/PlayReviewClient.kt:15` (`ReviewManagerFactory.create`). Good foundation — once active users cross ~60–100, ensure trigger fires after a user's first verified watch-face complication sync so WristBridge rapidly crosses the 5-rating display threshold!
2. **Onboarding & Time-to-Value:** Includes `RestTemplateChooserScreen.kt` (ready-made Uptime Kuma / GitHub Actions / Home Assistant templates!) + `DeviceStateSourceEditorScreen.kt` (1-tap Phone Battery setup — great instant "aha" moment!).
3. **Wear OS Surface Visibility:** Implements `WristBridgeComplicationService` (`UPDATE_PERIOD_SECONDS=0`) + `ComplicationConfigActivity` + `WristBridgeTileService`.
4. **Monetization & Store Labels:** Play Billing (`wristbridge_pro_lifetime`) + RevenueCat (`appd9c037bd25`) + AdMob Rewarded (`ca-app-pub-1229681629360299~2177702580`). Store labels: `"Contains ads"` + `"In-app purchases"`. Restore wired (`PhoneApp.kt:381`, `ActivationSourceCreation.kt:111`). **Manifest Hygiene Flag:** `wear/src/main/AndroidManifest.xml` declares `com.google.android.gms.permission.AD_ID` even though rewarded ads run on phone! Remove unused `AD_ID` from `:wear` if unneeded.
5. **Retention & Re-engagement:** Watch-face complications are one of the highest-retention surfaces in Android (users glance 50+ times/day).
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — natural cross-promo triangle with **`WebHookDeck`** (write/trigger actions), **`WristDash`** (multi-metric watch dashboard), and **`FlickDeck`** (gesture triggers)!
7. **Instrumentation:** RevenueCat + AdMob SDKs; verify Data Safety (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero crashes/ANRs logged in bulk reports (**clean!**).
- **Battery & Wake Lock:** `WristBridgeComplicationService` uses `UPDATE_PERIOD_SECONDS=0` (clean!), `StaleTransitionScheduler.kt:62` uses `AlarmManager.set()` (inexact/battery-safe!). Audit `LatestStateSyncGate.kt:24`, `CanonicalSourceRepository.kt:526`, and `RevenueCatRewardedProRepository.kt:598` (`while (true)` loops) to verify clean suspension/cancellation.
- **2027 Readiness & Bloat:** Both `:app` and `:wear` use `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, `0.0 KB` raster drawables (**ultra-lean vector UI!**). Note: Like `WebHookDeck`, verify Android 17 `ACCESS_LOCAL_NETWORK` behavior for LAN Home Assistant/Uptime Kuma URLs before targeting API 37.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; no `ratings_*_overview.csv` file (`<5` ratings — `MISSING_FROM_MCP`).
- **KPI Baseline:** `45` active devices | `26` 30d installs | **10.61% conversion** (`132` visitors -> `14` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Show phone battery, Tasker, Home Assistant & API data on any Wear OS watch face`).
  2. **Phone Screenshot 1 test:** Real watch face closeup showing Phone Battery + Server Up + Room Temp complications vs setup form screen.
- **Custom Store Listings (3):**
  1. **Phone Battery on Wear OS Watch Face** (`phone battery complication wear os` — HUGE evergreen search query, 100% FREE tier!).
  2. **Tasker & Home Assistant Watch Complication** (`tasker wear os complication`, `home assistant watch face`).
  3. **7 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `tr-TR`, `hi-IN`, `ar`, `id`, `vi`).
- **Editorial / Featuring Path:** **High-upside Apps Innovation Corner candidate** once it adds ≥2 Wear screenshots (bringing `3 → 5+`) and reaches `≥5` ratings at `4.0★+` (Note: `1.0.0` may also qualify for **new-launch featuring nomination** if launched `<4` months ago and once `3.0★+`!).
