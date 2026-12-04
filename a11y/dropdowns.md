## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Field focus: the 2px `--blue-600` ring on the trigger; options get `--ring-focus` (2.4.7)
- Triggers are 40px (36px small) and options at least 36px tall (2.5.8)
- Selected option shows a check mark and weight, not color alone (1.4.1)
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- 1.4.1: the chosen row has a check, not only a tint.
- 1.4.11: the check (blue-600, 4.54:1) and the focus rings pass 3:1. A trigger is identified by its gray-500 chevron (4.8:1) and its text, so its resting edge can be the light gray-300; text boxes are different, because an empty box has nothing but its edge, so they keep `--border-input` (3.17:1).
- 1.4.1: an error is shown by the error text under the field, with the error-500 edge as extra.
- 2.1.1 / 2.4.7: everything works by keyboard with a visible focus ring.
- 2.5.8: rows are 40px (36px compact), triggers 36–40px; all well above the 24px minimum.
- 4.1.2: field triggers are named by their label (`aria-labelledby`), and filter buttons include the count in their name ("Area, 2 chosen").
- 1.4.10: the menu is never wider than the screen minus 16px each side.

**Keyboard**

- See Behavior: Enter, Space or Down opens; arrows, Home and End move; typing a letter jumps to the next match; Enter picks; Esc and Tab close and return focus to the button.

**Screen readers**

- The trigger is `aria-haspopup="listbox"` with `aria-expanded` and `aria-controls`. The list is `role="listbox"` with `role="option"` rows and `aria-selected` on the chosen one.
- Searchable dropdowns announce the match count ("4 results") in a polite live region.

**Don't**

- Don't use a native `<select>` for more than 6 options; it can't be styled or capped at 6 rows.

### Accessible code

```html
<div class="cc-field">
  <span class="cc-label" id="fmt-lbl">Credential format</span>
  <div class="cc-dropdown">
    <button type="button" id="fmt-btn" class="cc-btn cc-btn--secondary cc-dropdown__trigger"
            aria-haspopup="listbox" aria-expanded="true" aria-controls="fmt-list"
            aria-labelledby="fmt-lbl fmt-btn">
      <span class="cc-dropdown__value">PDF</span>
      <svg class="cc-dropdown__chevron" aria-hidden="true" focusable="false" …></svg>
    </button>
    <div class="cc-dropdown__menu">
      <div class="cc-dropdown__list" role="listbox" id="fmt-list" aria-labelledby="fmt-lbl">
        <button type="button" class="cc-dropdown__option" role="option" aria-selected="true" tabindex="-1">
          <span class="cc-dropdown__label">PDF</span>
          <svg class="cc-dropdown__check" aria-hidden="true" focusable="false" …></svg>
        </button>
        <button type="button" class="cc-dropdown__option" role="option" aria-selected="false" tabindex="-1">
          <span class="cc-dropdown__label">PNG</span>
        </button>
      </div>
    </div>
  </div>
</div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
