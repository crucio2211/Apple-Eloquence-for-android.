# Android release notes

## 2.1.0

- Removed the duplicate settings that 2.0.0 exposed in two places: the voice settings page no longer carries its own number reading mode or camel-case switch.
- Number handling and camel-case splitting now live only in the original Apple Eloquence text-processing section of the main settings screen, with the existing number grouping control.
- Speech keeps using the automatic number reading mode internally, so nothing changes audibly unless the text-processing options are changed.
- Published as `apple-eloquence-android-arm64-2.1.0.apk` with version code 12010000; in-place update from 2.0.0 and 1.2.6 is supported.

## 2.0.0

- Ported the ReLoq C 2.3.2 speech core and Android application into Apple Eloquence, the same engine revision as the current ReLoq C release.
- Added automatic language switching with a per-language base fallback for numbers, symbols, and unknown scripts.
- Added the new voice settings page with number reading modes, pitch decline control, volume gain, and per-language acoustic timing.
- Added the dedicated equalizer page, the battery optimisation permission prompt, and transient feedback when community dictionaries update.
- Kept the Apple Eloquence text pipeline: emoji names, number grouping, camel-case splitting, punctuation levels, symbol words, and regular-expression dictionaries.
- Kept NVDA-format personal dictionaries and the Direct Boot service, and extended the pre-unlock support to the voice data check activity.
- Moved the earlier number grouping setting aside during the first launch of 2.0.0 so the new number reading mode keeps its own meaning.
- Published as `apple-eloquence-android-arm64-2.0.0.apk` with version code 12000000; in-place update from 1.2.6 is supported.

## 1.2.4

- Restored Apple Eloquence branding throughout the Android launcher, app, and TTS service labels.
- Renamed the published ARM64 APK to `apple-eloquence-android-arm64-1.2.4.apk`.
- Preserved the Android package name and signing identity for in-place upgrades.
- Kept the Apple Eloquence name consistent across the launcher, app settings, TTS service, and localized UI.

## 1.2.3

- Added native words-per-minute speed control alongside the ECI speed scale.
- Added manual pitch selection in hertz while retaining the ECI pitch option.
- Added an optional equalizer with Balanced, Warm, Bright, Smooth, and Custom presets.
- Added five advanced parametric equalizer filters with frequency, gain, and bandwidth controls.
- Added optional scheduled stable-release checks and update notifications.
- Kept automatic update checks limited to published stable releases; prereleases and drafts remain excluded.
- Preserved EVDroid-compatible emoji, number, punctuation, camel-case, and regular-expression dictionary processing.
- Preserved the existing pronunciation dictionary manager and Android Direct Boot behavior.