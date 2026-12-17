# MAX OS — native ROM track

This directory is the native Android firmware workstream. The existing `android-launcher/` project is only an optional companion app and must not be described as the operating system.

## Target device

- Xiaomi Redmi Note 13 Pro 5G
- Device codename: `garnet`
- Architecture: arm64
- SoC: Qualcomm SM7435-AB / Snapdragon 7s Gen 2
- Display: 1220x2712, 120 Hz AMOLED
- Device variants are separate targets (Global/EEA/India/other regions). Do not flash an image until the exact model and firmware region have been confirmed.

## Base and source strategy

Use a maintained AOSP-derived Android ROM base with working `garnet` device, kernel, vendor and hardware support. Keep the upstream device/vendor/kernel trees as separate pinned sources; do not copy proprietary firmware blobs into this repository unless redistribution is explicitly permitted. Track source revisions and required stock firmware versions.

Reference device documentation:
- LineageOS device guide: https://wiki.lineageos.org/devices/garnet/
- Device tree: https://github.com/xiaomi-garnet/android_device_xiaomi_garnet
- Kernel tree: https://github.com/xiaomi-garnet/android_kernel_xiaomi_sm7435

## MAX OS system layers

1. **AOSP base:** Android framework, ART, permissions, package manager, storage, networking and SELinux.
2. **Garnet hardware layer:** device tree, kernel, vendor interface, camera, audio, display, fingerprint, modem, Wi-Fi/Bluetooth, NFC, GPS and sensors.
3. **MAX SystemUI:** status bar, quick settings, notifications, lock screen, recents and navigation.
4. **MAX Settings:** system settings, privacy dashboard, app permissions, battery and update controls.
5. **MAX Security / Defender:** Play Protect-compatible app scanning integration, download/file reputation checks, user-consented VPN-based network protection, security dashboard and clear threat remediation. Never claim kernel-level protection without a tested privileged implementation.
6. **MAX Apps and services:** MAX ID, MAX AI, MaxGram, MAX Market, Explorer, Phone, Contacts, Messages and Browser.
7. **MAX personalization:** widgets, launcher, themes, icon packs, gestures, multi-window and accessibility.

## Build and release gates

- Pin base ROM, device, vendor and kernel revisions.
- Build in a reproducible Linux environment with documented disk/RAM requirements.
- Produce signed test images and checksums; keep test keys separate from release keys.
- Validate boot, encryption, calls/SMS, mobile data/5G, Wi-Fi, Bluetooth, GPS, NFC, cameras, audio, fingerprint, charging, thermal behavior, suspend and OTA.
- Never publish an image as installable until it passes device-specific checks.
- Never instruct flashing without confirming exact model/region, bootloader state, backup, rollback path and firmware prerequisites.

## Current status

Planning/source-integration stage. This repository does **not** yet contain a complete AOSP source checkout, a bootable garnet ROM, or tested flashable images. The Android launcher APK is not a ROM and cannot replace Android.
