# Marketing & Growth Audit — FidgetDrop Wear OS (`com.quazmoz.fidgetdrop.wear`)

**Portfolio Role:** #5 Active App & Urgent Rating-Recovery Case (229 active devices, **2.00★ CRISIS** vs Phone's 4.17★!)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/wearos-haptic-fidget-app`  
**Play Track State:** `wear:production:completed` (`2.11.1`, code `41`); newer `2.11.5` (code `45` with +3 fidgets & haptic/domino fixes) sitting on `wear:internal`! Country availability check via `wear:internal` unsupported; verify `wear:production` in Console. Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/fidgetdrop-wear-os` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`29/30` chars):** `FidgetDrop: Watch Fidget Toys` — Clean `[Brand]: [Core Function]`, 29/30 utilization, zero banned policy tokens.
- **Short Description (`76/80` chars):** `Satisfying haptic fidgets for Wear OS, with optional sound and quick access.` — Policy-clean, value-prop clear, could explicitly call out **crown/bezel + Tile + offline**.
- **Full Description (`1,282/4,000` chars):** **Very thin (only 32% of allowed length)** — misses rich semantic coverage for Ask Play (specific fidget mechanics, rotary crown/bezel haptic feel, ADHD/desk focus use cases, exact Wear OS Tile & Complication details, clear no-phone-needed / no-ads / no-subscription pitch). Also lists `"24 fidgets"` while `wear:internal` `2.11.5` already has **27 fidgets** (`+3` new Pro modes).
- **Release Notes (`2.11.1`):** Good user-facing summary, **but only 1 locale (`en-US`)** despite 8 Play listings.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Entertainment** or **Lifestyle**; tags: `Wear OS`, `Fidget`, `Sensory`, `Haptics`.

### 2026 AI Discovery & Localization / Website Parity
- **MASSIVE Localization Waste (24 Code Locales vs Only 8 Play Listings!):**
  - `wear/src/main/res/values-*` ships **24 locales** (`ar`, `fil`, `zh-Hant`, `hi`, `hu`, `in`, `ms`, `nl`, `pl`, `pt-PT`, `th`, `tr`, `uk`, `vi`, `zh-CN` + 8 currently listed!).
  - **16 already-translated code languages have ZERO Play Store localization!** That is free international organic discovery left completely on the table.
- **Website Parity:** `consultant.quinnfavo.com/apps/fidgetdrop-wear-os` matches platform, price, Tile/Complication flags, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/_QzCxakc9fk`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars — keep current):** `FidgetDrop: Watch Fidget Toys` (or `FidgetDrop: Wear OS Fidgets`, `27/30` chars).
- **Short Description Variant A (`79/80` chars):** `Haptic Wear OS fidgets with crown clicks, gyro toys, Tile & zero ads. Offline.`
- **Short Description Variant B (`78/80` chars):** `Tactile Wear OS watch fidgets: rotary crown, pop, dial & gyro. 7 free, 1x Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Turn your Wear OS watch and rotating crown into a discreet, satisfying haptic fidget toolkit—no phone, no account, no ads, and no subscription.** FidgetDrop uses tailored vibration patterns, motion sensors, and rotary input to deliver distinct tactile feedback right on your wrist.
  > - **Start Free (7 Modes):** Haptic Tap, Bubble Pop, Magnetic Slider, Gyro Sand, Rotary Ratchet, Toggle Trio, and Pebble Tower—plus favorites, launch shortcuts, calibration, Discreet Mode, **Wear OS Tile**, and **Watch Face Complication** included free.
  > - **One-Time Wear Pro:** Unlock the full mechanical and motion collection (Gear Train, Pen Clicker, Combination Dial, Gyro Marble, Pendulum, Ripple Pool, and more) with a single lifetime purchase.
  > - **Hardware-Honest & Standalone:** Works completely offline on Wear OS 3+ watches; haptic strength, sound, and tilt sensors adapt to your watch hardware.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/_QzCxakc9fk` — PASS).
- **Local Asset Checks:**
  - `play-store/feature-graphic-1024x500.png`: `1024x500`, 24-bit RGB PNG, `alpha=False`, `494.2 KB` (**PASS**).
  - All `93` local store assets have `alpha=False` (**PASS** on Wear OS non-transparency policy!).
  - **Policy Verification Needed:** Visually confirm all 8 live `wearScreenshots` have **no watch bezels/device frames** and **no overlaid marketing text**, and that 1 frame clearly showcases the **Wear OS Tile** or **Complication**.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `wear/build.gradle.kts` includes the `review` dependency, yet **zero `.kt` files invoke `ReviewManagerFactory`!** Meanwhile, `FidgetDrop Wear` is stuck at **2.00★** (likely just 1–3 early angry reviews!). Adding a rate-limited in-app rating trigger (or gentle Settings "Rate on Watch" CTA after 10+ completed fidget sessions) is the single highest-ROI lever to rescue the listing from 2.00★!
2. **Onboarding & Time-to-Value:** Wrist-first standalone (`wear_standalone=true`), has `FirstUseHintScreen.kt` and `LaunchPreferenceScreen.kt` (lets users boot directly into their favorite fidget!). Very strong wrist-first UX.
3. **Wear OS Surface Visibility:** Implements `FidgetTileService` (`tile/FidgetTileService.kt:27`) and `FidgetComplicationService` (`complication/FidgetComplicationService.kt:25`, `UPDATE_PERIOD_SECONDS=0`). Mentioned late in current description — promote to top bullets!
4. **Monetization & Store Labels:** Play Billing one-time product (`fidgetdrop_wear_pro_lifetime`), **no AdMob / no ads** (`"In-app purchases"` only). `restorePurchases()` wired (`WearApp.kt:236`, `BillingClientManager.kt:125,209,325`). **Important Brand Friction Check:** Users who bought Pro on Phone FidgetDrop (`com.quazmoz.fidgetdrop`) may expect it to unlock Wear FidgetDrop (`com.quazmoz.fidgetdrop.wear`) because both share the name `"FidgetDrop"`! Because they are **separate package IDs**, Play Billing cannot share entitlements across them — **state explicitly in the Play listing** *"Standalone Wear OS edition (separate purchase from the Android phone app)"* to prevent 1★ `"I already paid for Pro!"` reviews!
5. **Retention & Re-engagement:** `FavoritesScreen.kt`, `LaunchPreferenceScreen.kt`, Wear Tile, Complication — strong 30-day retention (`73` uninstalls vs `176` installs = **59% net retention**, MUCH higher than phone!).
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`PlayStoreListingLauncher.kt:20` only opens self). Add a lightweight `"More Watch Apps by Quazmoz"` info card or QR/link handoff to phone (`dev?id=8067447984067693441`) in `SettingsScreen.kt` (pointing to `WristRandom`, `CountCue`, `WristPet`).
7. **Instrumentation:** Zero third-party analytics SDKs (note: regex hit `Amplitude` in `WearHapticManager.kt:36` refers to vibration amplitude, not Amplitude Analytics).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API volume threshold (`{}`); bulk crashes (`2026-08-01`–`2026-12-06`) show **0 crashes, 2 ANRs** — stable!
- **Battery & Wake Lock Risks:**
  - `KeepScreenAwake.kt` — verify `FLAG_KEEP_SCREEN_ON` clears strictly on `onPause`/`onStop` (never leaks screen-on state).
  - `GyroMarbleScreen.kt:90` & `GyroSandScreen.kt:107` use `while (isActive)` loops alongside gyroscope sensors — verify sensor listeners unregister immediately when screen exits or dims!
  - `BillingClientManager.kt:142` has a `while (true)` loop — audit that it has bounded backoff/cancellation so it cannot spin on offline watches!
  - `FidgetComplicationService` uses `UPDATE_PERIOD_SECONDS=0` (clean!).
- **2027 Readiness & Bloat:**
  - `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`. Native libs: `0`.
  - **Binary Bloat Flagged:** `wear/src/main/res/drawable-nodpi/fidgetdrop_icon.png` (**345.4 KB** out of `375.3 KB` total drawables = **92% of all watch drawable weight!**). Convert to WebP or vector/smaller asset — watch downloads over Bluetooth/Wi-Fi are extra sensitive to APK size!

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; historical reviews & `N` `MISSING_FROM_MCP`. **URGENT:** Inspect every review causing **2.00★** in *Play Console > Ratings and reviews* — check specifically for `"paid on phone, locked on watch"` or weak-haptic-motor complaints, reply transparently, and promote `v2.11.5` from `wear:internal` to `wear:production` once verified!
- **KPI Baseline:** `229` active devices | `149` 30d installs | **29.92% conversion** (`361` visitors -> `108` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **2.00★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Haptic Wear OS fidgets with crown clicks, gyro toys, Tile & zero ads. Offline.`).
  2. **Feature Graphic / Wear Screenshot 1 test:** Rotary Ratchet / Mechanical Gear hero frame vs Bubble Pop hero frame.
- **Custom Store Listings (2):**
  1. **Galaxy Watch Bezel / Pixel Watch Crown Fidget** (`galaxy watch fidget`, `pixel watch crown clicks`).
  2. **16 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `nl-NL`, `pl-PL`, `tr-TR`, `hi-IN`, `ar`, `id`, `uk`, `vi`, `th`, `hu-HU`, `ms`, `fil`, `pt-PT`) — publish localized Play listings matching shipped strings!
- **Editorial / Featuring Path:** **Blocked by 2.00★ rating.** Rescue rating to `4.2★+` first (very achievable given low `N` and strong 59% retention!).
