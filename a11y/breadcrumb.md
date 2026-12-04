## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11)
- The parent button and Back are 28 × 28px (2.5.8)
- Icon `--gray-600` is 7.1:1 on white (6.6:1 on hover) and chip text `--gray-900` on `--gray-100` is 15.5:1 (1.4.3, 1.4.11)
- A long current-page name shortens with … instead of running off a narrow screen (1.4.10)
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- The breadcrumb is a `<nav aria-label="Breadcrumb">` landmark and the current page has `aria-current="page"` (1.3.1).
- The icon-only button has an accessible name, the list's name, plus a matching tooltip (1.1.1, 2.4.4). The separator chevrons are `aria-hidden="true"`.
- The `--gray-400` chevron is decorative and hidden from screen readers, so it doesn't need 3:1; the chip shows which item is current.

**Keyboard**

- The parent button and Back are Tab stops, activated with Enter or Space (2.1.1), with a visible focus ring (2.4.7). The current page chip is not focusable.

**Screen readers**

- Reads as "Breadcrumb navigation, Organizations, button; Organization Profile, current page".

**Don't**

- Don't make the current page a link.
- Don't use color alone to show which item is current; the chip shape and `aria-current` do that.

### Accessible code

```html
<nav class="cc-breadcrumb cc-page-crumb" aria-label="Breadcrumb">
  <button type="button" class="cc-breadcrumb__home" aria-label="Organizations" title="Organizations"><!-- graduation-cap icon, aria-hidden --></button>
  <svg class="cc-breadcrumb__sep" aria-hidden="true"><!-- chevron-right --></svg>
  <span class="cc-breadcrumb__current" aria-current="page">Organization Profile</span>
</nav>

<button type="button" class="cc-back cc-page-crumb"><svg aria-hidden="true"><!-- chevron-left --></svg>Cancel</button>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
