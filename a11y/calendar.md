## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11)
- Days are 40 × 40px targets (2.5.8)
- Selected, today and outside-month days differ by fill, ring and weight, not color alone (1.4.1)
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- Days are 40px targets, above the 24px minimum (WCAG 2.5.8).
- Days from the next or previous month can be picked, so they use `--gray-500` (4.56:1), not `--gray-400` (WCAG 1.4.3). Only not-allowed days use the lighter gray, which is exempt.
- Today is marked with a dot and selection with a fill plus `aria-pressed`, so neither relies on color alone (1.4.1).
- Focus shows the 2px `--ring-focus` ring on days, options and header buttons (2.4.7).

**Keyboard**

- One Tab stop for the grid (roving `tabindex`): the selected day, or today, is `tabindex="0"`, every other day `-1`.
- Left/Right move a day, Up/Down a week, Home/End to the start/end of the week, Page Up/Page Down a month. Enter or Space picks. Esc closes and returns focus to the field (2.1.1).

**Screen readers**

- Each day's `aria-label` is the full date: "Monday, November 16, 2026".
- Today has `aria-current="date"`; the selected day `aria-pressed="true"`; not-allowed days `aria-disabled="true"`.
- Put the month and year in a polite live region so "December 2026" is announced when the month changes (4.1.3).

**Don't**

- Don't make the calendar the only way to enter a date: the date field stays typeable.

### Accessible code

```html
<div class="cc-calendar" role="dialog" aria-label="Choose start date">
  <div class="cc-calendar__header">
    <button type="button" class="cc-calendar__heading" aria-label="Choose month, November">November</button>
    <span class="cc-sr-only" aria-live="polite">November 2026</span>
    <button type="button" class="cc-icon-btn cc-icon-btn--xs" aria-label="Previous month">…</button>
    <button type="button" class="cc-icon-btn cc-icon-btn--xs" aria-label="Next month">…</button>
  </div>
  <div class="cc-calendar__grid">
    <div class="cc-calendar__cell">
      <button type="button" class="cc-calendar__day" tabindex="0" aria-pressed="true"
              aria-label="Tuesday, November 10, 2026">10</button>
    </div>
    <div class="cc-calendar__cell">
      <button type="button" class="cc-calendar__day" tabindex="-1" data-today="true" aria-current="date"
              aria-label="Tuesday, November 17, 2026, today">17</button>
    </div>
  </div>
</div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
