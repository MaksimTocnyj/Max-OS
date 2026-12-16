# MAX Launcher for Android — Preview 0.1

This is an Android home-screen launcher prototype for testing the MAX OS visual
direction on a real phone. It runs **on top of Android**; it is not the MAX OS
kernel, does not replace Android, and does not install a new operating system.

## Current features

- Can be selected as the Android Home app.
- Displays a MAX OS-styled home screen, live clock, and date.
- Lists launchable apps installed on the device.
- Opens selected apps and filters the app list as you type.
- Uses a translucent glass-like visual treatment with a non-blur fallback.

## Build an APK

Open the `android-launcher` directory in Android Studio (Giraffe or newer),
allow Gradle sync, then choose **Build → Build Bundle(s) / APK(s) → Build APK(s)**.

The debug APK is normally written to:

`app/build/outputs/apk/debug/app-debug.apk`

Alternatively, with Android SDK and JDK 17 installed:

```sh
gradle assembleDebug
```

## Install and select as Home

1. Transfer the debug APK to the Android phone and install it. Allow installation
   from that source if Android asks.
2. Press the Home button or use the system's default-app settings.
3. Choose **MAX Launcher** as the Home app.
4. To return to the previous launcher, open Android Settings → Apps → Default apps
   → Home app and select the original launcher. The exact menu labels vary by phone.

## Compatibility

- Minimum Android version: Android 8.0 (API 26).
- Target SDK: API 35.
- Designed as a generic Android launcher; device vendors may customize Home-app
  selection and package visibility behavior.
- No special permissions, root, bootloader unlock, or data wipe are required.

## Known limitations

This is an early launcher proof of concept, not a complete phone OS. It does not
replace Android system settings, lock screen, status bar, notification shade,
radio stack, drivers, or security model. It currently has no widgets, wallpaper
picker, app folders, gestures, app store, MAX account/sync, or .max runtime.
