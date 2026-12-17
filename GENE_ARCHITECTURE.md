# GENE — Unified Living OS Architecture

**Project:** MAX OS / GENE  
**Design principle:** one shared, versioned genome; multiple native device bodies; context-dependent phenotypes; reversible evolution under explicit owner control.

GENE is an independent OS architecture. It is not an Android service, launcher skin, or Android fork. A phone, PC and watch do not run identical binaries: they share compatible genome metadata and signed gene packages while each has a native kernel, hardware abstraction, drivers, scheduler, compositor and power model.

## 1. Superorganism topology

```text
                   GENE GENOME REGISTRY
       immutable base + signed genes + phenotype profiles
                             |
                 EVOLUTION / SELECTION ENGINE
      epigenetics · Pareto fitness · dreams · immune memory
                             |
             authenticated colony protocol
             /              |              \
        GENE PC          GENE MOBILE       GENE WATCH
     compute/GPU        interface/radio    sensors/haptics
     game/stream        camera/identity    health signals
             \              |              /
                shared policy + sync state
```

Device roles are capability-based, not hardcoded assumptions. The PC may offer compute, GPU, storage and capture; mobile may offer camera, communications and connectivity; watch may offer low-power sensors and haptics. Devices advertise capabilities, not private telemetry.

## 2. Genome, genes and epigenetics

A gene is a signed declarative package: stable ID, semantic version, ABI, dependencies, capabilities, resource envelope, configuration schema, provenance and rollback metadata. The genome registry stores the canonical set. Epigenetics changes *expression* by selecting a phenotype; it does not rewrite the base genome.

Built-in niches: Work, Gaming, Tournament, Training, Road and Rest. Profiles are policies over module traits, resource budgets, notification rules and UI composition. Context switches are reversible and user-visible. Safety genes (secure boot, Defender, permissions, thermal guards, emergency alerts, identity and user-data integrity) are non-mutable.

## 3. Evolution timeline

- **Microevolution (daily):** aggregate opt-in counters, launch patterns, frame-time/ping/packet-loss metrics, resource pressure and user feedback. Produce bounded, explainable proposals.
- **Mesoevolution (weekly):** compare UI variants, propose widget placement and symbiotic composites, compute Pareto candidates. No automatic deletion or silent replacement.
- **Macroevolution (release/monthly):** signed system images, staged rollout, snapshot, health checks and verified rollback. Kernel/driver changes require platform-level build, signature and boot validation; never generated live on a user's device.
- **Dream cycle (idle/night):** replay traces and test candidate configurations in a VM/simulator/sandbox. A successful dream produces a reviewable proposal, never a live kernel mutation.
- **Hormesis (weekly):** optional bounded diagnostics only while idle and externally powered. Never drain battery, exceed thermal limits or stress user data.

## 4. Ecology of modules

- **Metabolism:** per-module CPU/GPU/RAM/cache/storage/network/sensor/power budgets. Priority allocation can throttle or pause work; it never destroys data.
- **Trophic chain:** UI modules consume user events; services consume compute and memory; hardware drivers expose measured capabilities. Resource priority is explicit and inspectable.
- **Apoptosis/fossils:** unused modules may be archived after notice and retention period. User data is never removed. Red-List modules and user-created modules are protected. Restore revalidates signature, ABI and dependencies.
- **Symbiogenesis:** two or more modules can propose a new composite phenotype with declared capabilities and shared workflow. Parent modules remain intact until user-approved migration and rollback window expiry.
- **Genetic drift:** cosmetic exploration only, bounded, reversible, disabled during tournament/critical workflows and never changes accessibility or safety preferences.
- **Immune memory:** persist crash signatures, bad gene hashes, incompatible ABI combinations and failed update IDs. Known-bad candidates are quarantined and last-known-good state restored.

## 5. Horizontal gene transfer and colony sensing

Peers discover each other through authenticated local transports (BLE, Wi-Fi Direct or local network). Short-lived signed presence beacons advertise device ID, capabilities, battery/availability class and busy/idle state. No continuous raw sensor broadcast.

Transfer pipeline: authenticate peer → verify signature/provenance → check ABI/dependencies/capabilities → quarantine → static analysis and sandbox test → owner approval → staged activation → health monitoring → rollback on regression. Gene packages are declarative; executable code requires a separate signed software-install path.

A quorum means fresh, authenticated devices with distinct form factors/capabilities. Quorum may suggest a colony phenotype, but never silently starts tournament mode or transfers private data. If peers disappear, the device degrades gracefully to a solo phenotype.

## 6. Fitness and Pareto selection

There is no universal "best OS". Candidate configurations are evaluated on a multi-objective vector:
- performance: FPS, frame-time variance, latency;
- reliability: crashes, failed updates, recovery time;
- energy: joules/session, battery drain and thermal headroom;
- privacy: data leaving device, permission surface;
- usability: task completion and explicit user feedback.

The engine maintains a Pareto frontier. It does not collapse all values into one score or infer health/skill from biometrics. The owner chooses the niche; hard safety constraints are never traded away.

## 7. Esports organism

Tournament phenotype: lock configuration, pause noncritical updates, apply allowlisted notifications, prioritize stable frame pacing and freeze exploratory mutations. Max FPS remains inside vendor thermal/power limits. Training phenotype collects opt-in session metrics and offers post-session analysis. The Body module may read authorized watch data and present non-diagnostic prompts; it never predicts a percentage loss of reaction or makes medical claims. PC handles game/stream analytics, phone handles comms/capture, watch supplies opt-in sensor/haptic signals.

## 8. Security and privacy invariants

1. Telemetry off by default; local aggregation and short retention by default.
2. Explicit per-category consent and one-tap pause/export/delete.
3. No biometric inference, covert tracking or sale/sharing of raw signals.
4. No automatic execution of transferred genes.
5. No mutation of kernel, boot, security, permissions, thermal guards or identity.
6. Every activation is signed, staged, health-checked and rollback-capable.
7. User data and Red-List modules are never garbage-collected automatically.
8. Emergency, accessibility and user-allowlisted alerts override focus profiles.



## 8A. Unified evolutionary genome and MAX AI

The complete design combines the original genome/mutation model with the ecology and esports model. The canonical schema is `genome/core.gen` (schema v3): immutable base genome, epigenetic contexts, evolution cadence, multi-objective fitness, resource ecology, colony protocol and AI safety policy. A phenotype changes gene expression without rewriting the base genome.

The implementation is deliberately layered:
- `evolution/engine.py`: bounded, explainable, owner-approved configuration mutations and snapshot rollback.
- `evolution/ecology.py`: epigenetic expression, quarantined transfer, symbiogenesis, fossils/Red List, metabolic budgets, Pareto selection, dream-cycle decisions, hormesis, immune memory and privacy-minimal colony beacons.
- `evolution/esports.py`: tournament/training/road phenotype policy and authenticated multi-device quorum.
- `API.py`: MAX AI advisory client. It reads `MAX_AI_TOKEN` and `MAX_AI_CHAT_URL` from environment variables, requires HTTPS for remote endpoints, and returns text proposals only. The AI cannot apply mutations, execute generated code or alter protected capabilities.

MAX AI receives only the context explicitly passed by the caller. Telemetry and biometric information are not automatically attached. The AI is a reasoning/advisory organ, not the genome authority. Its output must be validated by deterministic policy code and approved by the owner.

Run all policy tests:

```sh
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

Security note: API credentials must never be committed. If a token was ever committed, deleting the current file is not enough because Git history retains earlier versions; revoke/rotate the credential at its provider and use an environment variable or secret manager.

## 9. Implementation roadmap

| Stage | Deliverable | Exit condition |
|---|---|---|
| A | Genome schema, policy engine, test suite | deterministic tests + schema validation |
| B | Native GENE microkernel/monolithic-kernel decision, boot chain | boots in emulator with memory/process isolation |
| C | Capability model, IPC, package runtime, sandbox | adversarial isolation tests |
| D | PC hardware port + graphics/input/network drivers | repeatable boot and hardware test matrix |
| E | Mobile port + radio/camera/power drivers | signed image, recovery and update path |
| F | Watch low-power body | sensor permission, battery and reconnect tests |
| G | Colony protocol + transfer quarantine | authenticated interoperability and rollback tests |
| H | UI, store, apps, settings, Defender, MAX ID | end-to-end user workflows |
| I | Esports tools + evolution dashboard | tournament soak tests and measurable frame pacing |

## 10. Current implementation boundary

The repository currently contains a Python reference evolution engine, genome metadata and esports/ecology policy primitives with unit tests. These validate decision logic; they are not a running native kernel, a driver stack, a bootable image, a functioning peer radio protocol or a deployed phone/PC/watch OS. Those require platform-specific native engineering and hardware validation.
