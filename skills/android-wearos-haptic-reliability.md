# Android and Wear OS Haptic Reliability

## Purpose

Keep vibration cues reliable and well-prioritized in Android and Wear OS apps.

## Scope and routing

Load for Android/Wear OS vibration effects, timer completion, security alarms, sensor thresholds, notification-channel vibration and haptic regression/qualification work. Pair with the owning app's AGENTS.md, current source, and the Wear screen-edge/release skills when applicable. This is reusable guidance, not a product-wide mandate to add reminders. Current app contracts and platform documentation win.

## Classify the alert before editing

| Class | Default delivery and ownership |
| --- | --- |
| Interaction / preview | One brief touch-class cue, owned by the current interaction; never interrupt a more important alert merely for preview |
| Precision milestone / countdown | Run-scoped finite cue; deterministic priority for coincident boundaries; do not accumulate a late playback queue |
| Terminal completion | One finite cue; bounded opt-in or product-justified reminders, cancel on acknowledgment/stop/supersession |
| Persistent active alarm | Alert or alarm usage consistent with actual product and notification policy; bounded secondary watch reminders unless a genuine alarm contract explicitly requires otherwise |
| Environmental threshold | Observation-driven crossing/cooldown; default to suppressing sustained observations unless opted in; never imply certified measurements |
| Advisory / separation | Distinct event/channel/identity; do not turn a one-shot advisory into a persistent alarm by convention |

Preserve accessibility alternatives, explicit user choices and truthful alert claims. A submitted vibrator or notification request is not proof the user felt it.

## Hardware and platform compatibility

- Inspect minSdk, targetSdk, manifest, existing settings, hardware lookup, effect construction, and every caller/cancellation path. Resolve VibratorManager on API 31+, compatible Vibrator service otherwise; tolerate null, no actuator, binder/OEM exceptions and runtime policy denial.
- Guard capability probes as well as construction and playback. Probe primitive support; use a finite timing/amplitude waveform when primitives are unsupported. Use timing-only off/on fallback when amplitude control is unavailable or an explicit compatibility exception rejects the richer effect. Do not retry policy or permission denial.
- Validate timings and amplitude arrays: equal lengths, nonnegative durations, legal amplitudes, deliberate off/on gaps, finite total duration, repeat index -1 unless a genuinely persistent alarm contract requires a separately bounded stop policy.
- Classify attributes by actual use (touch, notification, alarm); gate VibrationAttributes APIs by platform level and use compatible AudioAttributes when needed. Never use bypass flags or alarm classification to evade DND or user notification/vibration choices.
- Prefer system notification delivery for notification-class events. Keep existing channel IDs and user settings. Channel behavior cannot be silently rewritten after creation; offer the real system settings surface when appropriate. New channel IDs require a migration/product decision, not a workaround for muted channels.

Official anchors: [Android haptic APIs](https://developer.android.com/develop/ui/views/haptics/haptics-apis), [VibrationEffect](https://developer.android.com/reference/android/os/VibrationEffect), [Vibrator](https://developer.android.com/reference/android/os/Vibrator), [notification channels](https://developer.android.com/develop/ui/views/notifications/channels). Recheck APIs against the app's actual SDK before changes.

## Identity, concurrency and lifecycle

- Define authoritative app state separately from playback. Every material alert has an event/run/session identity, owner token and explicit termination condition. A persisted claim is not a physical delivery receipt.
- Serialize effect admission, replacement and cancellation in one owner/lock. Check generation and expiration before any delayed callback. A stale service instance, preview cleanup or dismissed event cannot cancel a newer owner. If multiple completions share one actuator, preserve outstanding eligible owners or document a deliberate priority policy.
- Resolve overlaps explicitly: terminal/active alarm priority over incidental feedback; precision cues choose the correct current boundary rather than stacking missed cues. Use finite waveform tails only when compatible with all cancellation and priority requirements.
- On acknowledgment, disarm, stop, threshold exit, invalid data, or supersession, cancel the matching owned reminder. For cross-device alerts, validate authoritative installation/session/sequence; distinguish durable mirrored state from fresh live hints; duplicate/out-of-order delivery must not replay a stale alert.
- Define process-death semantics. Where duplicate vibration is worse than a missed alert, persist idempotent claim before requesting hardware; bound deduplication data and document privacy. Notification tags/IDs should identify logical events; only-alert-once is not durable idempotency after card dismissal. Ambiguous recovery may be silent; do not claim exactly-once physical delivery across a non-transactional OS boundary.
- Service destruction and process restoration must not create a second timer, revoke durable user settings or suppress unrelated playback. Use monotonic elapsed time for in-process cadence, validate boot epoch for persisted elapsed clocks, and handle wall-clock corrections for timestamped events.

## Battery and bounded reminders

Specify initial cue, maximum count, interval, duration, monotonic deadline, and owner. No catch-up bursts after suspension. Prefer finite hardware effects or a small cancellable coroutine within an already-active lifecycle; do not add polling, wake locks, exact alarms or foreground services solely for convenience. Observation-driven environmental reminders must require a new valid measurement and respect cooldown, threshold, stale-data and stop states. Assess screen-off behavior and thermal/battery cost on real hardware.

## Verification and release gate

Use deterministic fake elapsed clocks, fake hardware and identity tests for waveform alignment, finite duration, overlapping/different dismissal order, stale cancel/expired tokens, rapid restart, unsupported amplitude/primitive fallback, exceptions, revocation, duplicate/reordered delivery, process recovery, notification acknowledgment, quiet hours/cooldown edges, sustained invalid observations and reminder expiry. Test actual app state progression even when haptics fail.

Run applicable Gradle build, lint, unit and instrumentation tests; record exact candidate SHA and actual results. On at least Pixel Watch and Galaxy Watch where supported, test recognizable cue rhythms/intensity, weak/no amplitude control, screen off, DND and channel settings, notification dismissal, teardown, reconnect, process kill and restart, and battery/thermal behavior. If settings/UI change, verify 192dp round, larger round and repository font-scale matrix. Emulator vibration cannot prove physical perception. Keep device evidence and app-specific behavior in the app repository; never claim RELEASE-QUALIFIED with open applicable gates.
