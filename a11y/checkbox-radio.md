## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11); checkbox and radio get a 2px white gap before the ring
- Rows are at least 24px tall and the whole label is the click target (2.5.8)
- Error state adds a `--error-500` edge (pair it with a message, 3.3.1)
- Native inputs, so checked state and keyboard behavior come from the browser
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- An empty box is identified only by its border, so the border must meet 3:1 (WCAG 1.4.11): `--border-input` is 3.17:1 on white and 3.04:1 on `--gray-50`. That's why the edge is darker than the `--gray-300` in the original spec. `--gray-300` (1.44:1) isn't enough.
- Disabled boxes are exempt from 3:1, so they use the light `--gray-300` edge.
- The focus ring is `--blue-400` (3.55:1 on white) with a white gap so it reads apart from the checked fill.
- The whole label row is the click target and at least 24px tall (2.5.8).

**Keyboard**

- Space toggles. Each checkbox is its own Tab stop.

**Screen readers**

- A list of related checkboxes sits in a `<fieldset>` with a `<legend>` (1.3.1).
- A "Select all" box that's partly checked sets `input.indeterminate = true` so it's announced as mixed.

**Don't**

- Don't build a checkbox from a `<div>` and an icon; use the native input.

### Accessible code

```html
<fieldset class="cc-field">
  <legend class="cc-label">Notify me about</legend>
  <label class="cc-checkbox"><input type="checkbox" class="cc-checkbox__input" name="notify" value="orders"> Orders</label>
  <label class="cc-checkbox"><input type="checkbox" class="cc-checkbox__input" name="notify" value="holds"> Holds</label>
</fieldset>

<label class="cc-checkbox">
  <input type="checkbox" class="cc-checkbox__input" required aria-invalid="true" aria-describedby="own-err">
  I confirm this credential is mine
</label>
<span id="own-err" class="cc-hint cc-hint--error">Confirm this credential is yours to continue.</span>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.

### Radio

- An empty circle is identified only by its border: `--border-input` is 3.17:1 on white (WCAG 1.4.11), the same edge as the checkbox. That's why the edge is darker than the `--gray-300` in the original spec.
- Disabled radios are exempt from 3:1, so they use the light `--gray-300` edge.
- Arrow keys move between options in a group; Tab enters and leaves the group.

**Keyboard**

- Tab enters the group on the selected radio; arrow keys move and select; Tab leaves.

**Screen readers**

- `<fieldset>` + `<legend>` announces the question with each option (1.3.1).

**Don't**

- Don't use radios for 4 or more options; use a dropdown (see Settings group).

### Accessible code

```html
<fieldset class="cc-field">
  <legend class="cc-label">Role</legend>
  <label class="cc-radio"><input type="radio" class="cc-radio__input" name="role" value="admin" checked> Admin</label>
  <label class="cc-radio"><input type="radio" class="cc-radio__input" name="role" value="standard"> Standard</label>
</fieldset>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
