# MAX Hub — application center and Android compatibility plan

**Status: design specification, not implemented.**

MAX Hub is the application manager for MAX OS. It must support native `.max` packages and provide a carefully separated route for Android APK compatibility. It must never silently claim that an APK has become a native MAX application when it is still running on Android compatibility services.

## 1. Product goals

- Discover, inspect, install, update, disable, and uninstall `.max` applications.
- Import APK files and produce a compatibility report.
- Convert assets and supported metadata into a native MAX project/package where a real port is possible.
- Offer an Android compatibility runtime where legally and technically available.
- Keep imported applications sandboxed and make permissions visible to the user.

## 2. APK import pipeline

1. **Input and provenance** — accept a user-selected APK or split-APK set; record its hash, package ID, version, signing-certificate fingerprint, and source. Never bypass Android signature checks or licensing.
2. **Static inspection** — parse the binary AndroidManifest.xml, resources, DEX files, ABI/native libraries, declared permissions, exported components, SDK levels, and dependencies. Do not execute the APK during inspection.
3. **Compatibility classification** — classify each feature as portable, needs a MAX implementation, requires Android framework services, requires Google Play services/proprietary service, uses unsupported native code, or is blocked by DRM/integrity policy.
4. **Porting/conversion** — convert only well-defined resources and metadata (icons, images, strings, layouts where semantics are understood). Generate a MAX project scaffold and a migration report. Do not mechanically translate arbitrary DEX bytecode into native MAX code.
5. **Build and signing** — compile a real MAX implementation against the MAX SDK, then package and sign it as `.max`. The output is a native port only if the Android-dependent code has actually been replaced or reimplemented.
6. **Fallback** — if the app needs Android APIs, offer the separate Android compatibility environment, if installed and supported. Otherwise explain why it cannot run.

### Conversion truthfulness

An APK is not a ZIP of interchangeable assets: it can contain DEX bytecode, Android framework calls, JNI libraries, Play Services dependencies, DRM, anti-tamper checks, and ABI-specific code. Renaming or repacking it does not convert it. A universal one-click converter for every APK is not technically realistic.

MAX Hub should display one of these outcomes:
- **Native MAX port** — rebuilt against MAX SDK; no Android runtime required.
- **MAX wrapper / Android-backed** — launches through Android compatibility; not a native port.
- **Partial migration** — assets and some UI metadata imported; developer work remains.
- **Unsupported** — blocked by missing APIs, architecture, proprietary services, DRM, or security constraints.

## 3. Security requirements

- Never auto-install or auto-run an imported APK.
- Parse untrusted archives with path traversal, duplicate-entry, decompression-bomb, and size limits.
- Run conversion tools in a resource-limited sandbox.
- Preserve source APK and hashes; do not strip signatures or modify app identity to evade checks.
- Request MAX capabilities explicitly; deny by default.
- Show a human-readable permission diff before install and on updates.
- Verify package signatures and update publisher identity.
- Do not promise compatibility with banking, DRM-protected, anti-cheat, or integrity-protected apps.

## 4. Core modules

- `hub-ui`: library, import wizard, reports, install/update screens.
- `apk-inspector`: safe manifest/resource/DEX/native-library inspection.
- `migration-engine`: deterministic extraction and supported transformations.
- `max-sdk`: native APIs and app templates.
- `maxpkg`: package creation, validation, signing, and verification.
- `compat-android`: optional isolated Android environment; separate from the native MAX runtime.
- `policy`: permission and capability decisions.

## 5. Milestones

1. APK metadata inspector that never executes input.
2. Compatibility report with a small, tested feature matrix.
3. Asset/resource importer and MAX project scaffold.
4. Native MAX SDK and a sample app rebuilt from source.
5. Optional Android compatibility environment research and prototype.
6. Store-like Hub UI only after install, signature, update, and sandbox services exist.

No milestone should be marked complete until it has tests and reproducible evidence.
