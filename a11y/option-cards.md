## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- The whole card is the radio's label and click target (2.5.8)
- Keyboard focus on the radio rings the whole card (2.4.7)
- Selected card: blue edge, tint and a filled radio, not color alone (1.4.1)
- Native radio, so arrow keys and checked state come from the browser
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear
- Reduced motion: transitions and animations turn off when the device asks for less motion (2.3.3)

**Notes**

- The card is identified by its text, so the resting gray-200 border doesn't need 3:1 (WCAG 1.4.11). The **selected** state must differ from unselected by at least 3:1: `--blue-600` is 4.54:1 against the resting `--border-primary` and 3.79:1 against the hover `--border-strong`, and 5.46:1 on white.
- Selected isn't shown by color alone: the radio fills and the card tints too (1.4.1).
- Radios keep a `--gray-500` boundary (4.56:1 on white, 4.36:1 on the gray-50 hover) so an unselected card's state is visible.
- Meta text uses `--fg-secondary` because the card can be white, gray-50 or blue-50; `--fg-tertiary` fails on the tints.
- Native radios give arrow-key movement inside the group and one Tab stop. Focus shows `--ring-focus` on the card.
- Hover doesn't need 3:1: it's an extra cue for mouse users.

**Screen readers**

- The `<legend>` names the choice; each card's title is the radio's label and the meta text is linked with `aria-describedby`.

### Accessible code

```html
<fieldset class="cc-option-group">
  <legend class="cc-option-group__legend">Processing time</legend>
  <label class="cc-option-card">
    <input type="radio" class="cc-option-card__input" name="speed" value="rush" aria-describedby="rush-meta">
    <span class="cc-option-card__body">
      <span class="cc-option-card__title">Rush <span class="cc-badge cc-badge--brand">Fastest</span></span>
      <span class="cc-option-card__meta" id="rush-meta">Ships in 1 business day</span>
    </span>
    <span class="cc-option-card__end">$25.00</span>
  </label>
</fieldset>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
