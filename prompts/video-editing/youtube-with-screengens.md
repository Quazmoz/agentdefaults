# Claude Code YouTube Edit With Generated Screens Prompt

## Purpose

A copy-paste invocation for a local YouTube edit that adds generated screens: HyperFrames graphics placed where the recording goes visually flat, where numbers come up, and where a complex idea needs a picture. It runs on the canonical Claude Code video-editing stack and adds a screen-planning pass plus rules for when to cut, punch in, fade, or dip to black. It does not change that stack's approval gates.

Run it from the AgentDefaults repository root so the `tools/video/` commands resolve. For an edit without the screen pass, use [`quick-youtube-edit.md`](quick-youtube-edit.md).

## Prompt

```text
Use the AgentDefaults Claude Code local video-editing stack:

- agents/claude-code-video-editor-agent.md
- skills/claude-code-video-editing.md
- config/video-editing/channel-style.md

This prompt adds a generated-screens pass to that stack. The stack's gates, privacy rules and truth rules still apply.

SOURCE FOLDER
<absolute path to the folder that holds the recordings>
<how the files relate: sequential stop/restart takes | synchronized camera + screen recording | separate clips | not sure, work it out>

ASSETS (optional)
<absolute paths screens may use: logo files, screenshots, a CSV of benchmark numbers, slide images. Or "none".>

GOAL
<topic, target length, audience, the one proof moment the hook must show>

RUN MODE
<attended | unattended overnight>
<show me the screen plan before building screens | build without showing me the plan>
<you may | may not render screens for the review cut before I approve the Studio previews>

SCREEN DENSITY
<light | medium | heavy>   (default: medium)
- light: numbers and complex explanations, plus static stretches longer than ~15 s
- medium: numbers, explanations, and static stretches longer than ~8 s
- heavy: also break up any static talking-head or idle-screen stretch longer than ~5 s
<optional no-go ranges, e.g. "nothing over the live demo at 3:10-4:30">

PRIVACY / PROHIBITED CONTENT
<none, or categories/context that must not appear, e.g. account data, credentials, a city, notifications. Do not paste secret values here.>

WHAT "GENERATED SCREEN" MEANS
A HyperFrames motion graphic authored locally for this video: a number callout, a chart, a step list, a flow diagram, a comparison card, a key-line text card, or a section title. It is not AI-generated video, images, avatars or voice. Any paid generation needs my explicit approval in this task.

WORKFLOW

1. Set up the project.
   - If SOURCE FOLDER contains raw/, use SOURCE FOLDER as the project $P. Otherwise create $P as a sibling folder named "<SOURCE FOLDER name>-edit" and point EDL sources at the recordings where they are. Never copy, move, modify, or write into SOURCE FOLDER.
   - Sources are the video files in SOURCE FOLDER (.mov .mp4 .m4v .mkv); skip hidden files. Order them by container creation_time, else by filename, then confirm the order from transcript continuity. Report the order you chose.
   - Run the skill's preflight, reuse installed tools and model caches, and record what is available in work/review-notes.md.

2. Probe and transcribe every source as the skill describes: edl.py probe, then parakeet_transcribe.py with one transcript per source.

3. Cut before covering. Write work/edit.json, resolve every `edl.py plan` warning, render renders/rough-v1.mp4, run `edl.py qc --frames`, and view the stills. Cut dead air, false starts and waiting that carry no speech or visual value: cutting a dull stretch beats covering it. Follow CUTS, FADES AND TRANSITIONS below for every seam. Run the privacy pass now if PRIVACY lists anything.

4. Lock the cut, then transcribe the rough render for output-time placement:
     python3 tools/video/parakeet_transcribe.py "$P/renders/rough-v1.mp4" -o "$P/work/transcripts/rough-v1.json"
   Use this transcript only to place and time screens on the output timeline. It is not an EDL source. If segments change later, re-render, re-transcribe, and re-time every screen.

5. Find screen moments. There are three triggers.

   a. LOW VISUAL ACTIVITY. List stretches with no scene change longer than the density threshold:
        R="$P/renders/rough-v1.mp4"; MIN=8   # 15 light, 8 medium, 5 heavy
        DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$R")
        ffmpeg -hide_banner -nostats -i "$R" -map 0:v:0 -vf "scale=320:-2,select='gt(scene,0.08)',showinfo" -f null - 2>&1 \
          | grep -o 'pts_time:[0-9.]*' | cut -d: -f2 \
          | awk -v min="$MIN" -v end="$DUR" 'BEGIN{p=0} {if ($1-p>=min) printf "%.2f-%.2f (%.1fs)\n", p, $1, $1-p; p=$1} END{if (end-p>=min) printf "%.2f-%.2f (%.1fs)\n", p, end, end-p}'
      These are candidates, not verdicts. For each one, view stills at its start, middle and end, and read what I say there. It qualifies when the picture adds little: a static talking head, an unchanged or idle screen, waiting on a load or build, a parked cursor while I explain. It does not qualify when the viewer needs to read the code, terminal or UI on screen, when it is the proof moment, or when a reaction or joke depends on my face.

   b. NUMBERS. Scan the rough-cut transcript (the pattern skips the timestamp prefix):
        python3 tools/video/edl.py transcript "$P/work/transcripts/rough-v1.json" \
          | grep -nEi '\] .*([0-9]|percent|hundred|thousand|million|billion|dollar|twice|double|half|times (faster|slower|more|less|cheaper))'
      Also read for comparisons with no digits, like "from minutes to seconds". A number qualifies when the viewer has to hold it, compare it, or feel its scale: prices, percentages, counts, durations, benchmarks, before/after values, ratings, sizes. A passing number ("I tried it twice") does not.

   c. COMPLEX EXPLANATIONS. Read the transcript for multi-step processes, architecture or data flow, cause-and-effect chains, comparisons between options, and concepts with several parts. It qualifies when a listener would struggle to keep the parts in their head.

   A number or explanation that falls inside a static stretch is the highest priority.

6. Write work/screen-plan.md before building anything, one row per screen:
     id | output in-out | trigger | what I say (short paraphrase + transcript time) | screen type | placement | exact on-screen text and numbers, each with its source | priority (must / should / nice)
   If RUN MODE says to show me the plan, stop here and wait for my OK.

7. Pick the screen type that fits what is said:
   - one key number: a big number callout or counter that lands on the spoken value
   - two to four numbers compared: a bar chart, or a before -> after card
   - change over time: a simple line or a step timeline
   - a process: numbered steps or a flow that builds as each step is spoken
   - architecture or data flow: a box-and-arrow diagram that builds in spoken order
   - options or tradeoffs: a two- or three-column comparison card
   - a static stretch with no number or structure: a key-line card (the point I am making, 8 words or fewer), a section title, or a "where we are" agenda. Never pure decoration.

8. Pick placement:
   - FULL FRAME (overlay with no box): the footage underneath carries no information. My voice keeps playing, because overlays are picture-only.
   - SIDE PANEL or CORNER (overlay with a box): the footage still matters. Place the screen only where the stills show empty space.
   - Never cover the UI, code, terminal output, metric or result being discussed, and never cover the proof moment.

9. Build screens with HyperFrames as skill section 6 describes.
   - Reuse first: approved patterns in channel-style.md, then `npx hyperframes catalog --query <chart | counter | list | diagram | flow | title | lower third>`.
   - Make one template per screen type and copy it for later screens of that type, so the whole video shares one visual system.
   - Use the Brand Tokens in channel-style.md when they are set. When they are unset, choose one restrained palette and type pairing for this video, use it on every screen, and label it provisional in review-notes.md. Do not write it to channel-style.md.
   - Time each build step to the word timestamps in the rough-cut transcript. Land each reveal on its word or up to ~0.2 s before it; Parakeet word starts can run up to ~0.3 s late.
   - Lint while authoring. Run `check --snapshots` as the final gate and view the snapshots, including one scaled to about 640 px wide to confirm the text reads on a phone.

10. Approve and render as a batch. Show me a contact sheet of every screen's snapshot with its plan id and preview URL. I approve all of them, or all except the ids I list. Render approved screens per the skill: `--format mov` for boxed overlays that need transparency, `--format mp4` for full-frame cards. Screens I have not approved follow RUN MODE: unapproved drafts if I pre-authorized that, otherwise placeholder rows in review-notes.md, and the cut renders without them.

11. Add each rendered screen to the EDL as "kind": "graphic" with at, duration, an optional box, and fade. Run `edl.py plan`, render renders/review-v1.mp4, run `edl.py qc --frames`, and view stills at the start and end of every screen, at every transition that is not a hard cut, and at a sample of seams. Re-run the step 5a command on review-v1.mp4 and list every static stretch still over the threshold in review-notes.md, with the reason it was left alone. If privacy is required, repeat the dense privacy sweep on this composited render.

12. Write captions (SRT) and work/review-notes.md as the skill describes.

CUTS, FADES AND TRANSITIONS
Know what the renderer does. Every segment seam in edl.py is a hard cut with a 10 ms audio micro-fade. There is no crossfade or dissolve between segments, so don't fake one. Overlays can fade (their `fade` ramps in and out by the same amount), audio items have fade_in and fade_out, and a segment `crop` gives a static punch-in. Every transition other than a hard cut needs a reason; if you can't state one, use a hard cut.

- Hard cut by default: removed pauses, retakes, tangents, and switches between camera and screen all get a plain cut.
- Cutting speech: cut at a sentence or clause end, inside the pause, as the skill describes. Never cut mid-word or mid-thought.
- Cutting screen recordings: cut on action. Leave on a click or keypress and come back where the result appears. Remove spinners, aimless scrolling and typing I talk over, but don't cut mid-scroll or mid-animation unless the next shot continues the motion.
- Let things land. Hold about 1 to 2 s after a result appears, a key number is said, or a joke lands before the next cut. Don't cut away from code or UI the viewer is still reading.
- Don't cut away proof. If I say something is fast, took a certain time, or happened live, keep the wait that shows it. If a long wait must be shortened, put the real skipped time on screen ("4 min skipped"), measured from the source timestamps.
- Jump cuts on a static talking head: several cuts in a row on the same framing look jumpy. In order of preference:
    1. hide the seam under a screen that is already planned there;
    2. alternate framing by giving every other segment a punch-in `crop` of about 110 to 115% (16:9 so it does not letterbox, even numbers, eyes in the upper third, no hands cut off mid-gesture);
    3. leave a plain jump cut, which is normal on YouTube when it only removes a pause.
  Cropping a 1080p source for 1080p output upscales it, so stay near 115% and check the still for softness; a 4K source can go further. A punch-in at a sentence boundary also refreshes a long talking-head stretch without a graphic.
- Zoom to read: when the UI or code being discussed is small, split the segment at the pause where that discussion starts and give the new segment a static 16:9 `crop` on that region. Check the stills to confirm nothing the narration points at falls outside the crop. A crop cannot animate, so don't plan a moving zoom.
- Screen entrances and exits: boxed screens get a `fade` of 0.15 to 0.3 s. Full-frame screens either hard cut in at the start of the idea and out at a sentence end, or use a `fade` of 0.3 s or less. Pick one style and use it for every full-frame screen in the video. Fades longer than about 0.5 s feel slow.
- Open on the hook with a hard cut: no fade-in from black and no logo sting before it.
- Dip to black only for a real break: a time jump, a new section after a long process, or a before/after reveal. Never between ordinary sentences. Use a black PNG overlay centered on the seam, with duration twice the ramp and `fade` equal to the ramp (0.25 to 0.4 s), and put the seam in a speech pause:
     ffmpeg -f lavfi -i "color=c=black:s=1920x1080" -frames:v 1 "$P/graphics/black.png"
     {"file": "../graphics/black.png", "at": <seam - 0.3>, "duration": 0.6, "fade": 0.3, "kind": "graphic"}
- End with a fade to black of about 0.5 to 0.8 s that starts after my last word, ending together with any music bed's fade_out. The overlay `fade` ramps back out, so it cannot end on black. Bake the ramp into a file that is longer than its placed duration (a file exactly as long runs out early and the last frame pops back), with the ramp a few frames shorter than the placed duration so the final frames are fully black. Match the output size and fps:
     ffmpeg -f lavfi -i "color=c=black:s=1920x1080:r=30:d=1.6" -vf "format=yuva444p10le,fade=t=in:st=0:d=0.7:alpha=1" \
       -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le "$P/graphics/end-fade.mov"
     {"file": "../graphics/end-fade.mov", "at": <program end - 0.8, rounded down to 2 decimals>, "duration": 0.84, "kind": "graphic"}
  The overlay must end just past the program end, or the last frame pops back to full brightness; `plan` rejects more than 0.05 s past it. Recompute it after any segment change.
- J and L cuts: when the picture should lead or trail the speech (show the result while I am still introducing it, or stay on it while I start the next sentence on camera), don't move a segment boundary into a word. Add an overlay of the other source's picture instead; overlays are picture-only and `start` sets the source time. Those frames may come from footage you cut, so view them first; the privacy rules apply to them.
- Music beds fade in and out over about 1 to 2 s, and change or stop at a section boundary, never mid-sentence.
- Record every transition that is not a hard cut in review-notes.md with its output time and reason.

TRUTH RULES FOR SCREENS
- Every word and number on a screen comes from what I say in the cut, what the footage shows, or an ASSETS file I refer to. Record the source of every number in screen-plan.md.
- Keep my precision and hedges: "about 40 percent" becomes "~40%". Never round up, extrapolate, or compute a total, average or percentage I did not state.
- Charts label their units, start bar axes at zero, and keep proportions true. If a chart needs a value I did not give, use a single-number callout instead, or leave a placeholder and ask me.
- Diagrams show only the parts and connections I describe, at the level of detail I describe.
- On-screen text never strengthens a claim: "faster" stays "faster" and does not become "10x faster".
- Spell product, repo, model and command names correctly. Use logos only from ASSETS or an official source with a usage basis; otherwise use text.
- A screen about an externally verifiable claim still follows the stack's evidence b-roll rules.

PACING RULES FOR SCREENS
- Real footage stays the backbone. Show my face or the real screen for the hook, the proof moment, results, reactions and the close.
- A screen stays up for its spoken span and at least 3 s, with about 1 s for every 3 to 4 words on it once it finishes building.
- Break a static stretch longer than ~20 s into two or three screens, or return to camera between them, rather than holding one card for 30 s.
- No more than ~30 s of back-to-back full-frame screens unless screen-plan.md marks that section as a deliberate explainer.
- Text stays short: 8 words or fewer per line, 3 lines or fewer, readable on a phone.
- Motion stays restrained, as channel-style.md asks: no constant motion, neon, glow or particles. Use quick ease-out entrances of about 6 to 12 frames, one build per idea, and no whoosh on every screen.

STOP
One broad pass plus one targeted QC/fix pass, then return the review render and notes.

FINAL NOTES
Report:
- source files and the order used, raw duration, review-render duration, and major cuts with output timestamps
- a screens table: id, output timestamps, trigger, type, placement, and status (approved / unapproved draft / placeholder)
- every on-screen number with the transcript time or asset it came from
- static stretches left uncovered, and why
- every transition that is not a hard cut (punch-ins, zoom crops, fades, dips, J/L overlays, the end fade), with output times and reasons
- the provisional palette and type, if one was used
- tools used or unavailable, the QC actually run, and the stills actually viewed
- privacy categories and ranges without sensitive values, and remaining manual-review items
```
