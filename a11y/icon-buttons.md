## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11)
- Targets: 32 / 36 / 40 / 44px buttons and 32 / 36 / 44px icon buttons, all above the 24 × 24px minimum (2.5.8)
- Text and icon contrast pass on every style, including hover; destructive uses `--error-700` (1.4.3, 1.4.11)
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- Nothing interactive goes below 24×24px (2.5.8). The smallest button is 32px.
- Every button shows `--ring-focus` on keyboard focus: a 2px `--blue-400` ring at 3.82:1 on white (2.4.7, 1.4.11).
- Disabled buttons are exempt from text contrast (1.4.3). Use `aria-disabled="true"` instead of `disabled` when people need to reach the button and hear why it's off (it keeps the focus ring).
- Destructive buttons use `--error-700` (6.57:1 behind white text, and as text on white), because `--error-500` is only 3.76:1.

**Keyboard**

- Native `<button type="button">` gives Enter and Space for free. Never use a `<div>` or `<a>` without `href` as a button.
- Links (`<a href>`) go somewhere; buttons do something (4.1.2).

**Screen readers**

- Icons inside a labelled button get `aria-hidden="true"`.
- The icon button's `aria-label` names the action and what it acts on; repeated buttons in a table name their row.
- The visible label is the start of the accessible name, so voice control ("click Place order") works (2.5.3).
- While saving, keep the label and add `aria-busy="true"` and `aria-disabled="true"`; announce the result in a live region.

**Don't**

- Don't disable a submit button to show a form is incomplete; let people submit and show the errors (3.3.1). The code-entry button is the agreed exception.
- Don't use "Click here" or a bare "Submit"; say what happens.

### Accessible code

```html
<button type="button" class="cc-btn cc-btn--primary">
  <svg aria-hidden="true" focusable="false" …></svg>
  Place order
</button>

<button type="button" class="cc-icon-btn cc-icon-btn--xs" aria-label="More actions for CC-2026-04-0421">
  <svg aria-hidden="true" focusable="false" …></svg>
</button>

<!-- Reachable, explains itself, still announced as unavailable -->
<button type="button" class="cc-btn cc-btn--primary" aria-disabled="true" aria-describedby="dl-why">Download</button>
<p id="dl-why" class="cc-hint">Available once the credential is valid.</p>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
