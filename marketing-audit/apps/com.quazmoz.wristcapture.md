# Marketing & Growth Audit — WristCapture (`com.quazmoz.wristcapture`)

**Portfolio Role:** #16 Active App & High-Intent Remote-Control Companion (37 active devices, 10.1% conv, 0 ratings yet)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristCapture`  
**Play Track State:** `production` (`0.4.0-rc33`, `10035`) & `wear:production` (`0.4.0-rc33`, `20035`); `0.4.0-rc34` (`10036`/`20036`) on `internal` & `wear:internal`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristcapture` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`30/30` chars):** `WristCapture: Phone Screenshot` — Full 30/30 utilization, clean `[Brand]: [Core Function]`, policy-compliant.
- **Short Description (`76/80` chars):** `Screenshot your Android phone from your Wear OS watch. 10 captures included.` — Clear, honest about the 10-capture free starter allowance, policy-compliant.
- **Full Description (`3,941/4,000` chars):** Very thorough, transparent on AccessibilityService disclosure (`isAccessibilityTool=false` posture per `google-play-2026-policy.md`), compatibility checks, Tile, and Complication. **Watch out:** At `3,941` chars, leave breathing room under `4,000`.
- **Release Notes (`0.4.0-rc33`):** **Two defects:** (1) Version name displays `-rc33` (`0.4.0-rc33`) on production — looks like an unfinished release candidate to shoppers! Move to clean semantic release `1.0.0`! (2) Release notes localized in **only 1 locale (`en-US`)** despite 8 Play listings.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Screenshot`, `Remote Control`, `Wear OS`, `Utilities`.

### 2026 AI Discovery & Localization / Website Parity
- **Website Parity Errors (`consultant/src/data/publicAppRegistry.ts`):**
  1. `price` says `'Free + one-time Lifetime Pro'` — **OMITS optional rewarded ads** (`RewardedCaptureActivity.kt` + AdMob `ca-app-pub-1229681629360299~7274214650` + RevenueCat `app6bbc5a55bf`)! That mismatch against Play's `"Contains ads"` badge hurts Ask Play trust.
  2. `videoUrl` is `null` despite Play having Shorts video `https://youtube.com/shorts/-iahCR3yCS8`.
- **Localization Gap:** Code ships **11 locales** (`values-hi`, `values-nl`, `values-zh-rCN` shipped in code!), while Play lists only **8** locales — **3 high-volume shipped languages (`hi-IN`, `nl-NL`, `zh-CN`) lack Play listings!**

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars — keep current):** `WristCapture: Phone Screenshot`
- **Short Description Variant A (`79/80` chars):** `Trigger Android phone screenshots from your Wear OS watch Tile. 10 free tries.`
- **Short Description Variant B (`78/80` chars):** `Remote phone screenshot button on your Wear OS watch—Tile, comp & 1-time Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Take a standard Android phone screenshot straight from your Wear OS watch—no awkward Power + Volume Down grip, ideal for mounted phones, demos, and one-handed capture.** Press Capture in the watch app, **Wear OS Tile**, or **Watch Face Complication**, and your phone saves a normal system screenshot locally.
  > - **Transparent Accessibility & Privacy:** Uses Android's built-in screenshot action via opt-in AccessibilityService (never reads screen content, zero cloud uploads, zero accounts).
  > - **Test Before You Spend Credits:** Includes a free phone-side compatibility test, 10 included remote captures, optional rewarded capture credits, or a one-time Lifetime Pro unlock (`wristcapture_pro_lifetime`)—no forced ads, no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`6/8` — PASS), **Wear Screenshots: ONLY `3/8`!!** — **FLAG: Below the 4+ minimum for featuring/promotional eligibility!** Add at least 2 more square Wear OS screenshots (e.g., Tile capture button, Complication on watch face, Capture Confirmation screen). Demo Video (`https://youtube.com/shorts/-iahCR3yCS8` — PASS).
- **Local Asset Excellence:** All `32` local assets have `alpha=False`, **AND WristCapture ALREADY has all 3 April 2027 foldable screenshots captured cleanly** (`outer-10x16` `1260x2016`, `inner-4x3` `2688x2016`, `inner-1x1` `2106x2106`)! Upload them to Play Console once validated.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** Both `mobile/build.gradle.kts` and `wear/build.gradle.kts` include `review`, yet zero Kotlin files invoke `ReviewManagerFactory`! With 37 active users and 0 ratings shown, prompting after a user's 3rd successful remote screenshot will rapidly unlock WristCapture's first 5★ rating badge!
2. **Onboarding & Time-to-Value:** Strong guided AccessibilityService disclosure + free phone-side test (`02-accessibility-disclosure.png`, `04-compatibility-test.png`). Good trust design for a high-permission utility.
3. **Wear OS Surface Visibility:** Implements `WristCaptureTileService` + `WristCaptureComplicationDataSourceService` (`UPDATE_PERIOD_SECONDS=0`).
4. **Monetization & Store Labels:** Hybrid model: 10 free captures + AdMob Rewarded credits (`RewardedCaptureActivity.kt:35`) + RevenueCat virtual currency (`CaptureTrialStore.kt:34`) + Play Billing one-time Lifetime Pro (`wristcapture_pro_lifetime`). Store labels: `"Contains ads"` + `"In-app purchases"`. Restore wired (`BillingEntitlementRepository.kt:627`).
5. **Retention & Re-engagement:** Respectable **48% net retention** (`15` uninstalls vs `29` installs) for an AccessibilityService setup flow.
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — cross-promote **`PressDeck`** (phone button remapper) and **`FlickDeck`** (watch gesture shortcuts) inside the phone Help tab!
7. **Instrumentation:** RevenueCat + AdMob SDKs; verify Data Safety (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API volume threshold (`{}`); bulk crashes show **0 crashes, 1 ANR** (`2026-12-12`).
- **AccessibilityService Policy (from `google-play-2026-policy.md`):** Maintain `isAccessibilityTool=false`, prominent in-app disclosure, and exact Play Console Accessibility declaration.
- **Battery & Wake Lock:** Zero `WakeLock`, zero `AlarmManager`, zero foreground service, `UPDATE_PERIOD_SECONDS=0` — **very clean!** Audit `EntitlementPolicy.kt:191` (`while (true)`).
- **2027 Readiness & Bloat:** `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, `0.0 KB` raster drawables (**ultra-lean!**).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `37` active devices | `27` 30d installs | **10.1% conversion** (`198` visitors -> `20` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Phone Screenshot 1 test:** Replace `01-welcome.png` with a split action frame showing *Watch Tap → Phone Captures Screenshot Instantly* (huge conversion lift over a generic welcome screen!).
  2. **Short Description test:** Current vs Variant A (`Trigger Android phone screenshots from your Wear OS watch Tile. 10 free tries.`).
- **Custom Store Listings (2):**
  1. **Hands-Free / Tripod / Mounted Phone Screenshots** (`remote screenshot wear os`, `take phone screenshot from watch`).
  2. **3 Unlocalized Code Markets** (`zh-CN`, `hi-IN`, `nl-NL`).
- **Editorial / Featuring Path:** Ship clean `1.0.0` (drop `-rc33`), upload 2+ Wear screenshots (`3 → 5+`), wire `ReviewManager` to hit `≥5` ratings (`4.0★+`), then consider Wear OS Utility featuring.
