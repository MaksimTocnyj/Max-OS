# MAX OS Roadmap

## Phase 0 — project foundation
- [x] Define independent-kernel direction
- [x] Define initial package-format goals
- [ ] Choose project license and contribution policy

## Phase 1 — x86-64 kernel bring-up
- [ ] Boot protocol integration
- [ ] Serial console and panic reporting
- [ ] Framebuffer console
- [ ] Physical memory manager
- [ ] Virtual memory manager
- [ ] Interrupt descriptor table and timer
- [ ] Basic heap allocator
- [ ] QEMU automated smoke test

## Phase 2 — userspace foundations
- [ ] Kernel/user privilege separation
- [ ] System call ABI
- [ ] Scheduler and process model
- [ ] ELF-based native executable loader
- [ ] Minimal userspace runtime

## Phase 3 — MAX application ecosystem
- [ ] Finalize .max container specification
- [ ] Package validator and inspection tool
- [ ] Signed package metadata
- [ ] Capability-based permissions
- [ ] MAX Runtime MVP
- [ ] Example application and SDK

## Phase 4 — devices and interface
- [ ] Input and display abstractions
- [ ] Desktop shell
- [ ] ARM64 virtual-machine target
- [ ] Hardware compatibility matrix
- [ ] Device-specific driver development

## Long-term targets (not guaranteed)
- [ ] Selected ARM64 development boards
- [ ] Selected Android phone models with documented boot support
- [ ] Apple hardware research, subject to platform and boot-chain restrictions

A checkbox is only marked complete after code and a reproducible test exist.
