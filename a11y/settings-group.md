## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Rows use the link row, switch and button styles, so they inherit focus rings, 24px+ targets and high contrast outlines (2.4.7, 2.5.8)
- Status uses words (On, Off, Needs setup) beside the dot, not color alone (1.4.1)
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- Rows stack (label above control, full width) below 640px, so nothing scrolls sideways at 320px (WCAG 1.4.10).
- A muted group is still readable: muting is a hint, never the only sign that a section is off. Keep the section's On/Off status in text.

**Keyboard**

- Edit and Save are buttons in the group header. After Save, focus stays on the button and a toast confirms (4.1.3). After Cancel, focus returns to Edit.

**Screen readers**

- The group title is a heading; wrap the rows in `<section aria-labelledby>` so the group is a named region.

**Don't**

- Don't show disabled controls as the view-mode value; show text.

### Accessible code

```html
<section class="cc-setting-group" aria-labelledby="hold-h">
  <h2 class="cc-setting-group__title" id="hold-h">Hold management</h2>
  <div class="cc-setting-row">
    <div class="cc-setting-row__text">
      <label class="cc-setting-row__label" for="hold-sw" id="hold-lbl">Batch held orders</label>
      <p class="cc-setting-row__help" id="hold-help">Batches orders on hold on a schedule, only when 6 or more documents are on hold.</p>
    </div>
    <div class="cc-setting-row__control cc-setting-row__control--end">
      <button type="button" class="cc-switch" id="hold-sw" role="switch" aria-checked="true"
              aria-labelledby="hold-lbl" aria-describedby="hold-help"></button>
      <span class="cc-switch-label" aria-hidden="true">On</span>
    </div>
  </div>
</section>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
