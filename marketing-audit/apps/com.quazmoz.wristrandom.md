# Marketing & Growth Audit — WristRandom (`com.quazmoz.wristrandom`)

**Portfolio Role:** #9 Active App & High-Retention Wear OS Utility Needing First Ratings (114 active devices, 18.33% conv, **65% net retention**)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristRandom`  
**Play Track State:** `wear:production:completed` (`1.2.0`, code `21`) & `wear:internal:completed` (`21`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristrandom` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`23/30` chars):** `WristRandom: Randomizer` — **Underutilized by 7 chars AND repeats `"Random"` twice!** Wasted title real estate misses `"Dice"`, `"Coin"`, `"Wheel"`, and `"Wear OS"` search intent.
- **Short Description (`79/80` chars):** `Wear OS randomizer for dice, coin, picker, teams, wheel, Tile and complication.` — Strong 79/80 utilization covering every tool!
- **Full Description (`2,317/4,000` chars):** Very clear structure (`QUICK RANDOM TOOLS`, `FREE FEATURES`, `WRISTRANDOM PRO`), explicit *"no subscription or advertising"*, honest free/Pro split.
- **Release Notes (`1.2.0`):** Clear, user-facing, **but localized in only 1 locale (`en-US`)** despite 10 Play listings.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools** or **Entertainment**; tags: `Dice`, `Randomizer`, `Decision Maker`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **Localization Mismatch:** Code ships **10 locales** including **`values-hi` (Hindi)** and **`values-zh-rCN` (Simplified Chinese)** — YET Play Store listings omit both `hi-IN` and `zh-CN` (spending 3 of its 10 Play slots on `es-419`, `es-ES`, `es-US`)! Adding `hi-IN` and `zh-CN` Play listings captures two massive markets already translated in code.
- **Ask Play / Semantic Gaps:** Mention tabletop/board games (D&D d4/d6/d8/d10/d12/d20 if supported!), classroom/board-game team picks, offline/no-account stance, and zero-permission privacy (`VIBRATE` is the **only** Android permission — zero internet/tracking permissions!).
- **Website Parity:** `consultant.quinnfavo.com/apps/wristrandom` aligns on platform, price, Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/ozywoDqb4bI`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars):** `WristRandom: Dice, Coin, Wheel` *(eliminates duplicate `"Random"`, utilizes 30/30 chars with top 3 search nouns!)*
- **Short Description Variant A (`79/80` chars):** `Wear OS dice roller, coin flip, spin wheel, random number & team picker. Tile.`
- **Short Description Variant B (`78/80` chars):** `Roll dice, flip coins, spin a wheel & pick names on Wear OS. Offline, no ads.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Roll dice, flip coins, pick random numbers, split teams, and spin a decision wheel straight from your Wear OS watch—100% offline with no phone, no account, and no ads.** Built for board games, tabletop nights, sports, classrooms, and quick tiebreakers.
  > - **Free Forever Tools:** Multi-die roller, coin flip (with best-of-three), range random number generator, sample list picker, optional haptics, **Wear OS Tile**, and **Watch Face Complication**.
  > - **One-Time Pro (`wristrandom_pro`):** Unlock custom saved lists, random team splitter, visual spin wheel, local result history, and remove-after-pick mode—no subscriptions.
  > - **Ultra-Private Permissions:** Requests only watch vibration (`VIBRATE`)—works anywhere offline.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/ozywoDqb4bI` — PASS!).
- **Local Asset Checks:** `100` local assets; `6` PNGs under `play-store/screenshots/qa/wear-font-scale-1.5/` carry alpha (`alpha_count=6` — acceptable in `qa/`, verify all 8 live `en-US/wear/` listing PNGs have zero alpha, zero device frames, and zero marketing text).

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files invoke `ReviewManagerFactory` (only manual `PlayStoreListing.kt:11-12`). **Huge Opportunity:** WristRandom has **114 active devices**, **65% net retention** (`29` uninstalls vs `82` installs), and **NO rating average yet** (under Play's display threshold!). Adding a polite review prompt after 15 rolls/flips will quickly earn WristRandom its first 4.5★–5.0★ rating badge!
2. **Onboarding & Time-to-Value:** Instant standalone watch launch (`wear_standalone=true`), zero permissions to grant (`VIBRATE` is normal-level!), zero login — ~1 tap to first roll!
3. **Wear OS Surface Visibility:** Implements `WristRandomTileService` and `WristRandomComplicationService` (`UPDATE_PERIOD_SECONDS=0`), plus custom deep links (`wristrandom://`).
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`wristrandom_pro`), zero ads (`"In-app purchases"` only), `restorePurchases()` wired (`ProPaywallScreen.kt:55`, `ProEntitlementManager.kt:185,219`). Note: overlaps slightly on "Team Splitter" with sibling app `SquadTap` (`com.quinnfavo.squadtap`, 6 active) — clarify distinction or cross-promote!
5. **Retention & Re-engagement:** Tile + Complication + Saved Lists + History. Very strong organic stickiness (`65%` 30d net retention).
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) in `SettingsScreen.kt` — cross-promote `FidgetDrop Wear`, `SquadTap`, and `SimpleCounter` (board-game score tally!).
7. **Instrumentation:** Zero third-party analytics SDKs (ultra-clean Data Safety).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals / ANR Warning:**
  - Below Reporting API volume threshold (`{}`).
  - **ANR Alert:** Bulk `stats/crashes` (`2026-11-25`–`2026-12-18`) logged **0 crashes, 6 ANRs** on just 114 active devices! Inspect those 6 ANRs in *Play Console > Android vitals* immediately (check Billing connection initialization in `ProEntitlementManager.kt` object singleton or Wheel animation rendering on low-end Wear OS chips) before ANR rate breaches the **5% per-watch threshold**!
- **Battery & Wake Lock:** Zero `WakeLock`, zero `AlarmManager`, zero foreground service, `UPDATE_PERIOD_SECONDS=0` on complication — **model Wear OS battery citizen!**
- **2027 Readiness & Bloat:** `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables only `81.3 KB` (tiny, ultra-fast watch install!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; no `ratings_*_overview.csv` data (likely `<5` total ratings — verify exact count in *Play Console > Ratings and reviews*, `MISSING_FROM_MCP`). **Priority #1:** Cross the 5-rating display threshold via in-app review prompt!
- **KPI Baseline:** `114` active devices | `77` 30d installs | **18.33% conversion** (`311` visitors -> `57` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: Unrated / `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Wear OS dice roller, coin flip, spin wheel, random number & team picker. Tile.`).
  2. **Icon / Screenshot 1 test:** Colorful Spin Wheel + Die icon vs current icon (high visual pop on small watch store grids).
- **Custom Store Listings (2):**
  1. **Tabletop / Board Game Dice Roller** (`wear os dice roller`, `smartwatch d20 dice`).
  2. **Decision Wheel & Picker** (`spin wheel wear os`, `random name picker watch`) + add `hi-IN` & `zh-CN` localized Play listings!
- **Editorial / Featuring Path:** **Not yet eligible** until it reaches `4.0★+` (needs ratings first) and clears the 6 ANRs. High organic conversion (`18.3%`) + strong retention (`65%`) makes it a dark-horse Wear OS Utility winner once rated!
