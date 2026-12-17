# GENE — MAX OS evolutionary architecture

GENE is the working name for the MAX OS evolutionary layer. The target is an independent operating system, not an Android service or launcher add-on. Python files here are executable reference policy and tests; they are not yet a kernel, scheduler, driver stack, or bootable image.

## Three bodies, one genome

- PC: game/runtime compute, input devices, capture and streaming.
- Phone: communications, camera, companion control and network bridge.
- Watch: opt-in biometric and haptic sensor endpoint.

The shared genome describes capabilities and preferences, not identical binaries. Each body needs its own native kernel port, drivers, power model and hardware adapter. Device discovery uses authenticated peers and freshness windows; proximity alone never enables tournament restrictions. Cross-device genes must be signed, capability-declared, quarantined, validated and explicitly approved before activation. A gene package is configuration/data, never executable code.

## Esports phenotypes

- Max FPS: performance target within vendor thermal and power limits.
- Max stability: prioritize frame pacing and low frame-time variance.
- Max focus: allowlisted notifications and fewer interruptions.
- Max battery: energy-aware resource budgets.
- Training: opt-in session analytics and configuration comparisons.
- Road: connectivity and battery balance across mobile use.

Tournament mode requires explicit match confirmation. An authenticated PC + phone + watch quorum can select coordinated colony_tournament state; without quorum, the system uses a solo phenotype. The system never disables thermal safeguards, emergency alerts, security protections or vendor limits.

## Evolution mechanisms

1. Microevolution: aggregate, opt-in performance counters and user feedback.
2. Mesoevolution: compare UI/configuration candidates and suggest compositions.
3. Macroevolution: stage signed system/module updates with snapshots and verified rollback.
4. Dream cycle: run candidate configurations in an isolated simulator or VM while idle; never experiment on live kernel/boot state.
5. Immune memory: record crash signatures, bad configuration hashes and failed update IDs; quarantine matching candidates.
6. Resource metabolism: enforce per-module CPU/GPU/RAM/network/storage/power budgets. Resource pressure may throttle or pause a module, never delete user data.
7. Fossils / Red List: archive disabled modules and protect user-created modules from automatic cleanup.

## Run policy tests

    python3 -m unittest discover -s tests -p 'test_*.py' -v

## Current engineering boundary

The genome and phenotype policy are defined and tested as reference code. Native GENE kernel and scheduler, PC/phone/watch hardware ports, graphics/input/network drivers, secure boot, package manager, compositor, system settings, signed OTA, sandbox runtime, and device-specific builds remain separate platform work. No Android framework dependency is introduced by this architecture.
