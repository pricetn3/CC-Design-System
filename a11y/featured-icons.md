## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Decorative only: no focus, no hover, nothing to click

**Notes**

- Decorative, so it's exempt from 3:1. If an icon ever has to carry meaning on its own, use a status icon with a 700-step color and a label instead.

**Keyboard**

- Not a Tab stop and nothing happens on click.

**Screen readers**

- Always `aria-hidden="true"`: the heading or text beside it carries the meaning (1.1.1).

**Don't**

- Don't use a featured icon as a button.

### Accessible code

```html
<div class="cc-featured-icon" aria-hidden="true"><svg focusable="false" …></svg></div>
<h2>No orders yet</h2>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
