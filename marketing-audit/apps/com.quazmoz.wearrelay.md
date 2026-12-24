# Marketing & Growth Audit — WearRelay (`com.quazmoz.wearrelay`)

**Portfolio Role:** #18 Active App & **34.31% High-Intent Breakout Niche** (iPhone → Wear OS ANCS Bridge, 26 active, 37 30d installs!)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WearRelay`  
**Play Track State:** `wear:production:completed` (`1.1.2`, code `28`); `1.1.3` (`29`) on `wear:internal`; stale `internal:draft` (`0.1.3-foundation`, `4`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wearrelay` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `WearRelay: iPhone to Wear OS` — **Killer keyword-intent title!** 28/30 utilization, policy-compliant.
- **Short Description (`69/80` chars):** `Receive supported iPhone notifications on compatible Wear OS watches.` — Honest, policy-safe, leaves 11 unused chars where `Bluetooth ANCS` + `no companion app` could win technical searchers.
- **Full Description (`1,593/4,000` chars):** Exceptionally honest about compatibility and limitations (*"doesn't handle phone calls, message replies, media controls or health syncing"* — smart anti-1★ guard!). **Missing:** Explicit explanation of **Free evaluation vs one-time Lifetime Pro (`wearrelay_pro_lifetime`)** (not even mentioned in the visible opener!), zero-cloud/local-Bluetooth privacy pitch, and clear step-by-step ANCS setup expectations.
- **Release Notes (`1.1.2`):** **Gold standard** — localized in all **21 Play locales** with crisp, honest bullets!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools** (or **Communication**); tags: `Wear OS`, `Bluetooth`, `Notifications`, `Utilities`.

### 2026 AI Discovery & CRITICAL Website Parity Breakdown
- **Massive Demand Signal:** **34.31% store conversion** (`102` visitors -> `35` acquisitions in 30d) — #3 highest conversion rate in the entire portfolio! Huge pent-up demand from iPhone users with Pixel Watch / Galaxy Watch / Wear OS devices.
- **CRITICAL Website Parity Failure (`consultant/src/data/publicAppRegistry.ts`):**
  - On `consultant.quinnfavo.com/apps/wearrelay`, **`price`, `purchaseModel`, `hasTile`, `hasComplication`, AND `videoUrl` are ALL `null`/blank!!**
  - Meanwhile, Play ships one-time Pro (`wearrelay_pro_lifetime`), `ConnectionTileService`, `ConnectionComplicationService`, and Shorts video `https://youtube.com/shorts/976oZq67v2Q`! Fix all 5 fields immediately so Ask Play / Gemini sees full entity parity!
- **Localization Alignment:** **Perfect 21/21 parity** between code locales (`values-*`) and Play listings!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`28/30` chars — keep current):** `WearRelay: iPhone to Wear OS`
- **Short Description Variant A (`79/80` chars):** `Show iPhone notifications on Wear OS over Bluetooth ANCS—no iOS app, no cloud.`
- **Short Description Variant B (`78/80` chars):** `Mirror supported iPhone alerts to Wear OS via Bluetooth ANCS. Local, 1x Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **See your iPhone notifications on a compatible Wear OS watch over direct Bluetooth (Apple ANCS)—with zero iOS companion app, zero cloud servers, and zero subscriptions.** Built for iPhone owners who love their Wear OS watch and want private, local notification forwarding.
  > - **Direct Watch-Side Setup:** Pick your paired iPhone right on the watch, verify Bluetooth/ANCS with built-in diagnostics and a real-notification test, and monitor live status from the **Wear OS Tile** or **Watch Face Complication**.
  > - **Honest Scope (Read Before Installing):** Mirrors supported iOS notifications only; does *not* support phone calls, message replies, media controls, or health sync, and does not replace initial watch setup.
  > - **Private & Fair Pricing:** Notification text stays strictly on your watch (never uploaded or included in bug reports). Try with built-in evaluation, then unlock permanently with one-time Pro (`wearrelay_pro_lifetime`)—no ads, no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), **Wear Screenshots: ONLY `3/8`!!** — **FLAG: Below the 4+ minimum for featuring/promotional eligibility!** Add at least 2–3 more square Wear OS screenshots: (1) Live mirrored iPhone notification preview, (2) Pairing/Bluetooth diagnostics checklist, (3) Connection Tile & Watch Face Complication. Demo Video (`https://youtube.com/shorts/976oZq67v2Q` — PASS!).
- **Local Asset Hygiene:** `.phase0-evidence/.../screenshots/*.png` contains `30` alpha PNGs (QA evidence folder — keep out of `play-store/screenshots/<locale>/wear/`).

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE & GRADLE!** Neither `review` dependency nor `ReviewManagerFactory` exists in `WearRelay`. Given its **34.3% conversion**, adding a polite review prompt **only after a user completes a real iPhone notification test + 3 days of connected uptime** could rapidly build a standout 4.5★+ rating!
2. **Onboarding & Time-to-Value:** **High churn alert (`54` uninstalls vs `68` install events = `79%`!)** — driven by Bluetooth ANCS pairing friction or users expecting call/reply support. Ensure first-launch screen walks through iPhone Bluetooth → `"Share System Notifications"` toggle with clear numbered steps!
3. **Wear OS Surface & Manifest Flag:** Implements `ConnectionTileService`, `ConnectionComplicationService` (`UPDATE_PERIOD_SECONDS=0`), and `wear-ongoing`. **CRITICAL MANIFEST CHECK:** `app/src/main/AndroidManifest.xml` declares **`wear_standalone: "false"`** even though WearRelay has **NO Android phone module**! Verify if `wear_standalone=false` is restricting standalone watch Play Store discovery on iPhone-paired watches — watch-only apps normally declare `wear_standalone="true"`!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`wearrelay_pro_lifetime`), zero ads (`"In-app purchases"` only), `queryPurchasesAsync` restore (`ProBillingRepository.kt:136`).
5. **Retention & Re-engagement:** Ongoing notification with explicit Stop button, fast awake reconnects (`1.1.2`/`1.1.3`), Tile + Complication.
6. **Viral / Cross-Promo Loops:** Has `ACTION_SEND` export (`MainActivity.kt:472`), zero cross-promo link (`8067447984067693441`) — cross-promote standalone Wear OS utilities (`CountCue`, `WristSense`, `BaroGuard`, `FidgetDrop Wear`) specifically suited to iPhone+Wear OS users!
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API volume threshold (`{}`); zero bulk crashes/ANRs logged (**clean!**).
- **2026–2027 Policy & Battery Watch (`google-play-2026-policy.md`):**
  - **`targetSdk=35`** (`app/build.gradle.kts`) — lags behind `targetSdk=36` across sibling apps! Plan upgrade to API 36 while preserving Bluetooth-only `FOREGROUND_SERVICE_CONNECTED_DEVICE` (never add location/local-network permissions!).
  - `WearRelayConnectedDeviceService.kt:68-69` carefully guards `startForeground()` promotion. Monitor BLE reconnect loop (`FoundationApp.kt:802`, `IphonePairingAdvertiser.kt`) for excessive partial wake locks against March 2026's **5% session threshold**.
  - `MainActivity.kt:548-550` toggles `FLAG_KEEP_SCREEN_ON` cleanly.
- **Bloat:** `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs. Drawables total `810.0 KB` (`ic_launcher_foreground.png` `116.9 KB`) — optimize rasters to WebP/vector.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `26` active devices | `37` 30d installs | **34.31% conversion** (`102` visitors -> `35` acq!) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Show iPhone notifications on Wear OS over Bluetooth ANCS—no iOS app, no cloud.`).
  2. **Wear Screenshot 1 test:** Live iPhone message alert appearing on Wear OS watch face vs setup screen.
- **Custom Store Listings (2):**
  1. **Pixel Watch / Galaxy Watch + iPhone Users** (`use galaxy watch with iphone`, `pixel watch iphone notifications`) — huge Reddit/YouTube search volume!
  2. **Compatibility-First Honest Landing** emphasizing *"Notifications Only • No Calls/Replies"* to slash the 79% churn rate.
- **Editorial / Featuring Path:** **High viral/community upside** (r/WearOS, r/PixelWatch, YouTube Shorts!). Fix `3 → 6` Wear screenshots, verify `wear_standalone`, fix website parity, add `ReviewManager`, and publish a 45s YouTube setup tutorial!
