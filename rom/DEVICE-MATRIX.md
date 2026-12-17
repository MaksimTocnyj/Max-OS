# MAX OS — multi-device support matrix

This matrix is intentionally evidence-based. A device is not "supported" because it shares a chipset or codename; it must have a matching device tree, kernel, vendor firmware, a successful build, and on-device validation.

## Status legend

- **Research** — hardware identity and upstream sources are being investigated.
- **Porting** — device-specific source integration is in progress.
- **Buildable** — reproducible ROM build completed for the exact model/region.
- **Boot-tested** — image booted and basic hardware validated on that exact model.
- **Release-ready** — full test matrix, rollback, OTA and signing checks passed.

## Current matrix

| Family / exact model | Codename | Region | Status | Notes |
|---|---|---|---|---|
| Redmi Note 13 Pro 5G, model 2312CRAD3C | garnet-family (China variant) | China hardware | Research | Owner's screenshot identifies this model. Do not cross-flash EEA/Global images. |
| Redmi Note 13 Pro 5G, model 2312DRA50G | garnet | Global / EEA variants | Research | Separate hardware SKU/firmware track; not interchangeable with 2312CRAD3C. |
| Redmi Note 13 Pro 5G, model XIG05 | garnet | Japan | Research | Separate regional SKU; requires its own validation. |
| Other Xiaomi / Redmi / POCO devices | per-device | per-region | Not started | Must be added individually after source and firmware audit. |
| Other Android manufacturers | per-device | per-region | Not started | No generic universal image is planned. |

## Release policy

No device may be marked Buildable, Boot-tested or Release-ready without recorded evidence: source manifest, build logs, artifact checksum, exact model/region, boot result and hardware test report. A successful build for one variant does not validate another variant.
