# Asset & Bloat Plan — Android Portfolio Audit

Date: 2026-12-24 · Mode: read-only (no files deleted or modified)
Repos audited under `/Users/quinnfavo/AndroidStudioProjects/`.

> **Method note (Task B):** image vision input was unavailable for this session's
> model, so visual review was performed with programmatic pixel analysis
> (PNG decode, border uniformity, content bounding boxes, alpha-channel and
> dimension checks) instead of direct visual inspection. Findings below are
> marked accordingly; anything requiring human eyes is flagged.

---

## Task A — Unused Raster PNG Bloat Audit

Scope: every PNG > 50 KB inside `app/src` or `wear/src` (plus `mobile/src`
where that is the phone module). Each file was searched repo-wide with `rg`
across Kotlin, XML, Compose, Gradle, and manifests.

### Result summary

| App | Flagged | Actual PNG bytes in scope | Files > 50 KB | UNUSED_SAFE_TO_DELETE | CONVERT_TO_WEBP_OR_VECTOR | REQUIRED_KEEP |
|---|---|---|---|---|---|---|
| Trailvex | ~5.31 MB | 0.62 MB | 4 | 0 | 0 | 4 |
| AdHocKit | ~1.39 MB | 1.35 MB | 1 | 0 | 1 | 0 |
| FetchAhead | ~1.24 MB | 1.21 MB | 1 | 0 | 1 | 0 |
| DriftCue | ~950 KB | 0.93 MB | 1 | 0 | 1 | 0 |
| WristNote | ~570 KB | 0.56 MB | 1 (×2 copies) | 0 | 1 | 0 |

**Key finding: there are zero unreferenced PNGs > 50 KB.** Every large raster
in scope is wired into a live resource reference. The bloat is real but it is
*format* bloat, not dead weight. The Trailvex "~5.31 MB" flag does not match
`app/src`/`wear/src`: the bulk of Trailvex PNG bytes (≈13.3 MB repo-wide) live
in `docs/store/` (store-listing artwork) and `pico/src/` (Pico launcher/3D
layers), outside the audited scope.

### Per-file classification

#### Trailvex — 4 files, 365 KB total (all REQUIRED_KEEP)

| File | Size | Reference found | Class |
|---|---|---|---|
| `app/src/main/res/drawable-xxxhdpi/ic_launcher_background.png` | 149.6 KB | `app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml` + `ic_launcher_round.xml` (`@drawable/ic_launcher_background`) | REQUIRED_KEEP |
| `app/src/main/res/drawable-xxhdpi/ic_launcher_background.png` | 84.3 KB | same adaptive-icon XMLs | REQUIRED_KEEP |
| `app/src/main/res/drawable-xxxhdpi/ic_launcher_foreground.png` | 81.3 KB | same adaptive-icon XMLs | REQUIRED_KEEP |
| `app/src/main/res/drawable-xxhdpi/ic_launcher_foreground.png` | 50.1 KB | same adaptive-icon XMLs | REQUIRED_KEEP |

Notes: launcher icons are density-bucketed PNGs by convention; WebP conversion
is technically supported but buys little here (365 KB total) and risks
launcher-rendering quirks. The real Trailvex savings opportunity is
`docs/store/` + `pico/src/` (out of scope — flag for a follow-up audit).

#### AdHocKit — 1 file, 1.35 MB (CONVERT_TO_WEBP_OR_VECTOR)

| File | Size | Reference found | Class |
|---|---|---|---|
| `app/src/main/res/mipmap-nodpi/ic_launcher_artwork.png` | 1,386.0 KB | `drawable/ic_launcher_foreground_safe.xml` (`@mipmap/ic_launcher_artwork` inset wrapper) → used by `mipmap-anydpi/ic_launcher.xml` + `ic_launcher_round.xml`; also asserted by `app/src/test/java/com/quazmoz/adhockit/LauncherIdentityTest.kt` | CONVERT_TO_WEBP_OR_VECTOR |

Action: convert to lossy WebP (q≈80) or replace with a vector if the artwork
is simple. Estimated savings ≈ 1.2 MB. **Caution:** `LauncherIdentityTest.kt`
reads the PNG bytes and asserts on the XML wiring — the test must be updated
in the same change.

#### FetchAhead — 1 file, 1.21 MB (CONVERT_TO_WEBP_OR_VECTOR)

| File | Size | Reference found | Class |
|---|---|---|---|
| `app/src/main/res/drawable-nodpi/fetchahead_app_icon.png` | 1,243.9 KB | `drawable/ic_launcher_actual.xml` (`<bitmap android:src="@drawable/fetchahead_app_icon">`) → `mipmap-anydpi/ic_launcher.xml` foreground | CONVERT_TO_WEBP_OR_VECTOR |

Action: lossy WebP conversion. Estimated savings ≈ 1.1 MB.

#### DriftCue — 1 file, 0.93 MB (CONVERT_TO_WEBP_OR_VECTOR)

| File | Size | Reference found | Class |
|---|---|---|---|
| `app/src/main/res/drawable-nodpi/driftcue_brand_icon.png` | 950.0 KB | `drawable/ic_launcher_foreground.xml` (`<bitmap>` inset) → `mipmap-anydpi-v26`/`-v33` adaptive icons; **also used at runtime** in `app/src/main/java/com/quazmoz/driftcue/AppNavigation.kt:89` (`painterResource(R.drawable.driftcue_brand_icon)`) | CONVERT_TO_WEBP_OR_VECTOR |

Action: lossy WebP conversion. Estimated savings ≈ 0.85 MB. Two consumers
(launcher + in-app painter) — both resolve the same resource, so one
conversion covers both.

#### WristNote — 1 file duplicated across modules, 285 KB each (CONVERT_TO_WEBP_OR_VECTOR)

| File | Size | Reference found | Class |
|---|---|---|---|
| `wear/src/main/res/drawable-nodpi/ic_launcher_playstore.png` | 285.0 KB | `wear/.../drawable/ic_launcher_adaptive_foreground.xml` (72dp layer-list); enforced by `scripts/wear-release-audit.sh` | CONVERT_TO_WEBP_OR_VECTOR |
| `mobile/src/main/res/drawable-nodpi/ic_launcher_playstore.png` | 285.0 KB | `mobile/.../drawable/ic_launcher_adaptive_foreground.xml` and `mobile/.../drawable/ic_splash.xml` | CONVERT_TO_WEBP_OR_VECTOR |

Action: convert both copies to WebP (they are byte-identical canonical
artwork). Estimated savings ≈ 0.5 MB combined. **Caution:**
`scripts/wear-release-audit.sh` greps for the exact string
`android:drawable="@drawable/ic_launcher_playstore"` — the reference string
survives a WebP conversion (same resource name), but verify the script still
passes after conversion.

### Task A totals

- **UNUSED_SAFE_TO_DELETE: 0 files, 0 MB.** Nothing can be deleted outright.
- **CONVERT_TO_WEBP_OR_VECTOR: 5 distinct files (6 copies), ≈ 4.0 MB raw → estimated ≈ 3.4–3.6 MB savings** after lossy WebP conversion (typical 85–92% reduction on this kind of artwork).
- **REQUIRED_KEEP: 4 files (Trailvex launcher set), 365 KB.**

---

## Task B — Visual Screenshot Policy Review

Format: `File Path | Dimensions | Alpha? | Visual Issues | Exact Action Needed`.
Analysis is programmatic (pixel heuristics), not human-vision review.

### WristNote — empty-state check

**Answer: yes, the empty-state screen is still in the active store asset
folders — but only in 10 non-en-US locales.**

- `en-US/phone/` has been re-shot: 10 files, all named `phone-NN-*.png`, and
  `01-inbox-empty.png` is **absent** (replaced by `phone-01-inbox-light.png`,
  a populated inbox).
- 10 locales still ship the old 14-file set that includes the empty state:
  `de-DE, es-ES, fr-FR, id, it-IT, ja-JP, ko-KR, nl-NL, pt-BR, pt-PT`
  (each `…/phone/01-inbox-empty.png`, 1242×2480, no alpha, 82–94 KB).
- Stale copies also remain in `docs/play-store/screenshots/output/phone/`
  (`01-inbox-empty.png`, alpha PNG, and `qa/qa-inbox-empty.png`, 1280×2856) —
  these are working/QA outputs, not the upload folder, but they invite
  re-upload mistakes.

| File Path | Dimensions | Alpha? | Visual Issues | Exact Action Needed |
|---|---|---|---|---|
| `WristNote/play-store/screenshots/{de-DE,es-DE→es-ES,fr-FR,id,it-IT,ja-JP,ko-KR,nl-NL,pt-BR,pt-PT}/phone/01-inbox-empty.png` (10 files) | 1242×2480 | No | Empty-state inbox screen (filename + 94–96% uniform-pixel center confirm a sparse screen); Play guidance favors populated screens; inconsistent with the re-shot en-US set | Replace with the en-US `phone-01-inbox-light.png` equivalent per locale (re-capture localized populated inbox), or drop the empty-state slot and renumber |
| `WristNote/docs/play-store/screenshots/output/phone/01-inbox-empty.png` | 1242×2480 | **Yes** | Alpha channel — Play requires opaque screenshots; empty state | Delete or move out of the output tree; do not upload |
| `WristNote/docs/play-store/screenshots/output/phone/qa/qa-inbox-empty.png` | 1280×2856 | No | QA artifact, non-standard dimensions | Delete or quarantine under a clearly non-upload path |
| `WristNote/play-store/screenshots/en-US/wear/01-home.png`, `02-tile.png` | 454×454 | No | None detected (correct Wear size, opaque, app UI only) | None — compliant |

Note: `docs/play-store/screenshots/output/wear/promo-offstore/` contains
headline-overlaid 1080×1080 captures with a README explicitly saying "Do not
upload these to Google Play" — correctly quarantined, no action needed.

### PressDeck — oversized / cluttered frames

| File Path | Dimensions | Alpha? | Visual Issues | Exact Action Needed |
|---|---|---|---|---|
| `PressDeck/play-store/screenshots/en-US/phone/1790949808546-a1d73e3d-c662-45ae-a171-c5e2b47107d9.jpg` | **3072×5504** | No | Massively oversized (≈6.0 MB); Play phone screenshots should be 1080×1920–1440×2560 class; opaque hash-named JPGs suggest raw emulator exports never processed | Resize to 1242×2480 (or 1080×1920), rename to a descriptive name, re-export ≤500 KB |
| `PressDeck/play-store/screenshots/en-US/phone/1790951371524-08886cac-e061-42f2-ab1b-d6b4972f758c.jpg` | **3072×5504** | No | Same as above (≈6.4 MB) | Same as above |
| `PressDeck/play-store/screenshots/en-US/phone/1790953467361-73428b70-5d43-4472-becc-0d2a62c3892b.jpg` | **3072×5504** | No | Same as above (≈5.5 MB) | Same as above |
| `PressDeck/play-store/screenshots/en-US/tv/01-welcome.png` … `04-live-test-confirmed.png` (4 files) | 1920×1080 | **Yes** | TV screenshots carry an alpha channel; Play TV screenshot rules require opaque images — alpha risks rejection or black-background rendering | Flatten onto the intended background and re-export as opaque PNG (or JPG) |
| `PressDeck/play-store/screenshots/en-US/phone/01_home_ready.png` … `06_privacy_data.png` (6 files) | 1080×1920 | No | Dimensions compliant; pixel analysis shows full-bleed content (no device frame detected); clutter cannot be judged without human vision | Human spot-check for text density before upload; otherwise compliant |
| `PressDeck/play-store/screenshots/en-US/foldable/{inner-1x1,inner-4x3,outer-10x16}/volume-button-shortcuts.png` | 2106×2106 / 2688×2016 / 1260×2016 | No | Native foldable dimensions, provenance README present — compliant | None |
| `PressDeck/play-store/screenshots/qa/phone/launcher_icon_pixel_10_pro.png` | — | — | QA artifact inside the screenshots tree | Move out of `play-store/screenshots/` to avoid accidental upload |

### Apps with < 4 Wear screenshots (actual en-US counts)

| App | Wear screenshots (en-US) | Status |
|---|---|---|
| WristBridge | 3 | Below the 4-screenshot minimum |
| WristCapture | 2 | Below the minimum |
| WearRelay | 3 | Below the minimum |
| RallyCue | **4** | **Meets the minimum** (01-start-match, 02-live-score, 03-touch-and-undo, 04-match-complete) — no gap |
| ThoughtFerry | **0** | No Wear screenshots at all — largest gap |

| File Path | Dimensions | Alpha? | Visual Issues | Exact Action Needed |
|---|---|---|---|---|
| `WristBridge/play-store/screenshots/en-US/wear/01-wear-sources.png` | 384×384 | No | **Non-standard size** — Wear captures should be 454×454 (or 480×480/400×400 class); 384×384 will be upscaled by Play and may look soft | Re-capture or upscale-replace at 454×454; add 1 more Wear screen to reach 4 |
| `WristBridge/play-store/screenshots/en-US/wear/02-wear-detail.png` | 384×384 | No | Non-standard size; content bbox touches right/bottom edge (possible clipping of UI at frame edge) | Re-capture at 454×454 with full UI inset |
| `WristBridge/play-store/screenshots/en-US/wear/03-wear-source-picker.png` | 384×384 | No | Non-standard size | Re-capture at 454×454; add a 4th Wear screen |
| `WristCapture/play-store/screenshots/en-US/wear/01-main.png` | 454×454 | No | Size compliant; center content fills only ~59%×56% of frame — sparse/empty-feeling screen | Human check whether this reads as an empty state; if so, re-shoot with populated data; add 2 more Wear screens |
| `WristCapture/play-store/screenshots/en-US/wear/02-tile.png` | 454×454 | No | Size compliant; tile capture — verify it shows the tile UI only, no launcher chrome | Human check; add 2 more Wear screens |
| `WearRelay/play-store/screenshots/en-US/wear/01-welcome.png` | 454×454 | No | Size compliant; bottom border shows slight non-uniformity (std 2.2) — possible status/nav bar artifact | Human check bottom edge; add 1 more Wear screen |
| `WearRelay/play-store/screenshots/en-US/wear/02-choose-your-iphone.png` | 454×454 | No | Size compliant; content fills 91%×85% — near full-bleed, check for clipped edges | Human check; add 1 more Wear screen |
| `WearRelay/play-store/screenshots/en-US/wear/03-connection-tile.png` | 454×454 | No | Size compliant; content is a narrow 52%-wide column — verify it is not a cropped tile render | Human check; add 1 more Wear screen |
| `RallyCue/play-store/screenshots/en-US/wear/*.png` (4 files) | 454×454 | No | All compliant size, opaque, full-bleed app UI | None — count and format meet policy |
| `ThoughtFerry/play-store/screenshots/en-US/` | — | — | **No Wear screenshots exist** (phone set of 6 at 1080×1920 is compliant) | Capture 4 Wear screenshots (454×454, opaque, app UI only) if/when a Wear listing is planned |

---

## Pending decisions (no files touched yet)

1. **Task A:** zero files qualify as `UNUSED_SAFE_TO_DELETE`. The actionable
   win is WebP conversion of 5 files (AdHocKit, FetchAhead, DriftCue,
   WristNote ×2) for an estimated ≈ 3.4–3.6 MB. Confirm whether to proceed
   (and whether `LauncherIdentityTest.kt` / `wear-release-audit.sh` updates
   are in scope).
2. **Trailvex:** the ~5.31 MB flag traces to `docs/store/` and `pico/src/`,
   outside the audited scope — request a follow-up audit if those should be
   trimmed.
3. **Task B:** PressDeck's three 3072×5504 JPGs and four alpha TV PNGs need
   re-export; WristNote's 10 localized empty-state screenshots need
   replacement or removal; WristBridge/WristCapture/WearRelay need +1/+2/+1
   Wear screenshots and WristBridge needs 384→454 re-capture; ThoughtFerry
   has no Wear set at all.
4. Human-vision spot-checks are recommended for every item marked
   "human check" above, since this session could not view images directly.
