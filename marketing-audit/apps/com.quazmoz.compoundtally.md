# Marketing & Growth Audit — Compound Tally Tracker (`com.quazmoz.compoundtally`)

**Portfolio Role:** #17 Active App & Low-Conversion Wear OS Counter Overlapping `SimpleCounter` (34 active devices, **3.23% conv**, 0 ratings)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/CompoundTallyTracker`  
**Play Track State:** `wear:production:completed` (`1.1.3`, code `21`); newer `1.1.5` (`23`) on `wear:internal`, local repo already at `1.1.6` (`24`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/compound-tally-tracker` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`29/30` chars):** `Compound Tally: Multi Counter` — Clean 29/30 utilization, policy-compliant; `"Compound Tally"` is somewhat cryptic compared to `"4-Way"` / `"Multi Counter"`.
- **Short Description (`73/80` chars):** `Four tally counters on one Wear OS screen. Tap one and swipe up to count.` — Clear, concrete UX explanation!
- **Full Description (`1,207/4,000` chars):** Clean Free vs One-Time Premium (`ctt_unlock_full`) split, offline/no-account clarity. Thin at 30% of max length — misses specific multi-tally sub-intents (**knitting/crochet row + stitch + repeat counter, birding species tallies, traffic/crowd counting, inventory A/B/C/D bins, board-game 4-player scorekeeper**).
- **Release Notes (`1.1.3`):** **Only 1 locale (`en-US`)** despite 29 Play Store listings!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Counter`, `Tally`, `Multi Counter`, `Wear OS`.

### 2026 AI Discovery, Cannibalization & Parity Gaps
- **CRITICAL Localization Over-Promise (29 Play Locales vs 21 Code Locales):** **8 Play-advertised languages** (`cs-CZ`, `fi-FI`, `hu-HU`, `iw-IL`, `no-NO`, `ro`, `ru-RU`, `sk`, `th`) are NOT shipped in `res/values-*` and open into English!
- **Website Parity Bugs (`consultant/src/data/publicAppRegistry.ts`):**
  1. `hasComplication` is **`null`** on the website even though `TallyComplicationService` IS shipped and described on Play!
  2. `videoUrl` is **`null`** despite Play having Shorts video `https://youtube.com/shorts/9UzbKlSCZ8k`.
- **Low Conversion (`3.23%`) & Cannibalization:** `155` visitors -> only `5` acquisitions (`3.23%`) — **3.5× lower** than paid sibling `SimpleCounter` (`11.27%`)! Why? Users searching for a tally counter don't know what `"Compound Tally"` means, and seeing a 4-quadrant UI without clear real-world labels (e.g., *Knitting Rows / Stitches* or *4-Player Scores* or *Inventory A/B/C/D*) feels niche/confusing.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `Compound Tally: 4-Way Counter` *(instantly explains the 4-on-one-screen advantage over `SimpleCounter`!)*
- **Short Description Variant A (`79/80` chars):** `Track 4 tally counters at once on Wear OS—ideal for crafts, scores & inventory.`
- **Short Description Variant B (`78/80` chars):** `4-in-1 Wear OS multi counter: tap & swipe to count rows, crowds or 4 players.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Track up to four related counts side-by-side on a single Wear OS screen—without switching pages or pulling out your phone.** Built for knitting and crochet (rows, stitches, repeats), 4-player game scoring, inventory sorting, birding, and attendance counts.
  > - **Fast Wrist Ergonomics:** Tap any of the 4 counters and swipe the center control up/down with haptic feedback—plus a **Wear OS Tile** and **Watch Face Complication** for glanceable counts.
  > - **Free Forever Starter:** 1 group of 4 counters (up to 999 each), reset confirmation, 100% offline, no phone, no account, no ads.
  > - **One-Time Premium (`ctt_unlock_full`):** Unlock 4 separate groups (16 total counters), custom names/labels, and unlimited counts above 999—no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`7/8` — PASS), Demo Video (`https://youtube.com/shorts/9UzbKlSCZ8k` — PASS).
- **Local Asset Checks:** `play-store/icon.png` (`512x512`, `alpha=False`, `150.3 KB` — **PASS**). Zero alpha issues across all 128 local assets.
- **Creative Conversion Fix:** Make Wear Screenshot 1 show **4 concrete labeled counters** (e.g., *Rows: 14 | Stitches: 48 | Repeats: 3 | Sets: 2* or *P1 / P2 / P3 / P4*) instead of abstract `0 / 0 / 0 / 0` or `Counter 1–4` — immediately fixes the `3.23%` conversion leak!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files invoke `ReviewManagerFactory` (only manual `PlayStoreLauncher.kt`). Add a polite post-session review prompt to cross the 5-rating threshold!
2. **Onboarding & Time-to-Value:** Standalone (`wear_standalone=true`), `WalkthroughScreen.kt` + `GuideScreen.kt`, only requests `VIBRATE` (zero runtime permission friction!).
3. **Wear OS Surface Visibility:** `TallyTileService` + `TallyComplicationService` (`UPDATE_PERIOD_SECONDS=0`).
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`ctt_unlock_full`), zero ads (`"In-app purchases"` only), `restorePurchases` wired (`WearApp.kt:225`, `PurchaseRepository.kt:147`).
5. **Retention & Re-engagement:** Tile + Complication + 4-group persistence (`17` installs vs `12` uninstalls).
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) in `AboutDialog.kt` — cross-promote `SimpleCounter` (for single full-screen tap counting) and `CountCue`!
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); bulk crashes show **0 crashes, 1 ANR** (`2026-12-18`).
- **Battery & Wake Lock:** Zero `WakeLock`, zero `AlarmManager`, zero foreground service, `UPDATE_PERIOD_SECONDS=0`. Verify `AmbientUi.kt:43` (`while (true)`) pauses cleanly in ambient/inactive state.
- **2027 Readiness & Bloat:**
  - `targetSdk=36`, `isMinifyEnabled=true` — **MISSING `isShrinkResources=true`** in `app/build.gradle.kts`! Enable resource shrinking to trim APK size!
  - `app/src/main/res/drawable-nodpi/ic_brand_mark.png` (**169.5 KB** of `313.6 KB` total drawables = 54%) — convert to vector/WebP.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `34` active devices | `5` 30d installs | **3.23% conversion** (`155` visitors -> `5` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Wear Screenshot 1 test:** Populated real-world 4-counter labels (e.g. Knitting or Game Scores) vs default unlabeled counters — target lifting `3.23% → 10%+`.
  2. **Short Description test:** Current vs Variant A (`Track 4 tally counters at once on Wear OS—ideal for crafts, scores & inventory.`).
- **Custom Store Listings (2):**
  1. **Knitting & Crochet Row/Stitch Counter on Watch** (`wear os knitting row counter`, `crochet stitch counter watch`) — passionate niche willing to pay!
  2. **4-Player Score & Inventory Counter** (`wear os multi counter`, `4 player scorekeeper watch`). Reconcile the 8 unlocalized Play listings!
- **Editorial / Featuring Path:** Low priority vs `SimpleCounter`/`CountCue`; consider strategic consolidation or sharp niche positioning ("Knitting/Multi-Counter") rather than fighting `SimpleCounter` head-on.
