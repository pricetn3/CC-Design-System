## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11) on `cc-card--interactive`
- Hover changes the border to `--gray-400`, not just the shadow
- High contrast mode draws the card's border
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- The gray-300 border (FX-09) is best practice, not a 3:1 requirement: the card's content identifies it (WCAG 1.4.11). Buttons, dropdown buttons, steppers and toggle groups keep their current borders for the same reason.
- Hover changes the border to `--gray-400`, so hover still shows a change. Keyboard focus is `--ring-focus`.

**Keyboard**

- A card that opens something is one link or button, not a `<div>` with a click handler. Inside it, avoid other buttons; if the card needs actions, make only the title a link.

**Screen readers**

- Start each card with a real heading (`<h2>` or `<h3>` by page structure) so screen reader users can jump between cards (1.3.1, 2.4.6).
- A clickable card's name is its heading; keep it short so the link isn't read as one long sentence (2.4.4).

**Don't**

- Don't nest a link inside an interactive card's link.

### Accessible code

```html
<!-- Read-only module -->
<section class="cc-card" aria-labelledby="orders-h">
  <h2 id="orders-h">Orders this month</h2>
  …
</section>

<!-- Whole card opens something -->
<a class="cc-card cc-card--interactive" href="/orders/CC-2026-04-0421">
  <h3>Order CC-2026-04-0421</h3>
  <p>3 diplomas · Shipped</p>
</a>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
