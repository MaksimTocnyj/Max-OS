# MAX Evolution — safe adaptive configuration prototype

MAX Evolution is the adaptive-configuration engine for the MAX OS concept. The current implementation is a Python reference prototype; it is **not yet an Android service and is not integrated into a bootable ROM**.

## Implemented now

- Shared genome in `genome/core.gen`.
- Local-only, aggregate category counters; no message, photo, file, screen or location content.
- Explicit consent flag required on every analysis command.
- Bounded suggestions for launcher shortcuts and widget placement.
- Strict allow-list and type/range validation.
- Explicit approve or reject step; proposals never apply themselves.
- Atomic state-file writes, previous snapshot and rollback.
- Append-only JSONL history for approved, rejected and rolled-back changes.
- Kernel, boot, verified boot, radio, permissions and Defender policy are outside the mutation surface.

## Run locally

From the repository root:

```bash
python3 evolution/engine.py status
python3 evolution/engine.py propose --consent --usage examples/evolution-usage.json
python3 evolution/engine.py approve
python3 evolution/engine.py rollback
```

To discard a suggestion instead of applying it:

```bash
python3 evolution/engine.py reject
```

The example usage file contains synthetic sample counters only. No telemetry is collected by this repository. A future Android integration must include a visible opt-in screen, a pause/delete control, retention limits and a local-only data store.

## Architecture roadmap

1. **Android bridge:** implement a non-privileged local Android service and UI for consent, pending proposals, approval and rollback.
2. **Fitness evaluation:** measure task completion, app launch latency, battery impact, crash rate and explicit user feedback. Compare variants with controlled A/B tests; do not infer satisfaction from usage frequency alone.
3. **Phenotype adapters:** separate profiles for phone, tablet, desktop and watch. Share the genome schema, not hardware drivers or kernel binaries.
4. **Module composition:** allow only signed, declared-capability app/widget integrations; no runtime code injection or arbitrary module merging.
5. **ROM integration:** package the service as a normal system component only after reproducible builds, SELinux policy review, signed OTA and verified rollback are available.

## Release boundary

This prototype changes JSON configuration only. It does not tune Linux scheduling, rewrite Android Framework, modify kernel/boot partitions, install apps, or flash devices. Those require separate platform integration and device-specific validation.
