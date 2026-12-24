# Marketing & Growth Audit — WristConvert (`com.quazmoz.wristconvert`)

**Portfolio Role:** #23 Active App & High-Retention Zero-Permission Wear Utility (17 active, 12.31% conv, **69% net retention!**)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristConvert`  
**Play Track State:** `wear:production:completed` (`1.1.0`, code `14`) & `wear:internal:completed` (`14`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristconvert` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `WristConvert: Unit Converter` — Clean `[Brand]: [Core Function]`, 28/30 utilization, policy-compliant.
- **Short Description (`78/80` chars):** `Offline Wear OS unit converter for temperature, length, mass, volume and more.` — Strong 78/80 copy naming top conversion categories + offline Wear OS!
- **Full Description (`2,167/4,000` chars):** Clear, structured (`FAST CONVERSIONS ON YOUR WATCH`, `FAVOURITES AND RECENTS`, `TILE AND WATCH-FACE COMPLICATION`, `81 UNITS ACROSS 11 CATEGORIES`), UK/US spelling mix (`"FAVOURITES"` on `en-US` listing — standardize to `"FAVORITES"` for `en-US`!). **Missing upfront:** Explicit **Free vs one-time Pro (`wristconvert_pro`)** boundary and zero-permission / zero-ads pitch!
- **Release Notes (`1.1.0`):** Localized in 9 of 29 Play locales (20 locales get English fallback).
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Unit Converter`, `Calculator`, `Travel`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **CRITICAL Localization Over-Promise (29 Play Locales vs 20 Code Locales):** **9 Play-advertised languages** (`cs-CZ`, `da-DK`, `id`, `iw-IL`, `no-NO`, `ro`, `ru-RU`, `sk`, `sv-SE`, `th`, `uk`, `vi` — exact gap of ~10!) are NOT shipped in `res/values-*` and open into English! (Also recall `play-store-screenshots.md` documented an earlier `pl-PL` rendered-English screenshot regression — verify rendered localized screenshots before uploading.)
- **Website Parity:** `consultant.quinnfavo.com/apps/wristconvert` matches platform, price, Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/mqKfJfPwUTs?feature=share` (strip `?feature=share` on Play too!).

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`28/30` chars — keep current):** `WristConvert: Unit Converter`
- **Short Description Variant A (`79/80` chars):** `81-unit offline Wear OS converter: °C/°F, km/mi, kg/lb, cups & Tile. No ads.`
- **Short Description Variant B (`78/80` chars):** `Standalone Wear OS unit converter with rotary dial, favorites Tile & 81 units.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Convert °C to °F, kg to lb, km to miles, cooking volumes, pressure, speed, and 81 units across 11 categories right on your Wear OS watch—100% offline with zero permissions, zero ads, and zero phone companion needed.**
  > - **Built for Fast Wrist Input:** Enter numbers on the watch keypad or spin the rotating crown/bezel, swap units in one tap, and pin your top 3 favorites to the **Wear OS Tile** or **Watch Face Complication**.
  > - **Zero Permissions, Zero Subscriptions:** Requests zero Android permissions and needs no account. Free core converter + optional one-time Pro (`wristconvert_pro`) for expanded categories and favorites.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/mqKfJfPwUTs?feature=share` — PASS).
- **Local Asset Checks:** Zero alpha issues across all `77` local assets (**PASS**). Verify localized Wear screenshots pass `scripts/audit_localized_wear_screenshots.py` so non-English listings render real target-language UI.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files invoke `ReviewManagerFactory` (only manual `PlayStoreLauncher.kt`). With **69% net retention** (`4` uninstalls vs `13` installs!), adding a polite review prompt after 10 conversions will build a 4.8★–5.0★ rating fast!
2. **Onboarding & Time-to-Value:** Instant zero-permission launch (`permissions=[]`!), standalone (`wear_standalone=true`), ~1 tap to convert.
3. **Wear OS Surface Visibility:** `WristConvertTileService` (up to 3 favorites!) + `WristConvertComplicationService` (`UPDATE_PERIOD_SECONDS=0`).
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`wristconvert_pro`), zero ads (`"In-app purchases"` only), `restorePurchases()` wired (`PaywallScreen.kt:36`, `BillingManager.kt:223`).
5. **Retention & Re-engagement:** Exceptional **69% net retention** — Tile + favorites memory (`1.1.0`) makes it genuinely sticky!
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) in `SettingsScreen.kt` — natural travel/utility cross-promo pair with **`JetLag`** (world clock + weather!) and **`BaroGuard`**!
7. **Instrumentation:** Zero analytics, zero permissions.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **Battery & Wake Lock:** Zero permissions, zero `WakeLock`, zero `AlarmManager`, `UPDATE_PERIOD_SECONDS=0` — **zero battery risk.**
- **2027 Readiness & Bloat:**
  - `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs.
  - **Drawable Bloat:** `app/src/main/res/drawable-nodpi/wristconvert_icon.png` is **`226.9 KB`** out of `250.9 KB` total drawables (**90% of all drawable bytes!**) — convert to WebP/vector to shrink watch APK!

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `17` active devices | `12` 30d installs | **12.31% conversion** (`65` visitors -> `8` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`81-unit offline Wear OS converter: °C/°F, km/mi, kg/lb, cups & Tile. No ads.`) — concrete symbols (`°C/°F`, `km/mi`, `kg/lb`) pop visually in search!
  2. **Wear Screenshot 1 test:** `"72°F ↔ 22.2°C"` large high-contrast conversion card vs category list.
- **Custom Store Listings (2):**
  1. **Travel & Metric/Imperial Converter** (`wear os celsius fahrenheit`, `watch km to miles converter`).
  2. **Cooking & Kitchen Measurement Converter** (`wear os cooking unit converter`, `cups to ml watch`) — reconcile the ~9 unlocalized Play listings!
- **Editorial / Featuring Path:** Reconcile Play locales, wire `ReviewManager` to hit `≥5` ratings (`4.5★+`), and cross-promote from `JetLag` + `CountCue`!
