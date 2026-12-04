## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Each status uses its 700 text on its 50 tint, above 4.5:1 (1.4.3)
- Status comes from the word in the badge, not color alone (1.4.1)
- High contrast mode draws a border around the badge

**Notes**

- The text carries the meaning. The dot only adds to it, so status never depends on color alone.
- Each 700-step text color is at least 5.2:1 on its 50-step fill.

**Keyboard**

- Badges aren't interactive and aren't Tab stops. If a badge opens something, put it inside a real button or link.

**Screen readers**

- The badge is plain text, so screen readers read the status word. The dot is `aria-hidden="true"`.
- A bare number needs context: add hidden text, such as `24<span class="cc-sr-only"> orders</span>`.

**Don't**

- Don't use color as the only difference between two statuses.
- Don't use `--success-500` or `--warning-500` for badge text (under 3:1).

### Accessible code

```html
<span class="cc-badge cc-badge--success cc-badge--square">
  <span class="cc-badge__dot" aria-hidden="true"></span>Complete
</span>
<span class="cc-badge cc-badge--brand">24<span class="cc-sr-only"> orders</span></span>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
