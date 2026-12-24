# Marketing & Growth Audit — PlanetWright (`com.quazmoz.planetwright`)

**Portfolio Role:** #46 App & **Pre-Launch Godot 4.7.2 Scientific 3D Planetary Simulator** (Milestone 1 in progress; NOT yet in Play Console or MRA)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/PlanetWright` (registered in `android-portfolio/registry/apps.yaml`, **NOT** in MRA profiles yet)  
**Play Track State:** **NOT FOUND (404)** in Google Play Developer API (`export_presets.cfg`: `version/code=1`, `version/name="0.1.0-dev"`, `package/unique_name="com.quazmoz.planetwright"`).  
**Website:** `https://consultant.quinnfavo.com/apps/planetwright` (`status: development`, `price: null`, `accountRequired: null`, `playUrl: null`)

---

## Pillar A — Pre-Launch Positioning, Metadata & 2026 AI Discovery

### Product Positioning Strength (`README.md`)
- PlanetWright has a **crystal-clear, rare, anti-slop positioning**: a **mobile-first 3D planetary & stellar-system scientific simulator** built in **Godot 4.7.2**, explicitly **NOT a game** (zero XP, zero currencies, zero daily-reward dark patterns, offline-first, deterministic physics/orbital/partial-pressure atmosphere models).
- **2026 Ask Play Advantage:** Mobile Play Store search for `"planet simulator"` and `"terraforming simulator"` is flooded with ad-heavy idle clicker games (`Solar Smash` clones). Positioning PlanetWright explicitly as an **"Offline, Ad-Free Scientific Planet & Atmosphere Lab — No Currencies, No Grind"** will stand out sharply to Gemini/Ask Play and high-LTV science/worldbuilding users!

### Pre-Launch Copy Proposal (For First Play Listing)
- **Title (`30/30` chars):** `PlanetWright: Planet Simulator` *(clean `[Brand]: [Core Function]`, 30/30 chars, policy-compliant!)*
- **Short Description Variant A (`79/80` chars):** `3D scientific planet & atmosphere simulator—test gravity, orbits & terraforming`
- **Short Description Variant B (`78/80` chars):** `Build plausible 3D planets & orbits offline. Real physics, zero ads or grind.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Design, modify, and observe scientifically plausible 3D planets and orbits right on Android—built as a serious creative simulator, not an idle clicker game.** Zero accounts, zero ads, zero energy timers, and zero artificial grind.
  > - **Real Simplified Physical Models:** Adjust planetary mass, radius, elliptical orbits, stellar flux, and per-species atmospheric partial pressures—and see deterministic gravity, density, and atmosphere readouts update live.
  > - **Offline Lab & Persistent World Library:** Save versioned snapshots of your worlds, compare physical regimes, and see honest model-validity warnings when parameters enter extreme territory.
  > - **Category Target:** Publish under **Education** or **Tools / Simulation** (avoid Casual/Idle Games where ad-monetized clickers dominate CPI/CTR expectations!).

---

## Pillar B — Pre-Launch Visual Assets & Creative Plan

- **Current Assets:** `0` Play assets yet (`export_presets.cfg` only).
- **Launch Asset Spec Checklist:**
  - **App Icon (`512×512`):** High-contrast lit terrestrial/exoplanet sphere with thin atmospheric limb glow on deep space — zero text, zero badges!
  - **Phone (`6–8` at `1080px+`), Tablet (`4` at `2560×1600`), & Foldable (`3`: `outer-10x16`, `inner-4x3`, `inner-1x1`) Screenshots:** Show (1) 3D planet viewport with crisp gravity/pressure HUD, (2) Partial-pressure atmosphere slider live-shifting sky/cloud coloration, (3) Elliptical orbit & stellar flux view, (4) Persistent World Library comparison.
  - **30–45s YouTube Shorts / Launch Trailer:** Real-time screen capture of terraforming a barren Mars-like rocky body by tuning orbital distance and atmospheric gas pressures — **huge organic shareability on `r/space`, `r/worldbuilding`, `r/Astronomy`, and YouTube Shorts!**

---

## Pillar C — Pre-Launch Monetization, Retention & Viral Design

1. **Monetization Decision Gate (Not Yet Implemented — `.quazmoz/app.yaml`: `play_billing=false`, `admob=false`):**
   - **Recommended Model for Non-Game Scientific Sandbox:** **Free Core Planet Lab (rocky body + atmosphere + orbit sandbox, 3 saved worlds) + One-Time Lifetime Pro (`planetwright_pro_lifetime`)** unlocking full multi-planet solar systems, unlimited saved worlds, snapshot history comparison, and future climate/hydrosphere modules — **zero ads, zero subscriptions**! (Avoid Paid-Upfront unless paired with strong desktop/YouTube audience, as mobile science apps convert 5–10× more total buyers with a try-before-buy sandbox.)
2. **In-App Review API:** Plan a Godot Android plugin wrapper for `ReviewManager` (or clean Settings rating link) triggered only after a user saves their 3rd custom planet!
3. **Built-In Viral Loop (Zero-Dark-Pattern, Fits Product Ethics!):** Add a **"Share World Card / Seed"** export (`ACTION_SEND` PNG snapshot of the 3D planet + gravity/atmosphere/orbit stats + deterministic seed string so friends/worldbuilders can recreate the exact planet in PlanetWright!). Fits *"observe, measure, compare, understand"* 100%!
4. **Cross-Promo:** Subtle `"More Local-First Tools by Quazmoz"` link (`8067447984067693441`) in About screen.

---

## Pillar D — Technical Quality & 2026–2027 Android Readiness (`export_presets.cfg`)

- **Strong Foundations Verified in `export_presets.cfg`:**
  - `architectures/arm64-v8a=true`, `armeabi-v7a=false` — clean 64-bit Android build (`export_format=1` = AAB, `target_sdk="36"`).
  - `gradle_build/compress_native_libraries=false` — good baseline for fast load & 16 KB page-size alignment!
- **Critical Pre-Launch Technical Gates:**
  1. **16 KB Page Size Compliance:** Verify Godot 4.7.2's Android export `.so` binaries (`libgodot_android.so`) pass `llvm-objdump` / Play App Bundle Explorer 16 KB alignment check!
  2. **Feb 15, 2027 Memory & Binary Size Thresholds:** Godot Android AABs can easily exceed `35–50 MB` and spike GPU/RAM on 4 GB phones — strip unused Godot 3D/XR/physics modules if possible, compress textures to ETC2/ASTC/WebP, and profile **P90 RAM + thermal throttling** on mid-range Android devices before production launch!
  3. **MRA Onboarding:** Add `planetwright` profile to MRA once the Play Console app shell is created, and complete `consultant.quinnfavo.com/apps/planetwright` (`accountRequired: false`, pricing, privacy policy).

---

## Pillar E — Pre-Launch Growth & Editorial Strategy

- **Editorial / Featuring Path:** **STRONG Future Apps Innovation Corner / Indie Science Showcase Candidate** once M1+ rendering lands cleanly on Play (`<4` months new-launch featuring once `3.0★+`, Innovation Corner once `4.0★+`)!
- **External Launch Communities (High-Fit, Zero Ad Spend):** `r/worldbuilding` (3M+ members!), `r/space`, `r/godot`, `r/AndroidApps`, and **Hacker News (`Show HN: PlanetWright – Offline 3D planetary & atmosphere simulator in Godot, no game mechanics`)**!
