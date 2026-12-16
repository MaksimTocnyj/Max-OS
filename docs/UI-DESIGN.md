# MAX OS visual direction

## Product direction
MAX OS uses an original visual identity: the clarity and motion quality associated with modern iOS interfaces, combined with Android-like flexibility and user control. This is inspiration, not a pixel-for-pixel reproduction of Apple's UI, icons, sounds, or assets.

## Design principles
- Clear hierarchy, generous spacing, readable typography, consistent icon geometry.
- User-configurable home screen, widgets, app shortcuts, notification controls, and quick settings.
- Responsive layouts for phone, tablet, desktop, and virtual-machine windows.
- Accessibility: scalable text, high contrast option, reduced motion, keyboard navigation, screen-reader labels.
- Performance: glass blur must be adaptive. Reduce blur, transparency, and animated effects on low-end hardware or when battery saver is enabled.

## Liquid Glass visual language
- Translucent surfaces with layered highlights, subtle edge strokes, background blur, and restrained saturation.
- Content remains readable over every wallpaper; use adaptive scrims behind text.
- Avoid excessive glass layers. Use opaque fallback when backdrop filtering is unavailable.
- Motion should be short, spring-like, and interruptible; honor reduced-motion preferences.
- Never use transparency alone to communicate state.

## Android-inspired capabilities
- Notification shade and notification channels.
- Quick settings tiles and configurable controls.
- Home-screen widgets and resizable layouts.
- App permissions and per-app settings.
- Split-screen/multi-window where the platform supports it.
- File access with explicit permissions and a user-visible file manager.
- Flexible default-app and launcher settings in Android-shell mode.

## Main surfaces
1. Home: app grid, dock, widgets, search, wallpaper.
2. Control Center: connectivity, brightness, sound, power, device controls.
3. Notifications: grouped, actionable, privacy-aware.
4. Settings: categories, search, accessibility, appearance, privacy, accounts, MAX AI.
5. MAX Hub: native .max catalog, package management, APK compatibility analysis.

## Liquid Glass tokens
The initial CSS prototype lives in `ui/prototype/liquid-glass.css`. It uses `backdrop-filter` with a translucent gradient and border highlight. Production UI must provide a non-blurred fallback and test GPU/memory impact.

## Prototype status
`ui/prototype/index.html` is a static web mockup to communicate the visual direction. It is not the MAX OS desktop shell and its demo controls do not operate device settings. The kernel, compositor/window manager, input stack, and platform-specific Android launcher integration remain future implementation work.
