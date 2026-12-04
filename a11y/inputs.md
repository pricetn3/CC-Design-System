## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Field focus: a tight 2px `--blue-600` ring outside the 1px edge; `--error-500` when the field has `aria-invalid="true"` (2.4.7, 1.4.11)
- Inset border, so the error edge doesn't shift the layout
- Field edges pass 3:1 and placeholder text is `--gray-500` (1.4.11, 1.4.3)
- Fields are 40px (36px small) tall (2.5.8)
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear

**Notes**

- An error is shown by its border and its text, never by color alone.
- Placeholders use `--gray-500` (4.56:1 on white), never `--gray-400` (2.47:1), so they meet 4.5:1 (WCAG 1.4.3). Keep inputs on a white fill so the placeholder keeps that contrast.
- Selects and field dropdowns are identified by their arrow and their text, so they rest on the lighter `--gray-300` edge. Text boxes and textareas have nothing else that marks them, so they keep `--border-input`.
- The `--border-input` border is 3.17:1 on white and 3.04:1 on `--gray-50`, so the field meets 3:1 for non-text contrast (WCAG 1.4.11). Don't place inputs on `--gray-100` or darker (2.91:1).
- Disabled inputs are exempt from 3:1, so they keep the lighter `--gray-300` border.
- The `--error-500` border is 3.76:1 on white, and the `--blue-600` focus edge is 5.46:1. Both pass the 3:1 rule for non-text contrast, and going from a 1px gray edge to a 2px blue one makes focus easy to see (WCAG 2.4.7).
- Fields use the darker `--blue-600` edge, not `--ring-focus` (the lighter `--blue-400` ring used on buttons, links, cards and checkboxes).

- After a failed submit, move focus to the first field with an error (3.3.1). Error text says how to fix it (3.3.3).
- Don't ask for the same thing twice in one flow; prefill it or offer "Same as shipping" (3.3.7).

**Keyboard**

- Tab moves between fields in visual order. Search fields with a clear button: the clear button is a Tab stop named "Clear search" and returns focus to the field.

**Screen readers**

- `<label for>` and `id`, help and error in `aria-describedby`, `aria-invalid="true"` on error.
- Required fields: `required` plus "(required)" or an asterisk explained above the form.
- Add `autocomplete` on personal fields (`name`, `email`, `tel`, `street-address`, `postal-code`) so browsers can fill them (1.3.5).

**Don't**

- Don't use the placeholder as the label.
- Don't block paste in any field, including passwords and codes (3.3.8).

### Accessible code

```html
<div class="cc-field">
  <label class="cc-label" for="zip">ZIP code</label>
  <input id="zip" class="cc-input" name="zip" autocomplete="postal-code" inputmode="numeric"
         required aria-invalid="true" aria-describedby="zip-err">
  <span id="zip-err" class="cc-hint cc-hint--error">Enter a valid 5-digit ZIP code.</span>
</div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
