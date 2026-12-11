# Play Store Screenshot Capture

## Purpose

Capture Google Play screenshots of an app's real UI on Android emulators. Every step is one command. The tool `playshot.py` starts the right emulator, cleans the status bar, and checks Play's size and format rules, so the model never has to work out pixels, serial numbers or Play limits.

Written for small local models. Use it with [`../agents/play-store-screenshot-agent.md`](../agents/play-store-screenshot-agent.md).

## Words Used Below

Replace these placeholders in every command. Write full paths; shell variables do not carry over between commands.

| Word | Replace with |
|---|---|
| `PLAYSHOT` | `python3 /full/path/to/agentdefaults/tools/android-play-screenshots/playshot.py` |
| `CAPTURE` | `python3 /full/path/to/agentdefaults/tools/android-foldable-capture/capture.py` (foldables only) |
| `SECTION` | `phone`, `tablet`, `wear` or `tv` |
| `PKG` | app package, from the `READY` line of the `app` command |
| `OUT` | output folder from the operator, outside the app repository |
| `LOCALE` | Play language code: `en-US`, `de-DE`, `fr-FR`, `es-419`, `pt-BR`, ... |

Read only the first word of each result:

- `READY` or `PASS`: go on.
- `WARN`: note it in the report and go on.
- `REVIEW`: a human must look at the images before upload. Report it.
- `FAIL`: read the rest of the line and fix that one thing. If the same command fails twice, stop and report.

`PLAYSHOT adb ...` prints adb's own output instead. It failed only if it prints `FAIL`.

## Play Rules

`playshot.py` enforces the size, format and count rules. You only check content by eye.

| Section | Emulator | Image | Count per locale |
|---|---|---|---|
| `phone` | `medium_phone`, `emulator-5570` | 1080x2400 | 2-8; 4 or more for Play promotion |
| `tablet` | `medium_tablet`, `emulator-5572` | 2560x1600; one set fills the 7-inch and 10-inch slots | 4-8 |
| `wear` | `wearos_large_round`, `emulator-5574` | 454x454, exactly square | 1-8 |
| `tv` | `tv_1080p`, `emulator-5576` | 1920x1080 | 1-8 |
| foldable | `foldable_1_1` (`emulator-5578`) and `foldable_4_3` (`emulator-5580`) | `CAPTURE` checks these; see step 8 | 3-8, at least one each of 1:1, 4:3 and 10:16 |

Every image must be a 24-bit PNG with no transparency and at most 8 MB. The tool converts and checks this.

Content rules. Check each image yourself:

1. Show the real app screen. Do not add text, frames, arrows or graphics. Do not edit the PNG.
2. Nothing covers the app: no system dialog, keyboard, toast, notification, error, or loading spinner.
3. The screen has content. Avoid empty lists and "no data yet" screens unless the operator asked for them.
4. No text is cut off by the screen edge. On a round watch, scroll until no line runs into the edge.
5. No personal data: no real names, emails, phone numbers, addresses, or account details.
6. The first image shows the app's main value, not its settings.

## Steps

### 1. Pick sections

Use the sections the operator named. If none were named, run these in the app repository:

```sh
grep -rl "android.hardware.type.watch" --include=AndroidManifest.xml .
grep -rl "android.software.leanback" --include=AndroidManifest.xml .
```

- A match for the first: add `wear`.
- A match for the second: add `tv`.
- A phone module (usually `app/`) without the watch feature: add `phone`.
- Add `tablet` or foldable only when the operator asks.

### 2. Start the emulator

```sh
PLAYSHOT avd SECTION
```

Expect `READY SECTION avd=... serial=emulator-NNNN`. The first start can take up to 7 minutes. If it fails with "No installed system image", stop and report that line. Do not install SDK packages.

### 3. Get the APK

Use the APK path the operator gave. If none was given, build a debug APK in the app repository:

```sh
./gradlew :app:assembleDebug
```

The APK is `app/build/outputs/apk/debug/app-debug.apk`. If the module is not `app`, list modules with `ls */build.gradle*` and use that name. If the build fails, stop and report the last 20 lines.

### 4. Open the app

```sh
PLAYSHOT app SECTION --apk /full/path/app-debug.apk --locale LOCALE --theme light
```

Expect `READY SECTION package=PKG versionCode=N ...`. Copy `PKG` from that line. Use `--theme dark` only when the operator asks for dark screenshots.

If a permission dialog appears, tap its allow button once:

```sh
PLAYSHOT tap SECTION "Allow"
```

If the app asks you to sign in, pay, or enter real data, stop and report. Do not make up accounts.

### 5. Go to a screen

See what is on screen. Each line is a label and its tap position:

```sh
PLAYSHOT ui SECTION
```

| Action | Command |
|---|---|
| Tap a label | `PLAYSHOT tap SECTION "Label"` |
| Tap a position | `PLAYSHOT adb SECTION shell input tap X Y` |
| Back | `PLAYSHOT adb SECTION shell input keyevent BACK` |
| Scroll down, phone | `PLAYSHOT adb phone shell input swipe 540 1800 540 700 300` |
| Scroll down, tablet | `PLAYSHOT adb tablet shell input swipe 1280 1200 1280 500 300` |
| Scroll down, watch | `PLAYSHOT adb wear shell input swipe 227 380 227 80 300` |
| Move on TV | `PLAYSHOT adb tv shell input keyevent DPAD_DOWN` (or `DPAD_UP`, `DPAD_LEFT`, `DPAD_RIGHT`, `DPAD_CENTER` to select) |
| Open a deep link the operator gave | `PLAYSHOT adb SECTION shell am start -W -a android.intent.action.VIEW -d "LINK" PKG` |

Run `ui` again after each action to confirm the screen changed. If `ui` prints no labels, the screen is drawn without text labels. Tap by position only if you can see the image; otherwise stop and report.

### 6. Capture

```sh
PLAYSHOT shot SECTION PKG 01-home --out OUT
```

Expect `PASS OUT/LOCALE/SECTION/01-home.png WIDTHxHEIGHT versionCode=N`.

- Name each shot with two digits, a dash and a short name: `01-home`, `02-history`, `03-settings`. Play shows them in name order.
- If you can view images, open the PNG and check the content rules. If one fails, fix the screen and run the same `shot` command with `--replace`.
- Use `--replace` only for a shot you took in this run. Never replace files that were there before you started.

### 7. Wear Tile (watch apps with a Tile)

Play recommends a Tile screenshot when the app has one. Find the Tile service in the watch manifest:

```sh
grep -n -B6 "androidx.wear.tiles.action.BIND_TILE_PROVIDER" --include=AndroidManifest.xml -r .
```

Take the `android:name` of that `<service>`. If it starts with a dot, such as `.tile.MyTileService`, put the module's `namespace` (from its `build.gradle` or `build.gradle.kts`) in front: `com.example.app.tile.MyTileService`. That is `TILECLASS`. Then show the Tile and capture it:

```sh
PLAYSHOT adb wear shell am broadcast -a com.google.android.wearable.app.DEBUG_SURFACE --es operation add-tile --ecn component PKG/TILECLASS
PLAYSHOT adb wear shell am broadcast -a com.google.android.wearable.app.DEBUG_SYSUI --es operation show-tile --ei index 0
PLAYSHOT ui wear
PLAYSHOT shot wear PKG 05-tile --out OUT --tile
```

`ui` must show the Tile's own text before you run `shot`. Use `--tile` only for this shot.

### 8. Foldables (only when the operator asks)

```sh
PLAYSHOT avd foldable_1_1
PLAYSHOT app foldable_1_1 --apk /full/path/app-debug.apk --locale LOCALE --theme light
CAPTURE --serial emulator-5578 posture inner-1x1
CAPTURE --serial emulator-5578 capture inner-1x1 PKG 01-home --source-sha SHA --variant debug --locale LOCALE --theme light --output OUT/LOCALE/foldable
```

`SHA` is the output of `git -C /full/path/to/app/repo rev-parse HEAD`. `CAPTURE` prints the saved path on success and a message on failure. Then do the same with `foldable_4_3` on `emulator-5580`, once with posture and category `inner-4x3` and once with `outer-10x16`. Navigate with `PLAYSHOT ui foldable_1_1` and `PLAYSHOT tap foldable_1_1 "Label"` (use `foldable_4_3` on the second emulator). `PLAYSHOT check` does not count foldable sets. Confirm yourself that `OUT/LOCALE/foldable` has 3-8 images with at least one in each of `inner-1x1`, `inner-4x3` and `outer-10x16`.

### 9. Repeat

- Another screen: steps 5 and 6.
- Another locale: run step 4 with `--package PKG` instead of `--apk`, and the new `--locale`. Then steps 5 and 6. Use the same names (`01-home`, ...) so each locale's set has the same order.
- Another section: steps 2 to 6.

### 10. Check and finish

```sh
PLAYSHOT check OUT
```

- Fix every `FAIL`. "has N images" means capture more screens. "mixes versionCodes" means recapture that set from one APK.
- Stop every emulator you started: `PLAYSHOT stop SECTION`.
- Report in the agent's output format. Include every `PASS`, `WARN` and `REVIEW` line from `check`.

## Not Covered

Chromebook, Android Automotive and Android XR screenshots, watch faces, feature graphics, and app icons. Report these as not captured.

## Sources

Play Console Help, "Add preview assets to showcase your app" (answer 9866151), and Android Developers, "Capture app screenshots for Google Play". Both were read on 2026-12-11. `playshot.py` encodes the rules and cites the same pages. When Play changes a rule, update `RULES` in `playshot.py` and this table together.
