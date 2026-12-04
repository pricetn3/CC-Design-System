## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Uses the dropdown, button and link styles, so it inherits their focus rings, sizes and high contrast outlines (2.4.7, 2.5.8)
- Wraps to new lines on narrow screens instead of scrolling sideways (1.4.10)
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- The count is part of the button's name ("Area, 2 chosen"), not only a visual badge.
- Announce the new result count in a polite live region after Apply filters (4.1.3).
- The bar wraps at 320px wide (1.4.10).

**Keyboard**

- The Filter button toggles the bar: `aria-expanded` and `aria-controls`. Focus stays on it.
- Each filter dropdown follows Dropdown keys; Space ticks a checkbox and keeps the menu open.

**Screen readers**

- Checkbox rows in each menu sit in a `<fieldset>` with a hidden `<legend>` ("Area filter").

**Don't**

- Don't apply filters on every tick without saying so; the table only changes on Apply filters (3.2.2).

### Accessible code

```html
<button type="button" class="cc-btn cc-btn--secondary cc-filter-toggle"
        aria-expanded="true" aria-controls="log-filters">Filter</button>
<div class="cc-filter-bar" id="log-filters">
  <div class="cc-filter-bar__filters">
    <button type="button" class="cc-btn cc-btn--secondary cc-btn--sm" aria-haspopup="true" aria-expanded="false">
      Area <span class="cc-dropdown__count" aria-hidden="true">2</span><span class="cc-sr-only">, 2 chosen</span>
    </button>
  </div>
  <div class="cc-filter-bar__actions">
    <button type="button" class="cc-link cc-link-btn">Clear all</button>
    <button type="button" class="cc-btn cc-btn--primary cc-btn--sm">Apply filters</button>
  </div>
</div>
<div class="cc-sr-only" role="status" aria-live="polite">48 results</div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
