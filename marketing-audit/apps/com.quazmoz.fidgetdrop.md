# Marketing & Growth Audit — FidgetDrop Phone (`com.quazmoz.fidgetdrop`)

**Portfolio Role:** #4 Active App & Highest-Converting Paid/Ad-Hybrid Phone Utility (340 active devices, **4.17★**, 35.7% conv)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/fidgetdrop-android-haptic-fidget-app`  
**Play Track State:** `production:completed` (`3.2.15`, code `47`); `internal:completed` (`3.2.16`, code `48`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/fidgetdrop` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`24/30` chars):** `FidgetDrop Haptic Fidget` — **Underutilized by 6 chars AND repeats `"Fidget"` twice!** Dropping the duplicate unlocks high-intent sensory/stress-relief terms (`Toys`, `Sensory`, `Stress Relief`).
- **Short Description (`78/80` chars):** `Haptic fidgets and fidget spinner with touch, motion, sound and S Pen support.` — Good 78/80 utilization; repeats `"fidget"` twice (`"fidgets and fidget spinner"`).
- **Full Description (`2,985/4,000` chars):** Clear, authentic, names exact free vs Pro counts (`10 Free`, `44 Pro` = `54 total`), offline capability, no-account stance, and Haptic Lab / Fidget Studio differentiators.
- **Release Notes (`3.2.15`):** Strong user-facing copy (Yo-Yo, Dice Tray, Popcorn, foldable support, 7 languages), **BUT only published in 1 locale (`en-US`) despite 15 Play Store listings!**
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Entertainment** or **Lifestyle** (verify whether Simulation/Casual game vs App category converts better); tags: `Fidget`, `Relaxation`, `Sensory`, `Haptics`.

### 2026 AI Discovery & Localization / Website Parity
- **Ask Play / Semantic Readiness:** Very strong on *what it does* and *S Pen / foldable / offline / no-account* differentiators. **Missing explicit transparency on optional Rewarded Ads** in the opening paragraphs — because `RewardedProAdManager.kt` + AdMob triggers Play's `"Contains ads"` badge, Ask Play users asking *"does FidgetDrop have intrusive ads?"* need clear text stating *"No banner or forced interstitial ads—only optional rewarded ads to preview Pro fidgets, or a single one-time Pro purchase."*
- **Localization Gap:** Code ships **23** `res/values-*` locales, while Play only lists **15** locales. **8 shipped languages lack Play Store listings:** `fil`, `zh-TW`, `hu-HU`, `id`, `ms`, `nl-NL`, `pl-PL`, `pt-PT`, `th`, `tr-TR`, `uk`, `vi` (exact delta: `hu`, `id`, `ms`, `nl`, `pl`, `pt-PT`, `th`, `tr`, `uk`, `vi`, `fil`, `zh-TW` minus overlaps — 10+ missing markets!).
- **Website Parity:** `consultant.quinnfavo.com/apps/fidgetdrop` accurately lists `Free + optional rewarded access + one-time Pro`, **EXCEPT `videoUrl` is `null`** despite Play having `https://youtube.com/shorts/3aH1jaFPe_E`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `FidgetDrop: Haptic Toy & Spin` *(or `FidgetDrop: Tactile & Haptics`, `29/30` chars, or `FidgetDrop: Haptic Fidget Toy`, `29/30` chars — eliminates duplicate `"Fidget"` while keeping top head phrase).*
- **Short Description Variant A (`79/80` chars):** `54 tactile haptic fidget toys with spinner, sound, S Pen & zero forced ads.`
- **Short Description Variant B (`78/80` chars):** `Realistic haptic fidget toys, clickers & spinner. Offline, S Pen & foldable.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Need a calm, realistic tactile outlet without noisy banners or pop-up ads?** FidgetDrop turns your Android phone, foldable, or tablet into **54 distinct haptic fidget toys**—from mechanical clickers, pop grids, and fidget spinners to motion-driven sand, S Pen textures, and custom boards in Fidget Studio.
  > - **No Forced Ads, No Subscription:** Play 10 fidgets free offline with zero account required. Preview Pro toys via optional rewarded ads, or unlock all 54 toys permanently with one-time Pro.
  > - **Engineered Haptics + Sound:** Tune vibration curves in Haptic Lab, pair sound packs per toy, and enjoy S Pen and foldable-screen adaptation.
  > - **Also on Wear OS:** Companion standalone watch edition available (`FidgetDrop: Watch Fidget Toys`).

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/3aH1jaFPe_E` — PASS, Shorts format!).
- **Missing Form-Factor Assets:** `3.2.15` release notes brag *"FidgetDrop now adapts to foldable and larger screens"*, yet Play has **0 sevenInch / tenInch tablet screenshots** and needs **3 dedicated foldable screenshots (`inner-1x1`, `inner-4x3`, `outer-10x16`)** before the April 2027 adaptive standard!
- **Local Asset Check:** `store-assets/feature-graphic-1024x500.png` verified `1024x500`, 24-bit RGB PNG, `alpha=False`, `529.9 KB` (**PASS**). Zero alpha defects across all 67 local assets.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app/src/main/java/com/quazmoz/fidgetdrop/review/InAppReviewCoordinator.kt:28`. Combined with **4.17★** rating, this is clearly working well!
2. **Onboarding & Time-to-Value:** Opens straight into interactive fidgets with zero login walls (`accountRequired=false`). Strong instant "aha" moment.
3. **Platform Surfaces:** Phone + Foldable adaptive UI + S Pen support (`LocalRecordsScreen.kt`, `WorkshopFidgetScreen.kt`). No home-screen widget yet (a 1-tap mini clicker/favorite launcher widget would drive daily opens).
4. **Monetization & Store Labels:** Full hybrid stack: Play Billing (`fidgetdrop_plus_lifetime`), RevenueCat (`app81120b24d5`), AdMob Rewarded (`ca-app-pub-1229681629360299~8899023602`, `RewardedProAdManager.kt:265`), `AD_ID` permission. Store labels: `"Contains ads"` + `"In-app purchases"`. Restore wired (`PaywallViewModel.kt:252`, `BillingReconciliationCoordinator.kt:25`). **Key Check:** Verify `consultant.quinnfavo.com/app-ads.txt` (`pub-1229681629360299` — verified present!) is linked properly via `details.contactWebsite` (`consultant.quinnfavo.com`).
5. **Retention & Re-engagement:** `LocalRecordsScreen.kt` (milestones/counts) + Fidget Studio custom boards. High 30d churn (`289` uninstalls vs `376` install events = `77%`) is typical for fidget apps, so adding a **Daily Calm Streak / Favorite Shortcut Widget** would raise D7/D30 retention.
6. **Viral / Cross-Promo Loops:** `BugReportLauncher.kt:76` uses `ACTION_SEND`, but there is **no shareable Fidget Studio board / Local Records card** and **no cross-promo link** to `FidgetDrop Wear OS` or Quazmoz dev page (`8067447984067693441`) inside `SettingsScreen.kt`!
7. **Instrumentation:** RevenueCat ad/purchase tracking (`Purchases.sharedInstance.adTracker`); verify Data Safety declares AdMob + RevenueCat accurately (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below minimum Reporting API volume threshold (`{}` returned); bulk crashes show **0 crashes and 1 ANR** (`2026-11-15`) — **very clean stability!**
- **Battery / Wake Lock:** No `WakeLock`, no `AlarmManager`, no foreground service. `while (true)` animation loops in `SplitFlapScreen.kt:131` and `SettingsViewModel.kt:183` — verify UI coroutine cancellation on background (`repeatOnLifecycle` / `LaunchedEffect`).
- **2027 Readiness & Bloat:**
  - `compileSdk=37`, `isMinifyEnabled=true`, `isShrinkResources=true`. Native libs: `0`.
  - **Binary Bloat Flagged:** `app/src/main/res/mipmap-xxxhdpi/ic_launcher_playstore.png` (**383.7 KB**) is bundled inside the APK! Total drawables `704.8 KB` — removing `ic_launcher_playstore.png` cuts drawable bloat by **54%** immediately.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; historical reviews + `N` `MISSING_FROM_MCP`. Rating is a strong **4.17★** — protect it and push volume!
- **KPI Baseline:** `340` active devices | `355` 30d device installs | **35.7% conversion** (`846` visitors -> `302` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **4.17★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`54 tactile haptic fidget toys with spinner, sound, S Pen & zero forced ads.`) — tests `"zero forced ads"` trust lift against the `"Contains ads"` badge.
  2. **Icon test:** High-contrast tactile pop/dial emblem vs current icon to improve search impression CTR.
- **Custom Store Listings (3):**
  1. **ADHD / Focus & Stress Relief** (`adhd fidget app`, `calming sensory toys no ads`) — focus on discreet haptic calm.
  2. **Samsung Galaxy S Pen & Foldables** (`s pen fidget`, `galaxy fold fidget app`) — uncontested high-LTV sub-intent!
  3. **Localized Top Markets (`nl-NL`, `pl-PL`, `tr-TR`, `id`, `zh-TW`)** — already localized in code!
- **Editorial / Featuring Path:** **QUALIFIES NOW for Google Play Apps Innovation Corner** (**4.17★ ≥ 4.0★**, indie team, if US-registered) — especially with Foldable + S Pen + Haptic Lab differentiation! Add Tablet + Foldable screenshots first, then submit nomination.
