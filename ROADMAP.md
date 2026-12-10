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
- [ ] Local IPC and service manager

## Phase 3 — MAX application ecosystem
- [ ] Finalize .max container specification
- [ ] Package validator and inspection tool
- [ ] Signed package metadata
- [ ] Capability-based permissions
- [ ] MAX Runtime MVP
- [ ] Example application and SDK
- [ ] MAX Hub package manager core

## Phase 4 — APK migration and compatibility
- [ ] Safe APK metadata inspector (no execution)
- [ ] APK compatibility report and feature matrix
- [ ] Asset/resource importer and MAX project scaffold
- [ ] Native porting SDK and documentation
- [ ] Optional Android compatibility runtime research
- [ ] Hub UI for import, install, update, and reports

## Phase 5 — Android desktop experience
- [ ] MAX Desktop launcher prototype running on Android
- [ ] App drawer, widgets, settings, and file browser
- [ ] Host Android app launching integration
- [ ] MAX runtime integration where technically supported

## Phase 6 — virtual machine and devices
- [ ] QEMU x86-64 guest boot
- [ ] Virtual disk, display, network, and input drivers
- [ ] ARM64 virtual-machine target
- [ ] Hardware compatibility matrix
- [ ] Device-specific driver development

## Phase 7 — MAX AI
- [ ] Define versioned local IPC/client API
- [ ] Mock provider and assistant chat prototype
- [ ] Provider adapter interface and one cloud API adapter
- [ ] Secure credential vault integration
- [ ] Tool broker and capability-based permissions
- [ ] Confirmation-gated file/app/settings actions
- [ ] Privacy, history, and audit controls
- [ ] Optional local model adapter
- [ ] Voice interface after audio permissions/services exist

## Long-term targets (not guaranteed)
- [ ] Selected ARM64 development boards
- [ ] Selected Android phone models with documented boot support
- [ ] Apple hardware research, subject to platform and boot-chain restrictions

A checkbox is only marked complete after code and a reproducible test exist.
