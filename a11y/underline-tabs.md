## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11) (inset, so it isn't clipped)
- Selected tab: 2px underline plus darker text, not color alone (1.4.1)
- Wraps on narrow screens (1.4.10)
- High contrast mode fills the selected tab with the system highlight color
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- Selected text is 6.4:1 and unselected text 7.1:1 on white (WCAG 1.4.3). The selected state is shown by color, weight of the line and `aria-selected`, never by color alone (1.4.1).
- The 2px `--blue-600` line is 5.46:1 against white (1.4.11).
- Left and right arrow keys move between tabs.

**Keyboard**

- Only the selected tab is a Tab stop (`tabindex="0"`, others `-1`). Left/Right move and select; Home/End jump to the first and last tab. Tab then moves into the panel.

**Screen readers**

- The panel has `aria-labelledby` its tab; each tab `aria-controls` its panel.

**Don't**

- Don't use tabs for steps in a flow; use a stepper or separate pages.

### Accessible code

```html
<div class="cc-utabs" role="tablist" aria-label="Address type">
  <button type="button" class="cc-utabs__tab" role="tab" id="t-cred" aria-selected="true" aria-controls="p-cred" tabindex="0">Credentials</button>
  <button type="button" class="cc-utabs__tab" role="tab" id="t-cov" aria-selected="false" aria-controls="p-cov" tabindex="-1">Covers</button>
</div>
<div role="tabpanel" id="p-cred" aria-labelledby="t-cred" tabindex="0">…</div>
<div role="tabpanel" id="p-cov" aria-labelledby="t-cov" tabindex="0" hidden>…</div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
