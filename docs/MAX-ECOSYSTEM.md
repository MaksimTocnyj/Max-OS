# MAX OS ecosystem

MAX OS is one product family with three device experiences. Each has a distinct interface optimized for its form factor, while sharing identity, services, visual language, and cross-device continuity.

## Product lines

### MAX OS Desktop
For desktop PCs and laptops.
- Windowed multitasking, resizable windows, virtual desktops, taskbar/dock, keyboard and mouse support.
- Full file manager, advanced settings, multi-display support, desktop widgets.
- Desktop-grade MAX Hub and MAX AI workspace.

### MAX OS Mobile
For smartphones.
- Touch-first home screen, gesture navigation, app library, widgets, notification shade, quick settings.
- Camera, sensors, telephony and mobile connectivity where device drivers and platform permissions allow.
- One-handed layout and adaptive navigation.

### MAX OS Watch
For supported smartwatches.
- Glanceable watch faces, complications, short notifications, quick replies and compact controls.
- Low-power, always-on-aware rendering and short interaction flows.
- Health and activity integrations only where supported by hardware, APIs, and user permissions.

## Shared ecosystem services
- MAX ID: one user identity and device authorization.
- MAX Sync: opt-in synchronization for settings, files, clipboard, and supported app state.
- MAX Connect: nearby-device discovery and secure pairing.
- MAX AI: assistant available across form factors, with context and permissions scoped per device.
- MAX Hub: package catalog and app management, with device-specific app variants.
- MAX Notifications: notification routing and per-device controls.
- MAX Continuity: handoff of supported tasks between devices.

## Design system
All products share the MAX visual identity, typography scale, icon family, color tokens, motion principles, and Liquid Glass material. The material adapts:
- Desktop: layered translucent panels, window surfaces, and depth.
- Mobile: larger touch targets, stronger text scrims, restrained blur for performance.
- Watch: minimal translucent cards, high contrast, very restrained motion and blur.

Do not force identical layouts across devices. Preserve recognizable controls and behavior, but recompose navigation and information density for each form factor.

## Compatibility and implementation reality
These are product targets, not claims of current hardware support. Desktop, mobile, and watch require separate kernel/driver/platform work. Android launcher mode is not the same as native MAX OS Mobile. iPhone and many commercial watches have locked boot chains and restricted system APIs; native installation cannot be promised on every model. Watch support starts with a defined development board or simulator after the phone and desktop foundations exist.

## Development order
1. Shared design tokens and desktop prototype.
2. Mobile responsive prototype and Android-shell proof of concept.
3. Shared MAX ID / Connect / Sync service contracts.
4. Desktop and mobile application runtime.
5. Watch companion prototype and supported-device evaluation.
6. Native device ports only after boot, drivers, power management, and security are proven.
