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

The budget between screenshots is 15 calls to `ui`, `do`, `shot` or `adb`. After the guard refuses a step, choose a different planned shot. Relaunch with `open` only when it takes you toward that shot.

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

`playshot.py` checks size, format and count. You check content.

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

- **Sections:** use the ones the operator named. If none were named, run `grep -rl "android.hardware.type.watch" --include=AndroidManifest.xml .` in the app repository. A match means `wear`; otherwise use `phone`. Add `tablet`, `tv` or foldables only when asked.
- **Languages:** use the operator's list. If there is none, list the app's language folders with `ls */src/main/res | grep values-` and turn each into a Play code with this table. Always include `en-US`.

| Folder | Play code | Folder | Play code | Folder | Play code |
|---|---|---|---|---|---|
| `values` | `en-US` | `values-ja` | `ja-JP` | `values-tr` | `tr-TR` |
| `values-ar` | `ar` | `values-ko` | `ko-KR` | `values-uk` | `uk` |
| `values-de` | `de-DE` | `values-nl` | `nl-NL` | `values-zh-rCN` | `zh-CN` |
| `values-es` | `es-ES` | `values-pl` | `pl-PL` | `values-zh-rTW` | `zh-TW` |
| `values-fr` | `fr-FR` | `values-pt-rBR` | `pt-BR` | `values-it` | `it-IT` |
| `values-in` | `id` | `values-ru` | `ru-RU` | `values-hi` | `hi-IN` |
| `values-iw` or `values-he` | `iw-IL` | `values-sv` | `sv-SE` | `values-b+es+419` | `es-419` |
| `values-vi` | `vi` | `values-th` | `th` | `values-pt-rPT` | `pt-PT` |

For a folder that is not in this table, ask the operator for its Play code. Do not guess.

- **Latest code:** only if the operator asked, run `git pull --ff-only` in the app repository first. If it fails, stop and report the line.
- **APK:** use the operator's path. If none was given, run `./gradlew :app:assembleDebug` in the app repository; the APK is `app/build/outputs/apk/debug/app-debug.apk`. If the module is not `app`, find it with `ls */build.gradle*`. If the build fails, stop and report the last 20 lines.

### 2. Start the emulators

Start one emulator per section, plus extra ones of the same kind to share the languages:

```sh
PLAYSHOT avd wear wear-2 wear-3
```

They boot together. Expect one `READY` line for each. The first start can take 7 minutes. If `avd` prints `FAIL`, stop and report that line. Never kill emulator processes or restart adb yourself; other emulators may belong to someone else.

### 3. Capture the first language by hand

Use the first target of each section, in `en-US`:

```sh
PLAYSHOT app wear --apk APK --locale en-US --theme light
```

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
3. Capture: `PLAYSHOT shot wear PKG 01-live-meter --out OUT`. Name shots `01-name`, `02-name`, ... in the order Play should show them.
4. If you can view images, open the PNG and check the content rules. To redo a shot, reach the screen again and take it with the same name and `--replace`. The flow keeps only the last one.
5. If a search fails, use the visible controls listed in the result to choose your next step. Use a manual swipe to inspect unknown content or frame a shot.

Watch apps with a Tile also get a Tile shot. Find the Tile class with `grep -rn -B6 "BIND_TILE_PROVIDER" --include=AndroidManifest.xml .`. Take the `android:name` of that `<service>`. If it starts with a dot, put the module's `namespace` from `build.gradle` or `build.gradle.kts` in front, giving for example `com.example.app.tile.MyTileService`. Then:

```sh
PLAYSHOT shot wear PKG 07-tile --out OUT --tile com.example.app.tile.MyTileService
```

If a permission dialog blocks a shot, run `PLAYSHOT do wear tap Allow` once.

If the app asks you to sign in, pay, or enter real data, skip that screen.

### 4. Save the flow

```sh
PLAYSHOT flow wear --save OUT/wear.flow
```

Expect `PASS saved ...: N steps, M screenshots`. The flow is a text file of the steps that worked, which the operator can reuse for the next release.

### 5. Run every other language

One command does all of them, spread across the emulators:

```sh
PLAYSHOT run OUT/wear.flow --targets wear wear-2 wear-3 --locales ar de-DE es-ES fr-FR it-IT ja-JP --out OUT
```

- For phone and watch at the same time, pass both flows and all the targets: `PLAYSHOT run OUT/phone.flow OUT/wear.flow --targets phone wear wear-2 --locales ...`.
- A label from the first language is translated with the app's own strings, so `tap Hold reading` also works in French.
- A language that fails is retried once on its own. The last line says which languages finished.
- If a language fails twice, do not try to fix it by hand in that language. Put it under Not captured with its `FAIL` line, unless the failing line is wrong in every language. In that case fix the first language (step 3), save the flow again, and rerun only the failed languages with `--replace`.

### 6. Check

```sh
PLAYSHOT check OUT
```

Fix every `FAIL`: "has N images" means capture more screens; "mixes versionCodes" means rerun that language from one APK. Report every `WARN` and the `REVIEW` line.

### 7. Stop the emulators you started

```sh
PLAYSHOT stop wear wear-2 wear-3
```

Name only the targets you started. The tool never stops an emulator running a different device.

### 8. Commit (only when the operator asked)

If the operator asked for the screenshots in the app repository, `OUT` should be the folder they named there, such as `play-store/screenshots`. Commit only when every language finished and `check` prints no `FAIL`. If you are partly done or blocked, commit nothing and report. Stage only `OUT`: `git add OUT`. Commit with a message that says the images still need visual review, then push to the branch the operator named. Never stage other files.

### 9. Foldables (only when the operator asks)

```sh
PLAYSHOT avd foldable_1_1
PLAYSHOT app foldable_1_1 --apk APK --locale LOCALE --theme light
CAPTURE --serial emulator-5578 posture inner-1x1
CAPTURE --serial emulator-5578 capture inner-1x1 PKG 01-home --source-sha SHA --variant debug --locale LOCALE --theme light --output OUT/LOCALE/foldable
```

`SHA` is the output of `git -C /full/path/to/app/repo rev-parse HEAD`. `CAPTURE` prints the saved path, or a message on failure. Repeat on `foldable_4_3` (`emulator-5580`) with `inner-4x3` and `outer-10x16`. Navigate with `PLAYSHOT ui foldable_1_1` and `PLAYSHOT do foldable_1_1 tap Label`. `run` and `check` do not cover foldables.

## Not Covered

Chromebook, Android Automotive, Android XR, watch faces, feature graphics and app icons. Report these as not captured.

## Sources

Play Console Help, "Add preview assets to showcase your app" (answer 9866151), and Android Developers, "Capture app screenshots for Google Play", both read on 2026-12-11. `RULES` in `playshot.py` encodes them. Update both together when Play changes a rule.
