# Play Store Portfolio Description Audit

## Purpose

Record the 2026-07-16 audit of Quinn Favo / Quazmoz Play Store listing openings, capturing the recommended short descriptions, replacement opening paragraphs, their verification sources, and the manual Play Console follow-up. Use it as the evidence trail for the portfolio listing-copy changes, not as a claim of guaranteed ranking improvement.

Audit date: 2026-07-16

**Historical snapshot, not current instructions:** app counts, listing text, release status, and proposed copy reflect the audit date. For a new task, inspect the current app repository and Play Console evidence; do not replay this audit as a current change list.

Scope: 20 apps currently listed as live on the Quinn Favo app portfolio plus 4 apps currently listed as in development.

## Portfolio verdict

All 20 live listings benefit from an opening-copy change.

- 14 live listings open primarily with the app name and a category definition.
- 6 live listings begin with a usable outcome or action but weaken it with a repetitive, feature-first, or definition-style second sentence.
- Several proposed hooks from the original audit were rejected because they introduced unsupported medical, mental-health, hearing-safety, hardware-diagnostic, weather-warning, or guaranteed-outcome claims.
- Entity / naming risk: two live apps share the "FidgetDrop" brand — "FidgetDrop: Wear OS Fidget" (`Quazmoz/wearos-haptic-fidget-app`) and "FidgetDrop Haptic Fidget" (`Quazmoz/fidgetdrop-android-haptic-fidget-app`). Distinguish them consistently (for example "FidgetDrop (Wear OS)" vs "FidgetDrop (Android)") across Play, the website, and canonical entity records so search and AI recommendations resolve the right app.

The recommended changes are conversion-focused. They should not be described as guaranteed Google Play ranking improvements.

## Live apps

### MedTick: Medication Reminder

Short description, 76 / 80:

> Medication reminders, history, Tile, and complication on your Wear OS watch.

Replacement opening:

> Medication schedules are easy to miss when reminders live only on your phone. Set recurring reminders on your Wear OS watch, act with taken or snooze controls, review history, and keep the next dose visible through the Tile or watch-face complication.

Repository: `Quazmoz/medtick-wear`

Canonical file: `docs/play-store-listing.md`

Commit: `2a4564c073a5965350bfff89c1fc7b90c29fe443`

### WristPet: Habit Tracker

Short description, 68 / 80:

> Build daily habits by caring for a virtual pet on phone and Wear OS.

Replacement opening:

> Typical habit trackers can make a small daily routine feel like another spreadsheet. Complete goals on Android or Wear OS and turn that progress into care and growth for a virtual pet, with synced routines and quick Tile and complication access.

Repository: `Quazmoz/WristPet`

Canonical file: `docs/play-store-listing.md`

Commit: `4111a6ac4ad8b68f3a298b5c4fbd014b723ea9da`

### FidgetDrop: Wear OS Fidget

Short description, 74 / 80:

> Three tactile haptic fidgets built for quick, discreet wrist interactions.

Replacement opening:

> Need something tactile without carrying a separate fidget? Use three haptic-first interaction modes directly on your Wear OS watch, with optional generated sound that follows watch audio settings and a discreet silent mode.

Repository: `Quazmoz/wearos-haptic-fidget-app`

Canonical file: `docs/play-store-listing.md`

Commit: `51e07faa948c715919f9776399ce648b791f20ed`

### WatchCheck: Wear OS Tester

Short description, 70 / 80:

> Check display, touch, rotary input, haptics, sensors, and device info.

Replacement opening:

> Not sure whether a Wear OS input or layout is behaving as expected? Check display shape, font scaling, touch, rotary input, haptics, sensor availability, permissions, and device information directly on the watch.

Repository: `Quazmoz/WatchCheck`

Canonical file: `docs/play-store-listing.md`

Commit: `d13229685f4e0479877d198c137f18eabfd739dd`

### WristRandom: Dice & Picker

Short description, 69 / 80:

> Roll dice, flip coins, pick numbers, and split teams from your wrist.

Replacement opening:

> Need a quick random choice without reaching for your phone? Roll dice, flip a coin, generate a number, pick from a local list, split teams, or use a wheel-style picker directly on Wear OS.

Repository: `Quazmoz/WristRandom`

Canonical file: `docs/play-store-listing.md`

Commit: `09950cc2de827de6099ec36ef3841d1cfdc76a30`

### BaroGuard: Wear OS Barometer

Short description, 75 / 80:

> Check live barometric pressure, trends, Tile, and complications on Wear OS.

Replacement opening:

> Want a quick view of pressure changes from the sensor already on your wrist? Check live atmospheric pressure, recent local history, and rising, falling, or steady trends, then glance at cached readings through the Tile or watch-face complications.

Repository: `Quazmoz/BaroGuard`

Canonical file: `docs/play-store-listing.md`

Commit: `cfd8e32b5d485535e05908961007d8d28e448f60`

### WebHookDeck: Watch Webhooks

Short description, 66 / 80:

> Trigger trusted webhooks and automations from Android and Wear OS.

Replacement opening:

> Need to run a trusted automation without opening a laptop or digging through phone apps? Configure HTTP actions on Android, sync selected favorites, and trigger them from the Wear OS app, Tile, or complication with deliberate confirmation flows.

Repository: `Quazmoz/WebHookDeck`

Canonical file: `docs/play-store-listing.md`

Commit: `d94e51023cfaddbbe97beb69f74276df90cb3261`

### WristNote: Voice Notes

Short description, 74 / 80:

> Capture voice notes and checklists from your wrist before ideas disappear.

Replacement opening:

> An idea can disappear before you have time to pull out your phone. Capture it as text from your Wear OS watch using voice input, a Tile, or a watch-face complication, then review, edit, search, share, or export notes from the paired phone app.

Repository: `Quazmoz/WristNote`

Canonical file: `docs/play-store-listing.md`

Commit: `5518d04c38edceac6ce6d8f4c6de4b3d41c0e61d`

### WristSense: Sensor Dashboard

Short description, 70 / 80:

> Explore pressure, light, sound, compass, level, and watch sensor data.

Replacement opening:

> Want to see what the sensors inside your watch are reporting right now? Check supported pressure, light, sound, compass, motion, and level readings from a watch-first dashboard, with cached Tile and complication access where available.

Repository: `Quazmoz/WristSense`

Canonical file: `docs/play-store-listing.md`

Commit: `b9c26f50464fab4ad256dcab4c673d6b0ab68f87`

### WristLux: Wear OS Light Meter

Short description, 64 / 80:

> Check ambient light in lux with a Wear OS Tile and complication.

Replacement opening:

> Need a quick ambient light reference without carrying a separate meter? Check live lux or foot-candle readings on your Wear OS watch, hold a value, review session stats, and glance at the latest saved reading from a Tile or complication.

Repository: `Quazmoz/WristLux`

Canonical file: `docs/play-store-listing.md`

Commit: `0119586c12562fc72bbe0f16511893011aa860e2`

### FlexLog Workout Tracker

Short description, 71 / 80:

> Log gym sets, reps, weight, rest timers, and templates from your wrist.

Replacement opening:

> Stop breaking focus to unlock your phone between gym sets. Log exercises, sets, reps, and weight from your Wear OS watch, run rest timers, reuse workout templates, and review your training history with minimal taps.

Repository: `Quazmoz/flexlog-wear`

Canonical file: `docs/play-store-listing.md`

Commit: `a0ab5f96d7f62122fa9f9df293b5090163958b02`

### dbGuard Noise Meter

Short description, 76 / 80:

> Check approximate sound levels with local visual and haptic cues on Wear OS.

Replacement opening:

> Want a quick reference for how loud your surroundings are? Check approximate local sound levels from your Wear OS watch and use visual or haptic cues without recording or transmitting audio.

Repository: `Quazmoz/dbGuard`

Canonical file: `docs/play-store-listing.md`

Commit: `35a2933ad90ec06ea54e91282ec4f90da52318cd`

### Workout Interval HIIT Timer

Short description, 63 / 80:

> Train with haptic HIIT, Tabata, EMOM, AMRAP, and boxing timers.

Replacement opening:

> Stop watching the screen during hard intervals. Use distinct haptic cues to follow work, rest, countdown, and finish transitions for HIIT, Tabata, AMRAP, EMOM, boxing rounds, and custom circuits directly on Wear OS.

Repository: `Quazmoz/IntervalTimer`

Canonical file: `docs/play-store-listing.md`

Commit: `7dfda37575bbcb10c0881aa1b541c7913691ad9b`

### Haptic Stage Timer

Short description, 74 / 80:

> Stay on pace with silent haptic timing cues during talks and performances.

Replacement opening:

> Keep your talk or performance on schedule without repeatedly checking a phone or wall clock. Set silent haptic milestones on your Wear OS watch and use Stage Lock, Confidence Mode, Tile, and complication shortcuts to stay oriented while presenting.

Repository: `Quazmoz/HapticStageDirector`

Canonical file: `docs/play-store-listing.md`

Commit: `7a21e3a8d4359a1385cac468d159762697535878`

### JetLag: Wear OS Weather & Time

Short description, 76 / 80:

> Compare city time and weather on Android, Wear OS, Tiles, and complications.

Replacement opening:

> Planning across cities should not require switching between separate clock and weather apps. Keep selected city times and available weather together on Android and Wear OS, with synced cities plus Tile and watch-face complication access for quick travel context.

Repository: `Quazmoz/JetLag`

Canonical file: `docs/play-store-listing.md`

Commit: `dad3e2a30a8c38dd75081f2e2139e1edf94de4e7`

### FidgetDrop Haptic Fidget

Short description, 65 / 80:

> Tactile haptic fidgets for quick, focused interaction on Android.

Replacement opening:

> Need a tactile break while waiting, thinking, or keeping your hands busy? Use responsive haptic fidgets on Android, keep records and preferences locally, and unlock additional options with a one-time Pro purchase.

Repository: `Quazmoz/fidgetdrop-android-haptic-fidget-app`

Canonical file: `docs/play-store-listing.md`

Commit: `fe7b2dcabeeff50fae66eee2073a22a4874d0809`

### Compound Tally Counter

Short description, 68 / 80:

> Track multiple counters from your wrist with swipeable tally groups.

Replacement opening:

> Counting several things at once is awkward when every tally shares one number. Create swipeable counter groups on your Wear OS watch, use quick orb gestures, and keep values stored locally between sessions.

Repository: `Quazmoz/CompoundTallyTracker`

Canonical file: `docs/play-store-listing.md`

Commit: `be6066f6e3b0c18c08d709ecdad1fbc58ce80cb2`

### CountCue Wear OS Timer

Short description, 72 / 80:

> Run named timers with haptic cues, quick starts, Tile, and complication.

Replacement opening:

> Running several timers should not mean juggling separate apps or losing track of which alert fired. Create named timers on Wear OS, start common durations quickly, use distinct haptic cues, and access active timing from notifications, the Tile, or a complication.

Repository: `Quazmoz/CountCue`

Canonical file: `docs/play-store-listing.md`

Commit: `59b4a7686a727d1cc1cb63abf44a56bd7f617a0f`

### WearOS Flashlight/Screen Color

Short description, 66 / 80:

> Fill your Wear OS screen with a bright steady color in a few taps.

Replacement opening:

> Need a steady screen light or a specific color without reaching for your phone? Choose a color on Wear OS, confirm it, and keep the watch display filled until you stop the glow.

Repository: `Quazmoz/colorglow`

Canonical file: `docs/play-store-listing.md`

Commit: `eed0d9598755bcb2b6eb03dfd7a7eb576a90614d`

### Tally Counter App for Wear OS

Short description, 71 / 80:

> Count laps, reps, inventory, or anything else directly from your wrist.

Replacement opening:

> Need to count laps, reps, scores, inventory, or anything else without losing your place? Tap directly on your Wear OS watch for a focused tally that keeps the current value stored locally between sessions.

Repository: `Quazmoz/simplecounter`

Canonical file: `docs/play-store-listing.md`

Commit: `071c929b472003de60ad20ac78cbb135056bb625`

## In-development apps

### FlickDeck: Gesture Shortcuts

Short description, 65 / 80:

> Trigger deliberate webhook shortcuts with Wear OS wrist gestures.

Opening:

> Need a hands-free way to trigger a trusted automation without leaving a gesture listener running all day? Configure webhook or Home Assistant actions on Android, sync a profile to Wear OS, and arm a short gesture session only when you choose.

Repository: `Quazmoz/FlickDeck`

Commit: `23b8eb9048b4305b4b324ca929369c3eb6cc12ae`

### WristConvert: Unit Converter

Short description, 56 / 80:

> Convert favourite units offline from your Wear OS watch.

Opening:

> Need a quick conversion when your phone is not within reach? Open a favourite unit pair on Wear OS, enter a value with watch-native controls, and get a clear offline result in a few taps.

Repository: `Quazmoz/WristConvert`

Commit: `f0bb09f4ec014b1421a791a444cefa3b89650083`

### WristDash: Watch Dashboard

Short description, 62 / 80:

> Launch configured automation actions from Android and Wear OS.

Opening:

> Common automation actions should not require opening several apps. Configure trusted endpoints on Android, then launch them from the phone, Wear OS app, Tile, or complication without a developer-operated backend.

Repository: `Quazmoz/WristDash`

Commit: `0074c4b0372c0d6ec97228a2d3b33c1ab009889f`

### WristRevive: Battery Toolkit

Short description, 64 / 80:

> Measure Wear OS battery drain with repeatable, controlled tests.

Opening:

> Guessing at battery drain makes it hard to tell whether a setting, app, or ageing watch is the problem. Run controlled Wear OS battery tests, compare results, and use the evidence to decide what to change, investigate, repair, or replace.

Repository: `Quazmoz/WristRevive`

Commit: `0d980809630b4844766a60416264667a63196090`

## Manual Play Console checklist

For every live app:

1. Paste the recommended short description into the short-description field.
2. Replace only the first one or two definition-style paragraphs of the full description with the recommended opening.
3. Keep verified feature details, privacy disclosures, purchase details, device requirements, and limitations below the new opening.
4. Confirm the full description does not repeat the short description verbatim.
5. Confirm Tile and complication support is mentioned when included in the current release.
6. Recheck all localized listings. English changes do not automatically update translations.
7. Save changes and review Publishing overview for any pending submission action.

GitHub documentation changes do not update Google Play automatically.
