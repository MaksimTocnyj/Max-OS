# Building MAX OS (development stage)

## Current limitation

The current repository milestone compiles a freestanding kernel translation unit into an object file. It is **not yet a bootable image**: the architecture entry stub, linker script, bootloader configuration, and ISO assembly are still planned.

## Toolchain

Use a dedicated x86_64-elf cross-compiler. A host compiler may work for syntax checks, but the supported build uses a freestanding cross toolchain.

## Compile the current kernel object

```sh
make toolchain-check
make
```

The output is written to `build/kernel-main.o`.

## Clean

```sh
make clean
```

## Validate a .max package

The validator uses only Python's standard library and never executes package contents.

```sh
python3 tools/maxpkg_validate.py path/to/Application.max
```

A structurally valid archive is not necessarily trusted or safe. Signature verification, ABI validation, and runtime sandboxing are future milestones.
