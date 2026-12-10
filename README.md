# MAX OS

**MAX OS** is an experimental operating system project targeting x86-64 PCs first, with an ARM64 port planned for supported devices.

> Status: early development. This repository is a research and engineering prototype, not an installable daily-use operating system.

## Project goals

- Develop an independent kernel rather than using the Linux kernel.
- Establish a documented, versioned `.max` application package format.
- Build a small, auditable runtime for native MAX applications.
- Bring up hardware support incrementally, starting with QEMU x86-64.
- Explore ARM64 device support only where boot firmware, drivers, and device documentation permit it.

## Current milestone: 0.1 — kernel bring-up

The initial milestone focuses on a freestanding x86-64 kernel that can be built with a cross-compiler and booted through the Limine boot protocol in QEMU. Limine is a bootloader; it is **not** the MAX OS kernel.

### Repository layout

```
boot/                 Boot protocol configuration
kernel/               Freestanding kernel source
include/              Kernel headers
docs/                 Architecture and package specifications
tools/                Developer tools
examples/             Example MAX application manifests
```

## Build prerequisites

- x86_64-elf GCC toolchain (or a compatible freestanding cross-compiler)
- GNU Make
- NASM
- xorriso
- QEMU system emulator
- Limine bootloader files (see the build instructions in the repository as they are added)

## Safety

Do not flash experimental images to a personal phone or computer. Early kernels can crash, corrupt data, or fail to boot. Test in an emulator first. Phone support requires per-model boot-chain research, drivers, and signed/authorized installation paths.

## License

The project license will be selected before external contributions are accepted.
