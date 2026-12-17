# MAX OS — Android Emulator Preview 0.4.0

This project is an Android-hosted preview of the MAX OS experience. It installs as a selectable Home app and provides a MAX-style shell. It is **not yet a standalone mobile operating system** and does not replace Android's kernel, drivers, radio stack, lock screen, notification shade, or security model.

## Included in this preview

- MAX OS home screen with clock, date, app search, and installed-app grid.
- Configurable home widgets: clock, date, battery level, local notes, and quick actions.
- Built-in entry points for MAX Explorer (system document picker), Settings, MAX Defender, MAX Terminal, MAX Phone, and MAX AI.
- MAX AI connection screen for a user-supplied HTTPS API endpoint and bearer token.
- MAX Market and MaxGram preview entry points; these are UI placeholders and are not yet connected to a store or messaging backend.
- CI workflow that builds a debug APK and uploads it as a GitHub Actions artifact.

## Build

Requirements: Android SDK, Android platform 35, and JDK 17.

From this directory:

```sh
gradle assembleDebug
```

The APK is written to `app/build/outputs/apk/debug/app-debug.apk`.

## Install

Download the `MAX-Launcher-debug-APK` artifact from the latest successful **Build MAX Android Launcher** workflow run, extract the ZIP, and install `app-debug.apk` on an Android 8.0+ device. Android may ask you to allow installation from the app used to open the APK. Select MAX OS as the Home app when prompted.

## MAX AI API contract

The current client sends an HTTPS POST request with a JSON body containing `message`, and an `Authorization: Bearer …` header. It currently expects a JSON response with an `answer` string. This is a provisional client contract; it must be matched by the server implementation before MAX AI can work end-to-end. Keep production credentials out of source control.

## Current limitations

- MAX Market and MaxGram are not functional backend services yet.
- MAX ID, cloud sync, app installation/runtime, notifications, permissions center, and system-level settings integration are not implemented.
- The MAX AI screen is a configurable API client, not an offline model or a bundled AI engine.
- This Android build is an emulator/shell preview, not the independent GENE kernel. The x86-64 kernel is a separate experimental boot target.
