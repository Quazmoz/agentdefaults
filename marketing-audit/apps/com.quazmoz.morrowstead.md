# Marketing & Growth Audit — Morrowstead (`com.quazmoz.morrowstead`)

**Portfolio Role:** #33 Active App & **High-Upside Visual 3D Habit Tracker (Under-Marketed Launch!)** (4 active, 9.09% conv, built-in viral postcard sharing!)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/Morrowstead`  
**Play Track State:** `production` (`1.0.0`, code `54`) & `wear:production` (`1.0.0-wear`, code `53`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/morrowstead` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`29/30` chars):** `Morrowstead: 3D Habit Tracker` — Strong 29/30 utilization, clean `[Brand]: [Core Function]`, distinctive `"3D"` differentiator, policy-compliant!
- **Short Description (`80/80` chars):** `Build lasting habits while your real-world progress grows a persistent 3D world.` — Full 80/80 utilization, evocative value prop, policy-safe!
- **Full Description (`3,204/4,000` chars):** **Best-written product copy in the portfolio!** Crisp anti-chore positioning (*"There are no resource-farming loops or city-management chores. Your real life is the progression system"* + *"Miss a day without losing the progress you already earned"*). **Add upfront:** Explicit **5 free active habits + one-time Pro (`morrowstead_pro`) / zero subscription / zero ads / Phone + Widget + Wear OS** summary for Ask Play!
- **Release Notes (`1.0.0`):** Excellent user-facing bullets (widget, livelier 3D town, postcard sharing, Pro pricing) — **but only 1 locale (`en-US`)** despite 8 Play listings!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Productivity** or **Health & Fitness**; tags: `Habit Tracker`, `Self Care`, `3D`, `Wear OS`.

### 2026 AI Discovery & CRITICAL Website / Localization Gaps
- **CRITICAL Website Parity Failures (`consultant/src/data/publicAppRegistry.ts`):**
  - `price`, `purchaseModel`, AND `videoUrl` are ALL **`null`/blank** on `consultant.quinnfavo.com/apps/morrowstead`, contradicting Play's `morrowstead_pro` one-time purchase and Shorts video `https://youtube.com/shorts/FEptEmvoxi8`!
- **MASSIVE Localization Gap (20 Code Locales vs Only 8 Play Listings):** Code ships **20 locales** (`ar`, `zh-TW`, `hi`, `in`, `ms`, `nl`, `pl`, `pt-PT`, `th`, `tr`, `vi`, `zh-CN` + 8 listed) — **12 shipped languages lack Play listings!**
- **Portfolio Positioning vs `WristPet`:** Keep `Morrowstead` positioned as the **adult, cozy architectural 3D settlement builder (no guilt, no streak death)** vs `WristPet`'s lightweight 2D pocket companion!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars — keep current):** `Morrowstead: 3D Habit Tracker`
- **Short Description Variant A (`79/80` chars):** `Grow a living 3D town from real daily habits—Android widget & Wear OS. No subs.`
- **Short Description Variant B (`78/80` chars):** `No-guilt 3D habit tracker: your routines build a peaceful settlement. 1x Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Turn real-world habits into a peaceful, persistent 3D settlement that never punishes you for missing a day—across Android phones, home-screen widgets, and Wear OS watches, with zero ads, zero accounts, and zero subscriptions.**
  > - **Real Progress, Not Game Chores:** No resource grinding or streak resets—reading, fitness, sleep, and creative routines permanently grow buildings, landmarks, and wildlife in your 3D town.
  > - **Check Off Anywhere:** Log habits from Android, the **Today Home Screen Widget**, reminders, **Wear OS Tile**, or **Watch Face Complication**—and share 3D Town Postcards with friends.
  > - **Fair One-Time Pro (`morrowstead_pro`):** Track up to 5 active habits free offline forever; optional lifetime Pro unlocks unlimited active habits.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`5/8` — PASS; add 3 more showing **3D town evolution Day 1 → Day 30**, **Home Widget**, and **Town Postcard share**!), Wear Screenshots (`4/8` — PASS), Demo Video (`https://youtube.com/shorts/FEptEmvoxi8` — PASS!).
- **Local Asset Excellence:** All `55` local assets have `alpha=False`, **AND all 3 April 2027 foldable screenshots (`outer-10x16`, `inner-4x3`, `inner-1x1`) are already captured locally!**

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app/src/main/kotlin/com/quazmoz/morrowstead/ReviewPrompt.kt:27` (`ReviewManagerFactory.create(activity)`). Awesome!
2. **Onboarding & Time-to-Value:** Has `Onboarding.kt`, faster cold start in `1.0.0`, zero account wall.
3. **Wear OS & Phone Surfaces:** **Complete modern stack** — Phone Home Widget (`TodayWidget.kt:26`), `MorrowsteadTileService`, `MorrowsteadComplicationService`!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`morrowstead_pro`), **zero ads** (`"In-app purchases"` only), `queryPurchasesAsync` restore (`ProBilling.kt:260`). **Generous 5-free-habits tier** builds trust before asking for Pro!
5. **Retention & Re-engagement:** Home Widget (`TodayWidget.kt:114` uses battery-safe `AlarmManager.setWindow` for midnight rollover!), Habit Reminders (`HabitReminders.kt`), permanent 3D town growth.
6. **BEST VIRAL LOOP IN THE PORTFOLIO (`TownPostcard.kt:38-54`):** Already generates a shareable **3D Town Postcard image + Play Store URL (`id=com.quazmoz.morrowstead`)** via `ACTION_SEND`!! Make sure the Postcard Share button is celebrated prominently whenever a new landmark/building unlocks! Missing only `"More by Quazmoz"` (`8067447984067693441`) in Settings.
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **Battery, Memory & 2027 Readiness Watch:**
  - Uses **SceneView 3D renderer** (`renderer/sceneview`) with `while (true)` loops at `SceneViewWorldSurface.kt:773,1007` — verify render loop pauses cleanly on `onPause`/`onStop` AND check **P90 memory & GPU footprint** in Play Console Vitals ahead of the **Feb 15, 2027** memory thresholds!
  - **`wear/build.gradle.kts` still targets `targetSdk=35`** while phone targets `36` — align `:wear` to `targetSdk=36`!
  - `MorrowsteadComplicationService` uses `UPDATE_PERIOD_SECONDS=1800` (prefer `0` + event-driven updates on habit check-off).
  - `isMinifyEnabled=true`, `isShrinkResources=true`, 0 local `.so` (verify SceneView/Filament transitive `.so` libraries are **16 KB page-size compliant** for Wear/Android 15+!). Drawables: `0.0 KB` raster bloat.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `4` active devices | `6` 30d installs | `9.09%` conversion (`66` visitors -> `6` acq) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Phone Screenshot 1 test:** Lush isometric 3D town before/after evolution ("Day 1 → Day 30 Built by Your Real Habits") vs standard UI frame.
  2. **Short Description test:** Current vs Variant A (`Grow a living 3D town from real daily habits—Android widget & Wear OS. No subs.`).
- **Custom Store Listings (3):**
  1. **Cozy / No-Guilt ADHD Habit Builder** (`cozy habit tracker no subscription`, `3d habit town app`).
  2. **Wear OS Gamified Routine Tracker** (`wear os habit tracker tile widget`).
  3. **12 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `nl-NL`, `pl-PL`, `tr-TR`, `hi-IN`, `ar`, `id`, `vi`, `th`, `ms`, `pt-PT`).
- **Editorial / Featuring Path:** **TOP STRATEGIC BET FOR NEW-LAUNCH FEATURING & APPS INNOVATION CORNER!** (`1.0.0` fresh launch `<4` months old — once it hits `3.0★+` for new-launch featuring or `4.0★+` for Apps Innovation Corner, its 3D SceneView world + Foldables + Wear OS + Widget + Zero Subscriptions is a textbook Google Play editorial showcase! Pair with Reddit `r/AndroidApps` & YouTube Shorts timelapse!)
