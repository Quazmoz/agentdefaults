# Play Store Screenshot Capture

## Purpose

Capture Google Play screenshots of an app's real UI on Android emulators, for every listing language, using `playshot.py`. You capture the first language by hand. The tool records what you did, and one `run` command replays it for every other language on several emulators at once. You never navigate a screen in a language you cannot read.

Written for small local models. Use it with [`../agents/play-store-screenshot-agent.md`](../agents/play-store-screenshot-agent.md).

## Words Used Below

Replace these in every command. Write full paths; shell variables do not carry over between commands.

| Word | Replace with |
|---|---|
| `PLAYSHOT` | `python3 /full/path/to/agentdefaults/tools/android-play-screenshots/playshot.py` |
| `CAPTURE` | `python3 /full/path/to/agentdefaults/tools/android-foldable-capture/capture.py` (foldables only) |
| `TARGET` | an emulator name from the table below, such as `wear` or `wear-2` |
| `PKG` | app package, from the `READY` line of the `app` command |
| `OUT` | output folder from the operator, such as `/full/path/app/play-store/screenshots`. The tool adds `/<language>/<section>` itself, so never end `OUT` with `/wear` or `/phone`. |
| `PLAN` | full path to the job's `capture-plan.json` |
| `APK` | full path to the APK |

## Read The First Word

Every `PLAYSHOT` result line starts with one word:

| Word | Do this |
|---|---|
| `READY`, `PASS`, `SCREEN`, `MORE` | Go on. |
| `WARN` | Note it for the report and go on. |
| `REVIEW` | A human must look at the images. Put it in the report. |
| `FAIL` | Fix the one thing the message names, then go on. Never send the same command twice in a row. |
| `STOP` | Record the full line. Skip the current shot and use a different route to the next planned screen, or stop if the message says to report blocked. |

`PLAYSHOT adb ...` prints adb's own output. It failed only if it prints `FAIL`.

Between screenshots you get 15 calls to `ui`, `do`, `shot` or `adb`, or 4 failures, whichever comes first. After 3 STOPs on one emulator, report blocked. After the guard refuses a step, choose a different planned shot. Relaunch with `open` only when it takes you toward that shot.

## Emulators

| Target | Kind | Serial | Image |
|---|---|---|---|
| `phone`, `phone-2` | phone (`medium_phone`) | 5570, 5560 | 1080x2400 |
| `tablet` | tablet (`medium_tablet`) | 5572 | 2560x1600; fills the 7-inch and 10-inch slots |
| `wear`, `wear-2`, `wear-3`, `wear-4` | watch (`wearos_large_round`) | 5574, 5562, 5564, 5566 | 454x454 |
| `tv` | TV (`tv_1080p`) | 5576 | 1920x1080 |
| `foldable_1_1`, `foldable_4_3` | foldables, see step 9 | 5578, 5580 | checked by `CAPTURE` |

Serials are `emulator-` plus the number. Run at most 4 emulators at once, and at most 2 of them phones or tablets.

## Play Rules

`playshot.py` checks size, format, count and planned coverage. You check content. The counts below are Play limits. The job's plan sets the required screens.

| Section | Count per language |
|---|---|
| phone | 2-8; 4 or more for Play promotion |
| tablet | 4-8 |
| wear | 1-8; add the Tile if the app has one |
| tv | 1-8 |
| foldable | 3-8, at least one each of 1:1, 4:3 and 10:16 |

Content rules:

1. Real app screens only. No added text, frames or graphics. Never edit a PNG.
2. Nothing covers the app: no system dialog, keyboard, toast, notification, error or spinner.
3. The screen has content, not an empty list, unless the operator asked for it.
4. No text is cut off at the screen edge. On a round watch, scroll until no line touches the edge.
5. No real names, emails, phone numbers, addresses or accounts.
6. The first image shows the app's main value, not its settings.
7. No debug-only screens or sections, such as developer options, diagnostics or test tools that a debug build shows.

## Steps

### 1. Gather inputs

- **Sections:** use the ones the operator named. Otherwise read the app's screenshot guide and the manifests of its application modules. An app with separate phone and Wear listings can need both sets. Add tablet, TV and foldables when specified by the job or the app's guide.
- **Languages:** use the operator's list or the app's documented listing locales for each section. If neither is available, find the section's string resource folders and map them to Play codes with the tool:

  ```bash
  PLAYSHOT locales /full/path/app/src/main/res
  ```

  It prints `PASS <folder> -> <Play code>` for every folder that maps to one of Play's 86 listing languages. That includes Android's old or alternate spellings (`values-in` -> `id`, `values-iw`/`values-he` -> `iw-IL`, `values-nb`/`values-no` -> `no-NO`, `values-tl` -> `fil`), script folders (`values-b+zh+Hant` -> `zh-TW`) and languages with one listing (`values-da` -> `da-DK`). A `REVIEW` line means the folder has several possible listings, such as `values-pt` (`pt-BR` or `pt-PT`) or `values-zh`, or Play has no listing for that language. Ask the operator only about those folders, and capture the rest. The default `values` folder maps to `en-US`; if its strings are not English, ask. For an all-language set include `en-US` when English is listed. If recording in English for a job that requests only other locales, capture the reference in a separate folder and replay only the requested locales into `OUT`.

  Always pass Play codes to `app`, `run` and the plan. The tool sets the matching Android locale on the emulator, such as `nb-NO` for `no-NO`, and names output folders with the Play code. `run` and the plan reject codes that are not Play listing languages.

- **Latest code:** only if the operator asked, run `git pull --ff-only` in the app repository first. If it fails, stop and report the line.
- **APK:** use the operator's path. If none was given, run `./gradlew :app:assembleDebug` in the app repository; the APK is `app/build/outputs/apk/debug/app-debug.apk`. If the module is not `app`, find it with `ls */build.gradle*`. If the build fails, stop and report the last 20 lines.

**Write the plan before capture.** Save `PLAN` with one entry per requested phone, tablet, Wear or TV section. Each entry has the complete `locales` list and ordered `screens` filenames without `.png`. Give each screen a different two-digit prefix. Set `tile` to the matching screen name when planning a Wear Tile.

```json
{
  "wear": {
    "locales": ["en-US", "de-DE", "fr-FR"],
    "screens": ["01-home", "02-recent", "03-checklist-detail", "04-saved-timestamp", "05-tile"],
    "tile": "05-tile"
  }
}
```

Use the operator's screen list when supplied. Otherwise use the app's current screenshot guide or committed store set. Include the app's primary features and any required evidence. Without a screen list, choose four to eight distinct Wear views when the app has them, including its Tile if present. A small app may have fewer views. Keep extra QA frames outside the store plan.

Read any repo-provided capture script for fixture and navigation details. Verify that demo content is available in each target language and that fresh app data can reproduce the setup. Setting the app locale translates resource strings. Seeded note titles, checklist entries and other stored text need fixtures in that language too. If a fixture or target view is blocked, keep the view in the plan and report what prevented capture.

For WristNote, the documented set includes Recent, checklist detail, synchronized folders, formatted detail, quick access and a saved timestamp in addition to Home. If a Tile is also required, select eight views before capture and account for any separate QA evidence.

Use a fresh output folder for a refresh, or preserve existing captures unless the operator asked to replace them. Keep the same plan for recording, replay and final checks.

### 2. Start the emulators

Start one emulator per section, plus extra ones of the same kind to share the languages. Start no more emulators of a kind than that section has locales:

```sh
PLAYSHOT avd wear wear-2 wear-3
```

Write down every target you started. Step 5 passes all of them to `run`. They boot together. Expect one `READY` line for each. The first start can take 7 minutes. If `avd` prints `FAIL`, stop and report that line. Never kill emulator processes or restart adb yourself; other emulators may belong to someone else.

### 3. Capture the first language by hand

Use the first target of each section, normally in `en-US`:

```sh
PLAYSHOT app wear --apk APK --locale en-US --theme light
```

Only this first emulator is used while you record. The others stay idle until `run` in step 5, which is expected. Do not record the same flow on them.

Expect `READY wear package=PKG ...`. Copy `PKG`. The app starts with its data cleared, the same way every other language will start, so go through any welcome screens as part of the flow. From here on the tool records every step that works.

**Finish setup first.** When the next setup button is known, use `tap LABEL` directly. It searches the current screen and scrolls up to four times for the label, and the saved flow can find the translated button during replay. On WristNote Wear, tap `Start`, then `Got it`, then `Continue` on the “Make WristNote instant” guide. The numbered items in that guide are headings. After `Continue`, use `ui` once to confirm Home has `Stamp now` or `Dictate note` before framing the first shot.

For each screen in order:

1. Look: `PLAYSHOT ui wear`. Each line is a label and its position. A line ending `(text, not a button)` is a heading or plain text: tapping it does nothing, so tap a label without that mark. `MORE` means the screen scrolls.
2. Move with one step at a time:

| Step | Command |
|---|---|
| Tap a label, including one below the visible part of a list | `PLAYSHOT do wear tap Hold reading` |
| Tap a button that asks you to tap again (its label changes to "Tap again..." or "Confirm") | `PLAYSHOT do wear tap2 Stop Timer` |
| Tap a position | `PLAYSHOT do wear tapxy 227 300` |
| Scroll to see what is below | `PLAYSHOT do wear swipe up` |
| Scroll a little, so no line is cut at the edge | `PLAYSHOT do wear swipe up 0.1` (or `swipe down 0.1`; 0.1 to 0.7 of the screen) |
| Back | `PLAYSHOT do wear back` |
| Restart the app | `PLAYSHOT do wear open` |
| TV remote | `PLAYSHOT do tv key DPAD_DOWN` (or `DPAD_UP`, `DPAD_LEFT`, `DPAD_RIGHT`, `DPAD_CENTER`) |
| Deep link the operator gave | `PLAYSHOT do wear link LINK` |
| Wait for the screen to settle | `PLAYSHOT do wear wait 2` |

   If a tap seems to do nothing, run `ui` once. If the label changed to "Tap again..." and changes back after a few seconds, use `tap2` on the original label. Never put `wait` or `ui` between two taps.
3. Confirm the planned destination with `PLAYSHOT do wear expect LABEL` when it has a stable, distinctive label. This check is recorded and uses the app's translations during replay. Capture with the exact name from `PLAN`, for example `PLAYSHOT shot wear PKG 01-home --out OUT`.
4. If you can view images, open the PNG and check the content rules. To redo a shot, reach the screen again and take it with the same name and `--replace`. The flow keeps only the last one.
5. If a search fails, use the visible controls listed in the result to choose your next step. Use a manual swipe to inspect unknown content or frame a shot.

Watch apps with a Tile also get a Tile shot. Find the Tile class with `grep -rn -B6 "BIND_TILE_PROVIDER" --include=AndroidManifest.xml .`. Take the `android:name` of that `<service>`. If it starts with a dot, put the module's `namespace` from `build.gradle` or `build.gradle.kts` in front, giving for example `com.example.app.tile.MyTileService`. Then:

```sh
PLAYSHOT shot wear PKG 05-tile --out OUT --tile com.example.app.tile.MyTileService
```

If a permission dialog blocks a shot, run `PLAYSHOT do wear tap Allow` once.

If the app asks you to sign in, pay, or enter real data, skip that screen.

### 4. Save the flow

```sh
PLAYSHOT flow wear --plan PLAN --save OUT/wear.flow
```

Expect `PASS saved ...: N steps, M screenshots`. If the flow is missing a planned screen, finish the reference capture before replaying. If blocked, preserve the images and report the missing screens. The operator can reuse a complete flow for the next release.

### 5. Run every other language

`run` is the parallel step. It replays on every emulator in `--targets` at the same time, and each emulator takes the next waiting locale. An emulator with no locale left sits idle. So replay each locale list with two `run` commands: a pilot, then the full run.

**Pilot.** Use every emulator you started for the section and give it one new locale per emulator, so 3 emulators get 3 locales. Then check the intended screens, translated UI text and legible framing. Prefer views that open at a stable visible position, since translations change list heights.

```sh
PLAYSHOT run OUT/wear.flow --plan PLAN --targets wear wear-2 wear-3 --locales de-DE fr-FR ja-JP --out OUT
```

**Full run.** Use the same targets and every remaining locale in one command:

```sh
PLAYSHOT run OUT/wear.flow --plan PLAN --targets wear wear-2 wear-3 --locales es-ES it-IT ko-KR pt-BR ru-RU tr-TR zh-CN --out OUT
```

- If you recorded with `--theme dark`, pass `--theme dark` to every `run` command too. `run` defaults to light, and `check` does not detect a mismatch.
- `--targets` lists every emulator you started for that section, including the one you recorded on. Never pass one target when you started more.
- Never replay one locale per `run`, and never split the locale list into small batches. Never start another `run` before the current one prints its last line.
- `run` can take many minutes. Give the shell command the longest timeout it allows, or run it in the background and wait for the last line, `PASS run ...` or `FAIL run ...`. Do not shrink the locale list to fit a short timeout.
- If the shell ended `run` before its last line, run `PLAYSHOT check OUT --plan PLAN` to find the unfinished locales. Rerun only those, in one `run` with all targets and `--replace`; those files came from this job.
- Combine sections in one `run` when they need the same batch of locales, passing both flows and all their targets, such as `--targets phone phone-2 wear wear-2`. Use separate `run` calls for sections with different locale lists. A successful batch only covers the named locales.
- A label from the first language is translated with the app's own strings, so `tap Hold reading` also works in French.
- A language that fails is retried once on its own. The last line says which languages finished.
- If a language fails twice, do not try to fix it by hand in that language. Put it under Not captured with its `FAIL` line, unless the failing line is wrong in every language. In that case fix the first language (step 3), save the flow again, and rerun only the failed languages in one `run` with all targets and `--replace`.

### 6. Check

```sh
PLAYSHOT check OUT --plan PLAN
```

Require `PASS coverage`, a passing set for each planned locale and section, and successful replay evidence for the requested locales. Fix missing screens in the reference flow and replay affected locales. Rerun mixed builds from one APK per section. An unplanned image in a planned folder needs review before any authorized removal or replacement. A plain `check OUT` is a format audit. Report every `WARN` and the `REVIEW` line.

### 7. Stop the emulators you started

```sh
PLAYSHOT stop wear wear-2 wear-3
```

Name only the targets you started. The tool never stops an emulator running a different device.

### 8. Commit (only when the operator asked)

If the operator asked for the screenshots in the app repository, use the approved `OUT`, such as `play-store/screenshots`. Commit only after the planned coverage passes and every requested locale is accounted for. Stage only the planned PNGs and their sidecars, plus the saved plans and flows if they belong in `OUT`. Inspect the staged file list before committing. Report that the images still need human visual review. Push only to the branch the operator named.

### 9. Foldables (only when the operator asks)

```sh
PLAYSHOT avd foldable_1_1
PLAYSHOT app foldable_1_1 --apk APK --locale LOCALE --theme light
CAPTURE --serial emulator-5578 posture inner-1x1
CAPTURE --serial emulator-5578 capture inner-1x1 PKG 01-home --source-sha SHA --variant debug --locale LOCALE --theme light --output OUT/LOCALE/foldable
```

Set `SHA` to the source revision of the installed build. Repeat on `foldable_4_3` (`emulator-5580`) with `inner-4x3` and `outer-10x16`. Navigate with `PLAYSHOT ui foldable_1_1` and `PLAYSHOT do foldable_1_1 tap Label`.

Before capture, list every foldable locale, posture and screen required. Compare the saved PNGs and sidecars to that list. Verify all three postures per locale and the same build throughout the set. Report any missing row. PlayShot replay and coverage checks cover phone, tablet, Wear and TV.

Foldable capture is local staging, not Play upload. The public Android Publisher API has no dedicated foldable image type. After visual review, hand off the package, locale, section, ordered paths and hashes to the Mobile Release and Monetization Automation Engineer, who routes authorized foldable uploads to Play Console browser automation and verifies the saved section in the visible UI. Do not upload from this capture-only skill, use phone/tablet slots as substitutes, or claim publication from capture coverage.

## Not Covered

Chromebook, Android Automotive, Android XR, watch faces, feature graphics and app icons. Report these as not captured.

## Sources

Play Console Help, "Add preview assets to showcase your app" (answer 9866151), and Android Developers, "Capture app screenshots for Google Play", both read on 2026-12-11. `RULES` in `playshot.py` encodes them. Update both together when Play changes a rule.
