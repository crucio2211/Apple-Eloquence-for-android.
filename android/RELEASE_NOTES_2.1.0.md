# Apple Eloquence for Android 2.1.0

**Stable release — Android ARM64 (`arm64-v8a`)**

## Included changes

- Removed the duplicated settings that 2.0.0 showed in two places: the voice settings page no longer has its own number reading mode or camel-case switch.
- Number handling and camel-case splitting stay in the original Apple Eloquence text-processing section of the main settings screen, next to the existing number grouping control.
- Speech keeps using the automatic number reading mode internally, so nothing sounds different unless you change the text-processing options yourself.
- Everything else from 2.0.0 is unchanged: the ReLoq C 2.3.2 engine, automatic language switching, voice and equalizer pages, Direct Boot speech after a restart before the first unlock, regular-expression and NVDA dictionaries, and the in-app update checker.

## Updating from 2.0.0 or 1.2.6

The in-app update checker finds this release automatically. Version code 12010000 is higher than 2.0.0's 12000000 and 1.2.6's 11020006, the release asset keeps the same `apple-eloquence-android-arm64-<version>.apk` name, and this is a stable (non-prerelease) GitHub Release, so existing installations can update in place without uninstalling.

## Package details

| Item | Value |
|---|---|
| Application | Apple Eloquence |
| Version | 2.1.0 |
| Version code | 12010000 |
| Package | `org.reloq.tts` |
| ABI | `arm64-v8a` |
| Minimum Android | Android 8.0 (API 26) |
| Target Android | Android 15 (API 35) |

## Validation

The release workflow runs the version-ordering, update-metadata, settings, Direct Boot, translation, text-processing, language-routing, dictionary-feedback, native ARM64 build, APK signing, and package-verification checks before publishing the stable release asset.

This is a stable release, not the rolling `android-main` testing prerelease. The in-app update checker uses stable GitHub Releases only.
