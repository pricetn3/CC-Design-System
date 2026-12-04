## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Each type pairs its color with an icon and a title (1.4.1)
- Actions are at least 24px tall and the close button is 32px (2.5.8), with focus rings (2.4.7)
- High contrast mode draws a border around the toast
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- 4.1.3 Status Messages: the live containers announce new toasts without focus moving.
- 2.2.1 Timing: toasts with actions don't time out, and the 6s timer pauses on hover and focus.

**Keyboard**

- Toasts never take focus. Their action and Dismiss buttons are reachable by Tab; F6 or a shortcut isn't required.
- Toasts sit below the sticky header and never cover the focused control (2.4.11).

**Screen readers**

- The region and its two live containers exist from page load; add the toast inside them so it's announced (4.1.3). Success in polite, errors in assertive.
- The icon is `aria-hidden="true"`; the title says what happened.

**Don't**

- Don't put the only way to do something in a toast (Undo should also be possible from the page).

### Accessible code

```html
<div class="cc-toast-region">
  <div aria-live="polite">
    <div class="cc-toast">
      <span class="cc-toast__icon" aria-hidden="true">…</span>
      <div class="cc-toast__body">
        <p class="cc-toast__title">Changes saved</p>
        <p class="cc-toast__desc">Hold management settings were updated.</p>
      </div>
      <button type="button" class="cc-icon-btn cc-icon-btn--xs cc-toast__close" aria-label="Dismiss notification">…</button>
    </div>
  </div>
  <div aria-live="assertive"></div>
</div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
