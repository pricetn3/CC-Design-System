## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Text passes 4.5:1 (1.4.3)
- High contrast mode draws a border around tooltips and toggletips

**Notes**

- 1.4.13: hoverable (the pointer can move onto it), persistent (stays until hover or focus leaves, or Esc) and dismissible (Esc).
- White on `--gray-900` is 16.9:1.

**Keyboard**

- Tooltip: shows on keyboard focus, hides on Esc without moving focus. Toggletip: Enter or Space opens and closes; Esc closes and returns focus to the button.

**Screen readers**

- The tooltip repeats the icon button's `aria-label` visually; the toggletip's details are announced when opened.

**Don't**

- Don't put links or buttons in a tooltip; use a toggletip or popover.
- Don't use a tooltip on a disabled button; it can't get focus.

### Accessible code

```html
<span class="cc-tooltip-wrap">
  <button type="button" class="cc-icon-btn cc-icon-btn--lg" aria-label="Notifications" aria-describedby="tt-notif">
    <svg aria-hidden="true" focusable="false" …></svg>
  </button>
  <span class="cc-tooltip" role="tooltip" id="tt-notif">Notifications</span>
</span>

<button type="button" class="cc-icon-btn cc-icon-btn--xs" aria-label="Shipping details"
        aria-expanded="false" aria-controls="tg-ship">…</button>
<div class="cc-toggletip" id="tg-ship" hidden><p aria-live="polite">Paper copies ship by USPS Priority Mail.</p></div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
