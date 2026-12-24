# Marketing & Growth Audit — ThoughtFerry (`com.quazmoz.thoughtferry`)

**Portfolio Role:** #36 Active App & PKM / Obsidian / Markdown Quick-Capture Utility with Unshipped Wear Module (2 active, 25% conv on 4 visitors)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/ThoughtFerry`  
**Play Track State:** `production:completed` (`0.2.11`, code `13`) & `internal:completed` (`13`). **NO `wear:production` track yet** despite local `:wear` module! 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/thoughtferry` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`27/30` chars):** `ThoughtFerry: Quick Capture` — Clean `[Brand]: [Core Function]`, 27/30 utilization, policy-compliant (`"Markdown"` or `"Inbox"` captures huge PKM/Obsidian search volume!).
- **Short Description (`77/80` chars):** `Quick capture for notes and links: local inbox, Markdown files, Pro webhooks.` — Strong, specific, names **Markdown files** + **webhooks** directly!
- **Full Description (`2,046/4,000` chars):** Clear capture-first philosophy (*"Capture First, Organize Second"*, Local Inbox, Markdown via Storage Access Framework, HTTPS webhooks). **Missing upfront:** Explicit **Obsidian / Logseq / plain-text Markdown vault** compatibility angle, **Quick Settings Tile + Home Widget** mention, and transparent disclosure of **optional rewarded ads + one-time Pro (`thoughtferry_pro_lifetime`)** (needed to explain Play's `"Contains ads"` badge!).
- **Release Notes (`0.2.11`):** Localized in 8 locales, **mentions *"Syncing between phone and watch"* even though no Wear OS release is live on Play (`wear:production` absent, 0 Wear screenshots)!** Also `0.2.11` reads early beta.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Productivity**; tags: `Notes`, `Markdown`, `Quick Capture`, `Automation`.

### 2026 AI Discovery, Cannibalization & Parity Gaps
- **Website Parity Errors (`consultant/src/data/publicAppRegistry.ts`):**
  1. `price` says `'Free + one-time Pro'` — **OMITS optional rewarded ads** (`RewardedPro.kt` + RevenueCat `app2deeb7d55d` + AdMob + `AD_ID`)! Also `mra_profile.admob_app_id` is `null` — reconcile MRA profile!
  2. `videoUrl` is `null` despite Play having Shorts video `https://www.youtube.com/shorts/SfoaJzShkqQ`.
  3. `platformCategory` is `'android'` while `apps.yaml` says `android_wear` — align once `:wear` ships to `wear:production`!
- **Localization Gap (16 Code Locales vs 8 Play Listings):** **8 shipped languages** (`ar`, `zh-TW`, `hi`, `id`, `pt-PT`, `tr`, `vi`, `zh-CN`) lack Play listings!
- **Cannibalization vs `WristNote`:** `WristNote` (359 active) owns *"Voice Notes & Checklists on Wear OS"*. Differentiate **ThoughtFerry** sharply as the **Developer / Obsidian / Markdown Vault & Webhook Quick-Capture Inbox** (zero overlap with everyday checklist users!).

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars):** `ThoughtFerry: Markdown Capture` *(targets high-intent Obsidian / Logseq / plain-text PKM users instead of competing with `WristNote`!)*
- **Short Description Variant A (`79/80` chars):** `Fast Android quick capture to Markdown files, Obsidian vaults & HTTPS webhooks.`
- **Short Description Variant B (`78/80` chars):** `Capture notes & links fast—save locally, append Markdown or send to webhooks.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Capture ideas, links, and snippets in 2 seconds—then route them cleanly into local Markdown files (compatible with Obsidian, Logseq, or any synced folder) or custom HTTPS webhooks, with zero cloud account and zero subscription.**
  > - **Frictionless Entry Everywhere:** Capture from the **Home Screen Widget**, **Quick Settings Tile**, or Android's Share Sheet straight into a durable offline Local Inbox.
  > - **Plain-Text & Automation Ready:** Export to user-chosen Markdown folders via Android Storage Access Framework (free), or route to custom HTTPS webhooks via optional rewarded preview or one-time Pro (`thoughtferry_pro_lifetime`)—no banners, no subscriptions.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`6/8` — PASS), **Wear Screenshots: `0`** (add 4+ square Wear screenshots when publishing `:wear`!), Demo Video (`https://www.youtube.com/shorts/SfoaJzShkqQ` — PASS).
- **Local Asset Checks:** All 6 `en-US/phone/` screenshots AND all **3 April 2027 foldable screenshots** (`outer-10x16`, `inner-4x3`, `inner-1x1`) have `alpha=False` (**PASS**)! `branding/play-store-icon-512.png` (`218.5 KB`, `alpha=True` — 32-bit icon OK; test screenshots under `app/src/test/screenshots/` have alpha, fine for tests).

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero Kotlin files call `ReviewManagerFactory`! Prompt gently after 10 routed captures!
2. **Onboarding & Time-to-Value:** Has `Onboarding.kt`, Quick Settings Tile (`CaptureQuickSettingsTileService.kt:16`), Home Widget (`ThoughtFerryHomeWidget.kt:18`), and Share Sheet receiver (`ShareReceiverActivity.kt:37`) — best-in-class capture speed!
3. **Unshipped Wear OS Surface:** Local `:wear` module already implements `CaptureTileService` + `CaptureComplicationService` (`UPDATE_PERIOD_SECONDS=0`) — bump `wear/build.gradle.kts` `targetSdk` (`35 → 36`) and ship `wear:production` with 4+ Wear screenshots!
4. **Monetization & Store Labels:** Play Billing (`thoughtferry_pro_lifetime`) + RevenueCat (`app2deeb7d55d`) + AdMob Rewarded (`RewardedPro.kt:6-18`). Store labels: `"Contains ads"` + `"In-app purchases"`. Restore wired (`Billing.kt:703`).
5. **Viral / Cross-Promo Loops:** Has `InboxScreen.kt:635` (`ACTION_SEND`). Zero cross-promo link (`8067447984067693441`) — natural PKM/power-user cross-promo with **`WebHookDeck`**, **`FetchAhead`**, and **`WristNote`**!
6. **Instrumentation:** RevenueCat + AdMob SDKs; verify Data Safety (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero crashes/ANRs (**clean!**).
- **2027 Readiness & Bloat:** `:app` targets `36` (`isMinifyEnabled=true`, `isShrinkResources=true`), `:wear` targets **`35`** (raise to `36` before shipping!). 0 native libs, `0.0 KB` raster drawables (**ultra-lean!**). Audit `Billing.kt:357` & `CaptureExport.kt:108` (`while (true)` loops).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `2` active devices | `0` 30d installs | `25.0%` conversion (`4` visitors -> `1` acq) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Fast Android quick capture to Markdown files, Obsidian vaults & HTTPS webhooks.`).
  2. **Phone Screenshot 1 test:** Split visual *"2-Sec Widget Capture → Appended to Obsidian .md / Webhook"* vs generic capture box.
- **Custom Store Listings (2):**
  1. **Obsidian & Logseq Android Quick Capture** (`obsidian quick capture android`, `append markdown note android`) — huge active Reddit `r/ObsidianMD` community!
  2. **8 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `tr-TR`, `hi-IN`, `ar`, `id`, `vi`, `pt-PT`).
- **Editorial / Featuring Path:** Ship `1.0.0` + `:wear` track, rebrand around **Obsidian/Markdown Quick Capture**, and post a 30s demo on `r/ObsidianMD` & `r/selfhosted`!
