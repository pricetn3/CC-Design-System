## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Each status pairs its color with an icon and a title, not color alone (1.4.1)
- Text passes 4.5:1 on every tint (1.4.3)
- The close button is a `cc-icon-btn`, with its focus ring and 36px target (2.4.7, 2.5.8)
- High contrast mode draws a border around the alert

**Notes**

- The title carries the meaning; color and icon are extra.
- Text contrast: `--gray-900` and `--gray-700` on `--warning-50` and `--blue-50` are above 9:1.

- Message text `--warning-700` is 5.2:1 on `--warning-50`; `--blue-800` is 7.8:1 on `--blue-50`.

**Keyboard**

- The Dismiss button is a normal Tab stop. After dismissing, move focus to the next logical place, such as the page heading or the first field (2.4.3).

**Screen readers**

- The icon is `aria-hidden="true"`; the title text says what kind of alert it is ("Session expired"), so it doesn't depend on the icon or color (1.1.1, 1.4.1).
- On page load: give it `tabindex="-1"` and move focus to it, or put its text in a live region. After an action (a failed save): use `role="alert"` so it's announced right away (4.1.3).

**Don't**

- Don't add `role="alert"` to alerts that are already on the page at load; they won't be announced and some screen readers repeat them.

### Accessible code

```html
<div class="cc-alert cc-alert--warning" tabindex="-1" id="session-alert">
  <span class="cc-alert__icon" aria-hidden="true"><svg focusable="false" …></svg></span>
  <div class="cc-alert__body">
    <p class="cc-alert__title">Session expired</p>
    <p class="cc-alert__message">For your security, you were signed out. Sign in again to continue.</p>
  </div>
  <button type="button" class="cc-icon-btn cc-icon-btn--xs cc-alert__close" aria-label="Dismiss">
    <svg aria-hidden="true" focusable="false" …></svg>
  </button>
</div>
<script>document.getElementById('session-alert').focus();</script>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
