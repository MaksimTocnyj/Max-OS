# UI prototype test checklist

These checks apply to the browser-based visual prototypes, not to the native operating system.

## Desktop
- [ ] Open `index.html` in a current desktop browser.
- [ ] Activate each app tile and confirm its information dialog opens.
- [ ] Close the dialog with its close button and Escape.
- [ ] Toggle Wi-Fi, Bluetooth, Do Not Disturb, and Airplane demo states; confirm visual state and `aria-pressed` change.
- [ ] Move the brightness slider and confirm its percentage and bar update.
- [ ] Resize the window to a narrow viewport and check layout.

## Mobile
- [ ] Open `mobile.html` in a mobile-sized viewport.
- [ ] Activate each app tile and dock shortcut.
- [ ] Confirm dialog closes with its close button and Escape.
- [ ] Check that no horizontal scrolling appears at 320px width.

## Watch
- [ ] Open `watch.html`.
- [ ] Confirm local time and date appear and update automatically.

## Known limitations
- UI toggles are local demo state; they do not enable/disable device radios or system modes.
- Brightness slider changes only the prototype graphic.
- App tiles open explanatory dialogs; there are no native applications behind them.
- Watch pulse and step values are deliberately placeholders, not sensor readings.
- Cross-device pairing, MAX ID, cloud sync, notifications, app installation, AI API calls, and native OS integration are not implemented.

Do not mark a check complete until it has been run on the target browser/device. Native operating-system acceptance tests will be added with the relevant platform services.
