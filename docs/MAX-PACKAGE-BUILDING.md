# Building MAX application packages

The draft `.max` format is a ZIP container. The builder and validator use only
Python's standard library and never execute package contents.

## Source directory

A package source directory must contain a root `manifest.json` and the file
named by its `entry` field. For example:

```text
hello/
├── manifest.json
└── payload/
    └── app.elf
```

## Build and validate

```sh
python3 tools/maxpkg_build.py examples/hello --output build/Hello.max
python3 tools/maxpkg_validate.py build/Hello.max
```

The example currently contains a manifest only, so add a compatible payload
before building it. The payload must be a real executable for a future MAX
runtime; the packaging tool does not compile it.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

## Security and scope

The builder rejects symlinks and unsafe paths and writes the archive atomically.
The validator checks container structure and limits. Neither tool authenticates
publishers, verifies signatures, checks the ELF ABI, installs apps, or executes
payloads. A successful validation means structurally valid only.
