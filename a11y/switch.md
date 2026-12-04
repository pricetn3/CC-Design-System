## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11)
- 40 × 24px target (2.5.8)
- On and Off differ by knob position and fill, and the On/Off word beside it, not color alone (1.4.1)
- Read-only (`aria-readonly`) and disabled each have their own look
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- The off track is a light `--gray-200` fill with a 1px `--border-input` edge. The edge is 3.17:1 on white, so the control's outline meets 3:1 for non-text contrast (WCAG 1.4.11) while the fill stays light. Don't drop the edge: a light gray fill on its own is under 3:1. The On/Off word beside it carries the state in text. The on track is `--blue-600` (5.46:1).
- 40×24 meets the 24px minimum target (WCAG 2.5.8).
- Screen readers announce it as a switch that is on or off (`role="switch"`, `aria-checked`).
- Motion is turned off for people who ask for reduced motion.

**Keyboard**

- Space and Enter toggle. The change takes effect right away; if it needs saving, use a checkbox instead (3.2.2).

**Don't**

- Don't change the visible On/Off word without changing `aria-checked`.

### Accessible code

```html
<label for="notify-sw" id="notify-lbl">Email notifications</label>
<button type="button" class="cc-switch" id="notify-sw" role="switch" aria-checked="false" aria-labelledby="notify-lbl"></button>
<span class="cc-switch-label" aria-hidden="true">Off</span>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
