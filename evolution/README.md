# MAX Evolution — safe adaptive configuration prototype

This is the first reference implementation of the "living OS" idea. It is a developer-side prototype, not yet integrated into Android SystemUI, Android Framework, or a ROM.

## Current behavior

- Defines a shared system genome in `genome/core.gen`.
- Accepts only local, aggregated usage summaries supplied after opt-in.
- Produces bounded UI/power configuration proposals.
- Requires an explicit `approve` command before applying a proposal.
- Stores the previous configuration and supports rollback.
- Writes an append-only mutation history.
- Explicitly blocks changes to Defender/security policy, permissions, kernel and boot modules.

## Try it

From the repository root:

```bash
python3 evolution/engine.py status
python3 evolution/engine.py propose --usage examples/evolution-usage.json
python3 evolution/engine.py approve
python3 evolution/engine.py rollback
```

The example usage file is synthetic test data, not telemetry collected from a user.

## Roadmap

1. Port the proposal/approval model into a local Android service with opt-in controls.
2. Add aggregate-only metrics for widget use, launch frequency, battery impact and crashes.
3. Add A/B experiments for UI layouts with clear user-visible rollback.
4. Add device adapters for phone, tablet, desktop and watch; keep hardware-specific kernel/driver profiles separate.
5. Integrate with ROM OTA only after signed, reproducible builds and verified rollback are available.

No self-modifying kernel, automatic privilege escalation, silent collection, or unreviewed system updates are part of this design.
