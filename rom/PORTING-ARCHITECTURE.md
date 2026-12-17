# MAX OS — device porting architecture

## Product strategy

MAX OS is an AOSP-derived Android distribution with a shared product layer and independent hardware ports. The goal is broad device coverage without pretending that one binary can run on every phone.

## Layered source structure

```text
max-os/
├── manifests/
│   ├── maxos-android.xml          # pinned Android/ROM source manifest
│   └── devices/                   # per-device manifest fragments
├── product/
│   ├── common/                    # shared packages, defaults, overlays
│   ├── systemui/                  # MAX SystemUI integration
│   ├── settings/                  # MAX Settings integration
│   └── apps/                      # MAX first-party apps
├── devices/
│   ├── xiaomi/
│   │   ├── garnet/                # common device config only where valid
│   │   ├── garnet-eea/             # separate variant config if required
│   │   └── garnet-cn/             # separate variant config if required
│   └── <vendor>/<codename>/       # one port per device family
├── kernels/
│   └── <vendor>/<platform>/       # pinned Linux kernel source per platform
├── vendor/
│   └── <vendor>/<device>/         # proprietary blobs; respect redistribution terms
├── build/
│   ├── targets/                   # explicit product/variant targets
│   └── ci/                        # build, lint, artifact and checksum jobs
├── release/
│   ├── signing/                   # no private release keys in git
│   └── ota/                       # update metadata and rollback policy
└── validation/
    ├── hardware-matrix.md
    └── device-reports/
```

This is the intended organization. Directories are added only when their source and build integration exist; empty placeholders must not be presented as working ports.

## Kernel policy

For Android phones, MAX OS uses the Linux kernel and device-specific kernel configuration, device tree, modules and vendor interfaces required by that hardware. The independent experimental kernel under `kernel/` is a separate research project and is not the kernel for Android phone ports.

Kernel work per device must:
1. Start from the correct upstream/OEM kernel lineage and exact firmware baseline.
2. Pin source commit, defconfig, toolchain, clang version and required patches.
3. Preserve SELinux, Android binder/ashmem or current equivalents, cgroups, namespaces, fscrypt and verified boot requirements.
4. Build kernel, modules, DTB/DTBO and boot image for the exact partition layout.
5. Test boot, suspend/resume, thermal, charging, camera, audio, modem, Wi-Fi, Bluetooth and storage.
6. Never claim security fixes or performance gains without test evidence.

## Device onboarding gates

1. Confirm exact model number, region, SoC, bootloader and partition layout.
2. Find maintained device tree, kernel source and compatible vendor firmware.
3. Audit licenses and proprietary blob redistribution constraints.
4. Create a pinned manifest and reproducible build target.
5. Build without flashing; publish logs and SHA-256 for review.
6. Boot-test with a verified stock rollback path.
7. Run the full hardware, encryption, OTA and safety test suite.
8. Promote status in `DEVICE-MATRIX.md` only with evidence.

## Safety and compatibility

- Never cross-flash between regional variants based only on a shared marketing name or codename.
- Never ship generic boot/vendor_boot/dtbo/vbmeta images across devices.
- Do not unlock bootloaders or wipe user data without an explicit user decision and verified backup.
- Release images only for exact tested model identifiers.
