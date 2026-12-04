## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- The overlay centers the dialog when it fits and scrolls from the top when it doesn't, so nothing is cut off at 320px or 400% zoom (1.4.10)
- Buttons inside keep their focus rings and sizes (2.4.7, 2.5.8)
- High contrast mode draws the dialog's border
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- Buttons stack full width under 480px, and the dialog scrolls instead of cutting off at 400% zoom (1.4.10).
- The sticky footer never covers the focused field (2.4.11).

**Keyboard**

- Focus moves into the dialog when it opens: to the first field, or to the least destructive button (Cancel) in a confirmation (2.4.3).
- Tab and Shift+Tab cycle inside; Esc closes; focus returns to the button that opened it (2.1.2).
- Background content is inert while it's open (`inert` on the page wrapper, or a native `<dialog>` opened with `showModal()`).

**Screen readers**

- `role="dialog"` (or `alertdialog` for confirmations that need a decision), `aria-modal="true"`, `aria-labelledby` the title and `aria-describedby` the message.
- The title is a heading (`<h2>`). The featured icon is `aria-hidden="true"`.

### Accessible code

```html
<div class="cc-dialog-overlay">
  <div class="cc-dialog" role="alertdialog" aria-modal="true"
       aria-labelledby="rel-t" aria-describedby="rel-d">
    <span class="cc-dialog__icon cc-featured-icon" aria-hidden="true">…</span>
    <h2 class="cc-dialog__title" id="rel-t">Release hold?</h2>
    <p class="cc-dialog__message" id="rel-d">3 orders will be sent for printing today.</p>
    <div class="cc-dialog__actions">
      <button type="button" class="cc-btn cc-btn--secondary" autofocus>Cancel</button>
      <button type="button" class="cc-btn cc-btn--destructive">Release hold</button>
    </div>
  </div>
</div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
