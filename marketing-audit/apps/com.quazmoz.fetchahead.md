# Marketing & Growth Audit — FetchAhead (`com.quazmoz.fetchahead`)

**Portfolio Role:** #35 Active App & Travel/Commute Offline-Pack Utility (2 active, **11.54% conv** on 26 visitors)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/FetchAhead`  
**Play Track State:** `production:completed` (`1.0.11`, code `16`) & `internal:completed` (`16`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/fetchahead` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`26/30` chars):** `FetchAhead: Offline Reader` — Clean `[Brand]: [Core Function]`, 26/30 utilization, policy-compliant (`"Read Later"` or `"Web & PDF"` could widen search capture!).
- **Short Description (`74/80` chars):** `Save web pages, PDFs and feeds in offline packs for travel, work and study` — Clear, specific, high-intent travel/commute framing!
- **Full Description (`2,466/4,000` chars):** Very clear feature breakdown (`OFFLINE PACKS`, `SAVE FROM OTHER APPS`, `SMART SCOPE` for docs trees/feeds, freshness badges). **Missing upfront:** Clear reassurance about **optional Rewarded Prep Pass vs one-time Lifetime Pro (`fetchahead_pro_lifetime`)** (needed because `RewardedPrepPassController.kt` + AdMob `ca-app-pub-1229681629360299~2737082159` + `AD_ID` triggers Play's `"Contains ads"` badge!), plus explicit **Pocket/Instapaper no-account offline alternative** positioning!
- **Release Notes (`1.0.11`):** **MISSING ON PRODUCTION!** Release notes exist on `internal` only (`play_release_notes` has no `production` entry!).
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Productivity** or **Books & Reference**; tags: `Read Later`, `Offline Reader`, `PDF`, `Travel`.

### 2026 AI Discovery & Parity Gaps
- **Website Parity Errors (`consultant/src/data/publicAppRegistry.ts`):**
  1. `price` says `'Free + one-time Pro'` — **OMITS optional rewarded access** (`RewardedPrepPassController.kt` + AdMob)!
  2. `videoUrl` is `null` despite Play having Shorts video `https://youtube.com/shorts/cMwRDnRegqU`.
- **Localization Gap (15 Code Locales vs 8 Play Listings):** Code ships **15 locales** (`ar`, `zh-TW`, `hi`, `in`, `tr`, `vi`, `zh-CN` shipped in code!), while Play lists only **8** — **7 shipped languages lack Play listings!**

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `FetchAhead: Offline Web & PDF` *(or keep `FetchAhead: Offline Reader`, `26/30` chars — test `"Read Later"` in Short Description first!)*
- **Short Description Variant A (`79/80` chars):** `Offline read-later packs for articles, docs, PDFs & RSS—flights & zero signal.`
- **Short Description Variant B (`78/80` chars):** `Save web pages, doc trees & PDFs offline before flights. No account, 1x Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Pack articles, technical docs, PDFs, and RSS feeds before a flight, subway commute, or off-grid trip—and read them cleanly offline with zero account, zero cloud sync lock-in, and zero banner ads.**
  > - **Offline Packs by Trip or Project:** Share links or files from any Android app into dedicated packs, read in clean Reader View or full offline snapshot, and see exact offline-ready status before boarding.
  > - **Smart Scope (Pro):** Capture a whole documentation tree, nearby pages, or feed collection in one bounded job—preview via optional rewarded Prep Pass or unlock permanently with one-time Lifetime Pro (`fetchahead_pro_lifetime`).

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS), **Tablet Screenshots on Play: `0`** (even though 4 tablet screenshots ALREADY exist locally!), Demo Video (`https://youtube.com/shorts/cMwRDnRegqU` — PASS).
- **CRITICAL LOCAL ASSET DEFECTS FLAGGED:**
  - **12 local listing screenshots have `alpha=True` (`alpha_count=12`)** — including `play-store/screenshots/en-US/phone/01-home.png..` AND all 4 `play-store/screenshots/en-US/tablet/tablet-01-packs.png..tablet-04-reader.png` (`2560×1600`)! Flatten all 12 to 24-bit RGB PNG before uploading to Play (especially to upload the 4 Tablet screenshots!).
  - **Good news:** All **3 April 2027 foldable screenshots** (`outer-10x16`, `inner-4x3`, `inner-1x1`) are already captured locally with `alpha=False` (**PASS**). `docs/release/screenshots/play-feature-graphic-1024x500.png` (`55.4 KB`) & `play-icon-512.png` (`6.0 KB`) **PASS** (note legacy `docs/release/screenshots/` path).

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app/src/main/java/com/quazmoz/fetchahead/review/PlayReviewClient.kt:16` (`ReviewManagerFactory.create`). Great!
2. **Onboarding & Time-to-Value:** Has `OnboardingPolicy.kt` + seamless `ShareIntake.kt:14` (`ACTION_SEND` / `ACTION_SEND_MULTIPLE` so users save straight from Chrome!).
3. **Monetization & Store Labels:** Play Billing (`fetchahead_pro_lifetime`) + AdMob Rewarded (`RewardedPrepPassController.kt` — uses newer Google Mobile Ads SDK `com.google.android.libraries.ads.mobile.sdk`, `ca-app-pub-1229681629360299~2737082159`). Store labels: `"Contains ads"` + `"In-app purchases"`. Restore wired (`PlayGateway.kt:42`).
4. **Retention & Re-engagement:** Travel/commute pack model is sticky once users make Chrome → Share → FetchAhead a habit (`2` uninstalls vs `4` installs).
5. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) in `SettingsRoute.kt` — natural travel/productivity cross-promo pair with **`JetLag`** (travel world clock!) and **`WristNote`**!
6. **Instrumentation:** AdMob SDK; verify Data Safety (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **MASSIVE APK BLOAT FLAGGED:** `app/src/main/res/drawable-nodpi/fetchahead_app_icon.png` is **`1,243.9 KB` (1.24 MB!)** — 100% of drawable weight! Compress/replace with vector/WebP immediately to shave >1.1 MB off download size!
- **Battery & Wake Lock:** `CaptureWorker.kt:53` uses WorkManager `FOREGROUND_SERVICE_DATA_SYNC` cleanly; audit `BoundedFetcher.kt:172,310` & `LocalReaderRepository.kt:49` (`while (true)` loops).
- **2027 Readiness:** `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `2` active devices | `4` 30d installs | **11.54% conversion** (`26` visitors -> `3` acq) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Offline read-later packs for articles, docs, PDFs & RSS—flights & zero signal.`).
  2. **Phone Screenshot 1 test:** "Airplane Mode Ready: Flight Pack (14 Articles + 2 PDFs Offline)" hero visual vs empty library.
- **Custom Store Listings (3):**
  1. **Pocket / Read-It-Later Offline Alternative** (`pocket alternative offline no account`, `save web pages offline android`) — HUGE active search wave after Pocket's 2025 shutdown!
  2. **Offline Developer Docs & Study Packs** (`save documentation website offline android`).
  3. **7 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `tr-TR`, `hi-IN`, `ar`, `id`, `vi`).
- **Editorial / Featuring Path:** **Hidden growth gem** (Pocket shutdown created massive demand for local-first read-later apps!). Flatten & upload the 4 Tablet + 3 Foldable screenshots, cut the 1.24 MB icon bloat, add production release notes, and launch on `r/AndroidApps` / Hacker News (`Show HN: Offline web & doc-tree reader without an account`)!
