# MAX OS — garnet device status and ROM readiness

**Status: research and source-integration only. No flashable MAX OS image exists.**

## Device identity from the owner's screenshots

| Field | Observed value |
|---|---|
| Marketing name | Redmi Note 13 Pro 5G |
| Model | 2312CRAD3C |
| Android codename | garnet (China hardware variant) |
| Current OS | HyperOS V816.0.6.HYPERVH |
| Android | 14 (UKQ1.231003.002) |
| Security patch | 2024-06-01 |
| Kernel | 5.10.198 |
| Storage | 512 GB |
| RAM shown by About screen | 16 GB |

The exact model code matters. Public device references identify 2312CRAD3C as a China-market hardware variant. It is not the same model identifier as the global/EEA 2312DRA50G.

## EEA requirement — do not cross-flash blindly

The current LineageOS installation guide for the global/EEA garnet variant lists exact supported models 2312DRA50G and XIG05, and separate required firmware versions for EEA and Global. The owner's 2312CRAD3C does not match that list.

Therefore:
- Do not flash EEA 2312DRA50G firmware, modem, boot, vendor_boot, dtbo, or ROM packages onto this device based only on the shared garnet codename.
- Do not relabel a China hardware variant as EEA.
- First follow the exact China-variant device documentation and verify partition layout, boot chain, firmware compatibility, modem/IMS, NFC, camera and vendor interfaces.
- An EEA locale, European apps, and a European UI can be delivered in MAX OS without cross-flashing incompatible regional firmware. A true EEA firmware conversion is a separate, unsupported-until-validated engineering task.

References:
- LineageOS global/EEA installation guide: https://lineageos.github.io/lineage_wiki/devices/garnet/install/variant1/
- LineageOS garnet variant selector: https://lineageos.github.io/lineage_wiki/devices/garnet/
- LineageOS build guide: https://lineageos.github.io/lineage_wiki/devices/garnet/build/variant1/

## Repository reality

The repository currently contains:
- android-launcher/: Android launcher APK project. It runs on Android and is not a ROM.
- services/max-ai/: MAX AI service prototype.
- kernel/main.c: a freestanding x86_64 bootstrap experiment, not the Linux 5.10 Android kernel and not a usable garnet kernel.
- rom/: planning documents only.

It does not contain a complete AOSP/LineageOS source checkout, a pinned garnet device tree/vendor tree, a built device kernel, a recovery image, or a flashable MAX OS ZIP.

## Target architecture

```text
MAX OS (product layer)
├── MAX SystemUI: status bar, quick settings, notifications, lock screen, recents
├── MAX Settings and Setup Wizard
├── MAX Home: launcher, widgets, gestures, themes
├── MAX Defender: app/file reputation + consent-based network protection
├── MAX Apps: Explorer, Phone, Contacts, Messages, Browser, Market
├── MAX Services: independent MAX ID, MAX AI, MaxGram, OTA
└── Android platform base (AOSP-derived)
    ├── Android Framework / ART / PackageManager / PermissionController
    ├── SELinux / Verified Boot integration / encryption
    ├── garnet device configuration and vendor interface
    ├── Qualcomm SM7435-AB hardware support
    └── Linux 5.10 device kernel + DTB/DTBO
        └── bootloader / firmware / partitions
```

## Release gates before any test flash

1. Confirm exact hardware variant and its matching stock firmware baseline.
2. Pin an Android base branch and exact device, kernel and vendor source revisions.
3. Build in a reproducible Linux environment; record manifest and commit hashes.
4. Build boot/recovery/vendor_boot/dtbo and ROM images appropriate to the exact partition layout.
5. Verify AVB/vbmeta, dynamic partitions, encryption and rollback strategy.
6. Boot in a controlled test environment/device with a full stock recovery path.
7. Test telephony (including VoLTE/VoWiFi), SMS, 5G/mobile data, Wi-Fi, Bluetooth, NFC, GPS, all cameras, audio, fingerprint, charging, thermal, suspend/resume and OTA.
8. Publish signed test artifacts and SHA-256 checksums only after successful device-specific validation.

**No end-user flashing instructions are authorized by this status document.**