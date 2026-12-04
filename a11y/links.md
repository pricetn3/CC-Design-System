## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11)
- `cc-link` is `--blue-800` (passes 4.5:1 on white) and semibold, so it isn't marked by color alone (1.4.3, 1.4.1)
- `cc-link--inline` (links inside a sentence) is underlined (1.4.1)
- `cc-link-btn` and `cc-toast__action` are at least 24px tall (2.5.8)
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear

**Notes**

- `cc-link` goes somewhere (`<a href>`); `cc-link-btn` does something (`<button type="button">`). Don't swap them (4.1.2).

**Keyboard**

- Links are Tab stops and open with Enter (2.1.1). Never put a click handler on an `<a>` without `href`.

**Screen readers**

- The link text says where it goes on its own: "View credential", not "Click here" or "Learn more" (2.4.4). Repeated links in a table name their row, with hidden words if needed.
- A link that opens a new tab says so ("opens in a new tab"), in visible or hidden text (3.2.5, best practice).

**Don't**

- Don't use a muted link (`cc-link--muted`) for the only way to do something important.

### Accessible code

```html
<a class="cc-link" href="/credentials/CC-2026-04-0421">View credential<span class="sg-sr"> for CC-2026-04-0421</span></a>

<p>Your code expires in 10 minutes. <a class="cc-link cc-link--inline" href="/help/codes">Get a new code</a>.</p>

<button type="button" class="cc-link-btn cc-link">Clear all</button>
```
