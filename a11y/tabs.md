## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11)
- Tabs are 40px (at least 34px inside) tall (2.5.8)
- Selected tab: white or blue fill, shadow and darker text, not color alone (1.4.1)
- High contrast mode fills the selected tab with the system highlight color
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- Buttons with `aria-pressed` inside a labelled `role="group"`, so screen readers announce which view is on. If the tabs switch panels in place, use `role="tablist"`, `role="tab"` and `aria-selected` with arrow-key movement instead.
- Text contrast: `--gray-600` on `--gray-50` 6.84:1, `--gray-900` on white 16.9:1, `--blue-800` on `--blue-25` 8.0:1. Counts: `--blue-700` on `--blue-50` 5.98:1, `--gray-700` on `--gray-100` 8.68:1, `--warning-700` on `--warning-50` 5.2:1.
- Focus shows `--ring-focus` (3.66:1 on `--gray-50`).
- Each tab is at least 34px tall, above the 24px target minimum.

**Keyboard**

- Buttons version: each tab is a Tab stop; Enter or Space switches. Tablist version: Left/Right move, Home/End jump, only the selected tab is a Tab stop.

**Screen readers**

- Counts are part of the button's text, so they're read ("Enabled 207"). Add hidden words if the number alone is unclear.

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
