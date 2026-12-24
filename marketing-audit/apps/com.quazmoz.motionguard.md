# Marketing & Growth Audit — MotionGuard (`com.quazmoz.motionguard`)

**Portfolio Role:** #19 Active App & **5.00★ High-Retention Security Utility** Ready for Better Positioning (25 active, **62.5% retention**, 6.2% conv)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/MotionGuard`  
**Play Track State:** `production` (`0.1.9`, `500020`) & `wear:production` (`0.1.9`, `500019`); `0.1.10` (`500022`/`500021` — arming guards + Arabic!) on `internal` & `wear:internal`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/motionguard` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`25/30` chars):** `MotionGuard: Motion Alarm` — Underutilized by 5 chars and repeats `"Motion"` twice! Misses high-volume `"Anti-Theft"` / `"Don't Touch"` / `"Charger"` intent.
- **Short Description (`77/80` chars):** `Arm a phone motion alarm that sounds if the phone is moved while you're away.` — Clear, honest, policy-compliant, **but omits Wear OS remote arming & charger-unplug alarm!**
- **Full Description (`2,521/4,000` chars):** Clear, privacy-honest (*"Continuous raw accelerometer traces are not kept"*), clean Free vs Pro (`motionguard_pro_lifetime`) sections. **Missing upfront:** Explicit *"no forced banners—optional rewarded preview or one-time Pro"* reassurance (Play shows `"Contains ads"` from AdMob Rewarded!) and **Wear OS Left-Behind / Remote Arm Tile** highlights!
- **Release Notes (`0.1.9`):** **Only 1 locale (`en-US`)** despite 8 Play listings; version number `0.1.9` reads pre-1.0.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Anti-Theft`, `Alarm`, `Security`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **MASSIVE Localization Gap (23 Code Locales vs Only 8 Play Listings):** `res/values-*` ships **23 locales** (`ar`, `fil`, `zh-Hant`, `hi`, `hu`, `in`, `ms`, `nl`, `pl`, `pt-PT`, `th`, `tr`, `uk`, `vi`, `zh-CN` + 8 listed), while Play only has **8** listings — **15 shipped languages lack Play metadata!**
- **Website Parity:** `consultant.quinnfavo.com/apps/motionguard` matches platform, price (`Free + optional rewarded access + one-time Pro`), Tile, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/BTcj428lZF0`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `MotionGuard: Anti-Theft Alarm` *(eliminates duplicate `"Motion"`, captures highest-volume `"Anti-Theft Alarm"` search intent in 29/30 chars!)*
- **Short Description Variant A (`79/80` chars):** `Phone anti-theft motion & charger unplug alarm with Wear OS remote arm & alerts`
- **Short Description Variant B (`78/80` chars):** `Don't-touch phone motion & unplug alarm—arm from Android or Wear OS. No subs.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Protect your phone on a café table, airport charger, hotel nightstand, or shared desk—with instant motion and charger-removal alarms plus Wear OS wrist controls.** Local-first security with zero accounts, zero cloud tracking, and zero banner ads.
  > - **Free Core Protection:** Arm a local phone motion alarm with customizable settle delay, pre-arm sensitivity test, and local trigger history (raw sensor streams are never saved).
  > - **Pro & Wear OS Companion (`motionguard_pro_lifetime`):** Add charger-unplug monitoring, Wear OS remote arm/disarm Tile, and Left-Behind watch alerts—preview via optional rewarded ad or unlock permanently with a one-time purchase.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`5/8` — PASS), Wear Screenshots (`5/8` — PASS), Demo Video (`https://youtube.com/shorts/BTcj428lZF0` — PASS!).
- **Local Asset Checks:** `play-store/icon-512.png` (`512x512`, `alpha=False`, `195.3 KB`) and `play-store/feature-graphic-1024x500.png` (`1024x500`, `alpha=False`, `499.3 KB`) **PASS**. Note: `play-store/icon full size.png` (`1024x1024`, `1,128.3 KB`) exceeds Play's `1,024 KB` icon limit — keep only as source art, never upload. Add 3 foldable phone screenshots before April 2027.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** Both `app/build.gradle.kts` and `wear/build.gradle.kts` include `review`, yet zero `.kt` files call `ReviewManagerFactory`! With a **5.00★** rating and **62.5% retention**, adding a polite review prompt after 3 successful armed/disarmed sessions will grow rating volume fast!
2. **Onboarding & Time-to-Value:** Includes `OnboardingScreen.kt` + `CalibrationScreen.kt` (live sensitivity test before arming — builds huge user trust!).
3. **Wear OS Surface Visibility:** Implements `MotionGuardTileService` + `LeftBehindMonitor.kt`. No Watch Face Complication (`has_complication_service=False` — optional low-effort status complication could raise daily watch visibility).
4. **Monetization & Store Labels:** Play Billing (`motionguard_pro_lifetime`), RevenueCat (`app7ddcf92588`), AdMob Rewarded (`ca-app-pub-1229681629360299~7070793420`). Store labels: `"Contains ads"` + `"In-app purchases"`. Restore wired (`HomeViewModel.kt:497`, `BillingRepository.kt:367`). **Ops Hygiene Flag:** `mra-agent doctor` flagged **`legacy_revenuecat_key_bindings: ["motionguard"]`** — migrate off legacy RC key binding when doing ops maintenance! Also `wear/build.gradle.kts` includes `revenuecat` & `billing` dependencies even though rewarded/billing flows live on `:app` — verify if removable to slim the watch APK!
5. **Retention & Re-engagement:** Strong **62.5% net retention** (`9` uninstalls vs `24` installs)!
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) in `HelpPrivacyScreen.kt` — cross-promote **`PressDeck`**, **`WristCapture`**, and **`SoundLatch`**!
7. **Instrumentation:** RevenueCat + AdMob SDKs; verify Data Safety (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); bulk crashes show **0 crashes, 1 ANR** (`2026-11-17`) — stable!
- **Battery & Wake Lock Watch:**
  - `ArmedMonitoringService.kt` (`FOREGROUND_SERVICE_SPECIAL_USE`) has `while (true)` loops at lines `275, 288` — confirm clean coroutine suspension/cancellation and no stuck partial wake locks when disarmed (March 2026 5% threshold).
  - `LeftBehindMonitor.kt:384` uses `AlarmManager` on watch — verify inexact/bounded confirmation alarms only.
- **2027 Readiness & Bloat:** Both `:app` and `:wear` use `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables only `19.3 KB` (**ultra-lean!**).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; historical `N` `MISSING_FROM_MCP`. Rating: **5.00★**!
- **KPI Baseline:** `25` active devices | `20` 30d installs | `6.20%` conversion (`129` visitors -> `8` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **5.00★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Phone anti-theft motion & charger unplug alarm with Wear OS remote arm & alerts`).
  2. **Phone Screenshot 1 test:** Café/airport charging scenario visual ("Unplugged? Instant Alarm + Watch Alert") vs plain arm button.
- **Custom Store Listings (3):**
  1. **Public Charger / Airport Anti-Theft** (`charger unplug alarm android`, `don't touch my phone alarm`).
  2. **Wear OS Left-Behind Phone Alert** (`wear os phone left behind alert`).
  3. **15 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `hi-IN`, `ar`, `nl-NL`, `pl-PL`, `tr-TR`, `id`, `vi`, `th`, `uk`, etc.).
- **Editorial / Featuring Path:** **5.00★** rating + Phone+Wear+Shorts video — promote `0.1.10` as clean `1.0.0`, wire `ReviewManager` for rating volume `N`, and nominate for **Apps Innovation Corner** once `N ≥ 10`!
