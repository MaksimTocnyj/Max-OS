# MAX OS Architecture (draft)

## Design principles

1. **Independent kernel:** MAX OS will own its kernel implementation. Linux is not the kernel base.
2. **Portable layers:** hardware-specific code is isolated behind architecture and driver interfaces.
3. **Small trusted core:** package parsing, process creation, and permission checks must be conservative.
4. **Testable progress:** each milestone must have an emulator test before hardware experiments.

## Initial target

The first target is x86-64 under QEMU. This makes kernel bring-up repeatable without risking a physical machine.

## Layers

- Boot handoff: firmware and a bootloader load the kernel and provide memory-map/framebuffer information.
- MAX Kernel: CPU setup, interrupts, memory management, scheduler, system calls, and drivers.
- System services: storage, device discovery, package management, networking, and graphics services.
- MAX Runtime: validates and launches applications in the documented .max package format.
- Shell: mobile or desktop user interface, implemented after process, graphics, and input foundations.

## CPU targets

- x86-64: first development target.
- AArch64: later port after architecture interfaces stabilize.
- iPhone and Mac hardware are not assumed to be generally installable. Apple boot policies, signing, hardware generations, and driver availability vary.

## Bootloader boundary

The prototype may use Limine as a bootloader to avoid writing firmware loaders before the kernel exists. The bootloader is not part of the kernel and can be replaced later.

## Security model (planned)

- User/kernel privilege separation.
- Per-process virtual address spaces.
- Explicit capabilities for device and filesystem access.
- Signed packages and verified hashes.
- No implicit access to camera, microphone, location, or network resources.
