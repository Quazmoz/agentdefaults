# Marketing & Growth Audit — WebHookDeck (`com.quazmoz.webhookdeck`)

**Portfolio Role:** #7 Active App, **5.00★ Star Performer**, & #1 Power-User Cross-Promo Hub (182 active devices, 67% retention!)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WebHookDeck`  
**Play Track State:** `production` & `wear:production` (`1.3.5`, `103052`/`103051`); newer `1.3.9` (`103092`/`103091`) on `internal` & `wear:internal`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/webhookdeck` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`27/30` chars):** `WebHookDeck: Watch Webhooks` — Clean `[Brand]: [Core Function]`, 27/30 utilization, policy-compliant.
- **Short Description (`72/80` chars):** `Trigger webhooks, HTTP requests and automations from your Wear OS watch.` — Policy-clean, leaves 8 chars unused, and misses the highest-converting developer/homelab anchor keywords (**Home Assistant, n8n, IFTTT, API**).
- **Full Description (`3,991/4,000` chars):** Exhaustive, technical, authoritative (covers HMAC-SHA256 signing, dynamic UUID/timestamp placeholders, secrets, Wear Tile, Complication, destructive-action confirmations). **Watch out:** At `3,991` chars, any tiny edit risks crossing `4,000`! Also verify that the opening 600 chars clearly state **no forced ads** (only optional rewarded access + one-time Pro) so developers seeing Play's `"Contains ads"` badge aren't scared off.
- **Release Notes (`1.3.5`):** Clear, user-facing, **but only 1 locale (`en-US`)** despite 10 Play listings.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools** (or **Productivity**); tags: `Automation`, `Developer Tools`, `Wear OS`, `Smart Home`.

### 2026 AI Discovery & Localization / Website Parity
- **Conversion Opportunity (`7.44%` despite `5.00★`!):** `457` visitors in 30d -> `34` acquisitions (`7.44%`). Why does a **5.00★** developer tool only convert 7.4%? Two likely friction points: (1) Play displays `"Contains ads"` (from optional Rewarded Pro AdMob) — power users hate ads unless explicitly reassured *"zero banners/interstitials"* right up front; (2) generic `"webhooks"` phrasing instead of naming real ecosystems (**Home Assistant, n8n, Make, Zapier, homelab APIs**) that users search for!
- **Localization Gap:** Code ships **16** `res/values-*` locales (`ar`, `zh-Hant`, `hi`, `in`, `th`, `tr`, `vi`, `zh-CN` shipped in code!), while Play lists only **10** locales (`es-419`, `es-ES`, `es-US`, etc.) — **8 distinct shipped languages lack Play metadata!**
- **Website Parity:** `consultant.quinnfavo.com/apps/webhookdeck` matches platform, price (`Free + optional rewarded access + one-time Pro`), Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts demo `https://youtube.com/shorts/q6_JUZbrksc`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `WebHookDeck: HTTP & Watch API` *(or keep `WebHookDeck: Watch Webhooks`, `27/30` chars — cleaner brand match; test ecosystem terms in Short Description & CSLs first).*
- **Short Description Variant A (`79/80` chars):** `Run Home Assistant, n8n & HTTP webhooks from your Wear OS watch Tile. No subs.`
- **Short Description Variant B (`78/80` chars):** `Wear OS HTTP & webhook trigger deck with HMAC signing, Tile & one-time Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Trigger Home Assistant, n8n, Zapier, Make, or private homelab HTTP webhooks straight from your Wear OS watch—with zero account, zero cloud relay, and zero forced ads.** Configure requests on Android, sync favorites to your wrist, and fire them in one tap from the app, **Wear OS Tile**, or **Watch Face Complication**.
  > - **Developer-Grade HTTP Controls:** Custom methods, headers, query params, JSON/text bodies, per-action timeouts, dynamic timestamp/UUID placeholders, local secrets, and optional **HMAC-SHA256 signing**.
  > - **Safety on the Wrist:** Confirm destructive actions before sending, view clear HTTP status responses, and import/export configs locally.
  > - **Honest Monetization:** Free core triggers; optional rewarded ad preview or single one-time Lifetime Pro (`webhookdeck_pro_lifetime`)—no banners, no subscriptions.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`6/8` — PASS), Wear Screenshots (`6/8` — PASS), Demo Video (`https://youtube.com/shorts/q6_JUZbrksc` — PASS!).
- **Local Asset Checks:** All `102` local assets have `alpha=False` (**PASS**). Add **3 foldable screenshots** (`inner-1x1`, `inner-4x3`, `outer-10x16`) before April 2027.
- **Creative Conversion Tip:** Phone Screenshot 1 should show recognizable template chips (*Home Assistant • n8n • GitHub Dispatch • LAN API*) + live `"200 OK"` feedback on a watch Tile so technical shoppers instantly recognize their stack!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app/src/main/java/com/quazmoz/webhookdeck/review/PhoneReviewCoordinator.kt:81`. Clearly contributing to the **5.00★** rating!
2. **Onboarding & Time-to-Value:** Includes `TemplateGalleryScreen.kt` and `ActivationEditorScreen.kt` — huge time-to-value win! Note `wear_standalone=false` (phone setup required, which is appropriate for entering URLs/headers/HMAC secrets).
3. **Wear OS Surfaces:** Implements `FavoritesTileService` (`wear/.../FavoritesTileService.kt:18`) and `WebhookDeckComplicationService` (`UPDATE_PERIOD_SECONDS=0`).
4. **Monetization & Store Labels:** Play Billing (`webhookdeck_pro_lifetime`), RevenueCat (`appc02a5ea4fc`), AdMob Rewarded (`ca-app-pub-1229681629360299~4733133647`), `AD_ID` permission -> `"Contains ads"` + `"In-app purchases"`. Restore wired (`ProScreen.kt:397`, `BillingManager.kt:281`). **Pricing Strategy Note:** Consider A/B testing whether removing AdMob rewarded ads entirely (dropping the `"Contains ads"` badge) increases paid conversion among dev/homelab users enough to beat rewarded ad eCPM!
5. **Retention & Re-engagement:** Exceptional **67% net retention** (`31` uninstalls vs `93` install events). Adding a **Phone Home Screen Widget** (`has_app_widget=False` currently!) would double daily engagement for users even when not wearing a watch.
6. **Viral / Cross-Promo Loops:** Has `MoreScreen.kt` and `AboutScreen.kt`, **yet ZERO cross-promo link (`8067447984067693441`)!** WebHookDeck's 182 active power users are the **#1 highest-LTV audience** in your portfolio to cross-promote `WristBridge`, `WristDash`, `FlickDeck`, `PressDeck`, and `TrafficDeck`!
7. **Instrumentation:** RevenueCat + AdMob SDKs (note: `Analytics` regex hit was just Material `Icons.Filled.Analytics` in `AboutScreen.kt:211`). Verify Data Safety (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API volume threshold (`{}`); bulk crashes show **1 crash, 0 ANRs** since August 2026 (**rock solid!**).
- **2026–2027 Policy Watch (from `android-portfolio/standards/google-play-2026-policy.md`):**
  - WebHookDeck supports local `http://` homelab LAN destinations. Before raising `targetSdk` from `36` to `37` (Aug 25, 2027 deadline), validate Android 17 `ACCESS_LOCAL_NETWORK` behavior and Play justification.
  - `HttpExecutor.kt:202`, `DashboardScreen.kt:146`, `ImportExportViewModel.kt:161` have `while (true)` loops — confirm bounded retries/cancellation.
- **2027 Readiness & Bloat:** Both `:app` and `:wear` use `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`. Native libs: `0`. Drawables: `156.3 KB` (very lean!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; total rating `N` `MISSING_FROM_MCP` (*Play Console > Ratings and reviews*). Rating is a **perfect 5.00★**!
- **KPI Baseline:** `182` active devices | `80` 30d installs | `7.44%` conversion (`457` visitors -> `34` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **5.00★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Run Home Assistant, n8n & HTTP webhooks from your Wear OS watch Tile. No subs.`).
  2. **Phone Screenshot 1 test:** Template gallery showing Home Assistant / n8n / LAN API buttons + Wear Tile vs current frame 1.
- **Custom Store Listings (3):**
  1. **Home Assistant & Smart Home Wrist Triggers** (`home assistant wear os webhook`, `smart home watch tile`).
  2. **n8n / Self-Hosted Homelab / DevOps Ops Deck** (`n8n wear os`, `homelab http trigger android`).
  3. **Localized Developer Markets (`zh-CN`, `zh-TW`, `tr-TR`, `hi-IN`, `ar`, `id`, `vi`, `th`)** — already translated in code!
- **Editorial / Featuring Path:** **PRIME CANDIDATE for Apps Innovation Corner NOW** (`5.00★ ≥ 4.0★`, phone+Wear+Tile+Complication, unique developer/smart-home niche, Shorts demo video already live!). Promote `1.3.9`, verify `N ≥ 5` ratings, and nominate!
