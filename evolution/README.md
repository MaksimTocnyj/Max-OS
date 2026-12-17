# GENE — unified MAX OS evolution layer

GENE is the evolutionary and ecological architecture of an independent operating system. It is not an Android service, launcher skin or Android fork. The Python modules are reference policy and deterministic tests; they are not yet native kernel controls.

## Canonical design

The source of truth is `genome/core.gen` (schema v3): shared base genome, epigenetic profiles, evolution cycles, multi-objective fitness, resource budgets, colony sync and MAX AI policy. Devices share compatible signed declarative genes, not identical binaries.

## Implemented reference modules

- `engine.py`: microevolution proposals, allowlisted UI/power traits, owner approval, history and rollback.
- `ecology.py`: epigenetics, gene quarantine and transfer staging, symbiogenesis, apoptosis/fossils, Red List protection, metabolic allocation, Pareto frontier, dream cycle, hormesis, immune memory and presence beacons.
- `esports.py`: tournament, training and road profiles; authenticated PC/phone/watch quorum; confirmation and safety invariants.
- Root `API.py`: secure MAX AI advisory client. Configure `MAX_AI_TOKEN` and `MAX_AI_CHAT_URL`; remote URLs must use HTTPS. The model may explain and propose but cannot execute code or apply genome changes.

## Biological metaphor → engineering behavior

| GENE concept | Actual behavior |
|---|---|
| Epigenetics | Reversible profile expression; immutable base genome |
| Horizontal transfer | Signed declarative package, quarantine, ABI check, sandbox, approval |
| Symbiogenesis | New composite workflow; parent modules remain intact |
| Apoptosis / fossils | Archive module metadata and config; never erase user data |
| Immune memory | Quarantine known-bad signatures and roll back |
| Red List | Protect user-created and explicitly pinned modules |
| Quorum / pheromones | Short-lived authenticated presence/capability beacons; no raw sensor data |
| Metabolism | Deterministic resource budgets; throttle before pause |
| Dreams | Simulate candidates in isolation; propose, never auto-apply |
| Hormesis | Opt-in, bounded diagnostics only while idle and plugged in |
| Speciation | Work, Gaming, Tournament, Training, Road and Rest phenotypes |
| UI crossover / drift | Bounded candidate variants; disabled in tournament and accessibility-critical contexts |
| Pareto selection | Preserve speed, battery, privacy and reliability trade-offs |
| MAX AI | Advisory analysis only; deterministic validation and owner approval remain mandatory |

## Esports organism

- **Tournament:** stable frame pacing, configuration lock, allowlisted notifications, noncritical updates deferred.
- **Max FPS:** performance target bounded by thermal and power safeguards.
- **Max Stability:** minimize frame-time variance.
- **Max Focus:** reduce interruptions without suppressing emergency/accessibility alerts.
- **Training:** opt-in FPS, frame-time, ping, packet-loss, temperature and crash analytics; coaching after a session.
- **Body:** authorized watch metrics only; non-diagnostic prompts, no medical inference.
- **Colony:** PC compute, phone communications/capture and watch sensors cooperate only with authenticated peers and explicit match confirmation.

## MAX AI integration

`API.py` is a standard-library client for the MAX AI gateway documented in `docs/MAX-AI-GATEWAY.md`. It reads credentials from environment variables, enforces HTTPS for remote endpoints, limits input size and returns text. It never gives model output direct mutation or execution privileges.

Example:

```sh
export MAX_AI_TOKEN="your-rotated-secret"
export MAX_AI_CHAT_URL="https://your-private-gateway.example/v1/chat"
python3 -c 'import API; print(API.gene_advice("Review tournament phenotype"))'
```

Never commit a real token. A previously committed token must be revoked/rotated because Git history can retain it.

## Tests

```sh
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

## Not yet implemented

This code does not constitute a native kernel, scheduler, driver stack, package runtime, bootable image, production colony radio protocol or AI model. Those require native platform work, secure credential storage, cryptographic signing, sandbox enforcement and hardware validation. No Android framework dependency is introduced by this design.
