## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Field focus: a tight 2px `--blue-600` ring outside the 1px edge; `--error-500` when the box has `aria-invalid="true"` (2.4.7, 1.4.11)
- Box edges pass 3:1 (1.4.11)
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear

**Notes**

- Box edges meet 3:1 (1.4.11). The hint tells people the code is checked automatically, so nothing changes without warning (3.2.2).

- 3.3.8 Accessible Authentication (new in 2.2): never block paste, and keep `autocomplete="one-time-code"` so phones and password managers can fill it.

**Keyboard**

- Typing a digit moves to the next box; Backspace in an empty box moves back; Left/Right move between boxes.
- Pasting a whole code into any box fills every box (3.3.8).

**Screen readers**

- `role="group"` labelled by the visible label, and each box named "Digit 1 of 6".
- When the code is wrong, move focus to the first box and link the error with `aria-describedby` so it's read (3.3.1).

**Don't**

- Don't clear the boxes on an error without saying so.
- Don't add a time limit on typing the code.

### Accessible code

```html
<div class="cc-field" role="group" aria-labelledby="code-lbl">
  <span class="cc-label" id="code-lbl">Verification code</span>
  <p id="code-help" class="cc-hint">Enter the 6-digit code we emailed you. You'll be signed in automatically.</p>
  <div class="cc-code-entry">
    <input class="cc-code-entry__box" inputmode="numeric" maxlength="1" autocomplete="one-time-code"
           aria-label="Digit 1 of 6" aria-describedby="code-help code-err" aria-invalid="true">
    <!-- digits 2–6 the same, with inputmode="numeric" -->
  </div>
  <span id="code-err" class="cc-hint cc-hint--error">That code is not valid. Check the code and try again. 2 attempts left.</span>
</div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
