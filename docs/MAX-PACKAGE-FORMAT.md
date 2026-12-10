# MAX Application Package Format (.max)

Status: draft 0.1

## Purpose

A `.max` file is a ZIP container with a required UTF-8 JSON manifest at its root. The extension alone does not make a package executable. MAX Runtime must validate the archive, manifest, target ABI, permissions, and executable format before launch.

## Required layout

```
Hello.max
├── manifest.json
├── payload/
│   └── app.elf
└── assets/
    └── (optional resources)
```

## Manifest example

```json
{
  "format": "max",
  "format_version": "0.1",
  "app_id": "org.maxos.examples.hello",
  "name": "Hello MAX",
  "version": "0.1.0",
  "publisher": "MAX OS Example",
  "entry": "payload/app.elf",
  "abi": "max-native-x86_64",
  "permissions": [],
  "assets": "assets/"
}
```

## Validation requirements

- Reject absolute paths, parent traversal (..), duplicate paths, symlinks, and encrypted ZIP entries.
- Enforce limits for compressed size, expanded size, file count, and manifest size.
- Require the manifest fields and supported format version.
- Require the entry path to resolve to a regular file inside the archive.
- Verify executable architecture and ABI before loading.
- Treat all package content as untrusted input.
- Require a trusted signature for privileged distribution channels (signature scheme TBD).

## Runtime policy

The MVP runtime must not execute arbitrary host code. Native binaries are only loadable by a compatible MAX OS kernel/userspace ABI. Permissions are declarative metadata until a capability enforcement mechanism exists.

## Compatibility

The format is designed to be platform-neutral at the container level. Executable payloads remain ABI-specific; a future package may include multiple payload variants selected by the runtime.
