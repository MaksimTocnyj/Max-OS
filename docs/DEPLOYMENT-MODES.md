# MAX OS deployment modes

**Status: architecture plan. The modes below are targets, not implemented features.**

MAX OS should have three distinct product modes. They share the MAX application format and user experience goals, but they do not share the same kernel or security boundary.

## Mode A — MAX Desktop for Android

A launcher/home-screen application installed like an ordinary Android app. It provides a MAX-style home screen, app drawer, widgets, settings surface, and file browser while Android remains the host operating system.

- Uses Android's supported launcher and application APIs.
- Can launch Android apps through Android, and native `.max` apps only through a compatible runtime hosted by Android.
- Cannot replace Android's kernel, system services, or hardware drivers.
- Does not require unlocking the bootloader or flashing partitions.
- Android restrictions on background execution, overlays, default launcher selection, and permissions still apply.

This is the safest and most accessible phone experience and should be the first mobile prototype.

## Mode B — MAX OS virtual machine

A separate MAX OS guest running inside a virtual machine on a host OS.

- Guest has a virtual CPU, RAM, disk, display, and network device.
- Host OS remains in control of physical hardware.
- Native MAX kernel and userspace run inside the guest, subject to the selected hypervisor and CPU virtualization support.
- Android compatibility is not automatic: it would require a separately licensed and maintained Android guest/runtime.
- Mobile devices may lack usable virtualization acceleration or expose restricted hypervisor APIs.

Target QEMU first on desktop x86-64; investigate Android-hosted virtualization only after the guest boots reliably.

## Mode C — MAX Native

MAX OS boots directly on supported hardware and owns the kernel, drivers, services, and UI.

- Requires a supported boot chain, device tree/ACPI information, drivers, storage and display support, and a recovery path.
- Each phone model needs its own compatibility work.
- Android phone vendors may lock bootloaders or require signed images.
- iPhone installation is not a general supported target; Apple's boot chain and platform restrictions make a universal install promise impossible.
- A failed flash can permanently or temporarily disable a device and destroy data.

Native installation must remain experimental until a model-specific compatibility checklist, verified recovery procedure, and signed release process exist.

## Shared architecture

- `.max` is the native application package format.
- MAX Hub manages native packages and reports Android APK migration outcomes.
- The MAX UI design system can be shared across Desktop, VM, and Native modes.
- Platform adapters provide input, display, storage, networking, and notifications.
- Security boundaries remain explicit: a launcher is not a VM; a VM is not a native boot; an APK wrapper is not a native MAX port.

## Recommended development order

1. MAX Desktop launcher prototype on Android.
2. QEMU x86-64 native kernel bring-up.
3. MAX userspace, SDK, package manager, and Hub core.
4. Desktop VM guest target.
5. ARM64 guest and selected development-board ports.
6. Model-specific Android native experiments only after documented recovery and driver support.
