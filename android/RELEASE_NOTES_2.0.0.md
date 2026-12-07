# Apple Eloquence for Android 2.0.0

**Stable release — Android ARM64 (`arm64-v8a`)**

## Included changes

- Ported the ReLoq C 2.3.2 speech core and Android application, so the engine, dictionaries, and language handling match the current ReLoq C release.
- Automatic language switching with a base-language fallback for numbers, symbols, and unknown scripts.
- New voice settings page: number reading (value, digits, automatic), pitch decline, volume gain, pauses, and per-language acoustic timing.
- Dedicated equalizer page, battery optimisation prompt, and transient feedback when community dictionaries update.
- Apple Eloquence text processing is unchanged: emoji names, number grouping, camel-case splitting, punctuation levels, symbol words, and regular-expression dictionaries.
- NVDA-format personal dictionaries and the Direct Boot service are kept; the voice data check activity is now Direct Boot aware too, so speech works after a restart before the first unlock.
- The first launch of 2.0.0 moves the old number grouping value aside, so the new number reading mode and the text-processing options both keep their own settings.

## Updating from 1.2.6

The in-app update checker finds this release automatically. Version code 12000000 is higher than 1.2.6's 11020006, the release asset keeps the same `apple-eloquence-android-arm64-<version>.apk` name, and this is a stable (non-prerelease) GitHub Release, so existing installations can update in place without uninstalling.

## Package details

| Item | Value |
|---|---|
| Application | Apple Eloquence |
| Version | 2.0.0 |
| Version code | 12000000 |
| Package | `org.reloq.tts` |
| ABI | `arm64-v8a` |
| Minimum Android | Android 8.0 (API 26) |
| Target Android | Android 15 (API 35) |

## Validation

The release workflow runs the version-ordering, update-metadata, settings, Direct Boot, translation, text-processing, language-routing, dictionary-feedback, native ARM64 build, APK signing, and package-verification checks before publishing the stable release asset.

This is a stable release, not the rolling `android-main` testing prerelease. The in-app update checker uses stable GitHub Releases only.
