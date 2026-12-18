## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Keyboard focus ring: `--ring-focus` (2px `--blue-400`) on `:focus-visible` only, so mouse clicks don't flash it (2.4.7, 1.4.11)
- Header buttons are at least 40px tall (2.5.8)
- The sorted column darkens its text and the arrow for its direction, not color alone (1.4.1); chevrons always show on touch screens, where there's no hover
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear

**Notes**

- Row hover is decoration; selection and focus need their own visible state.

**Keyboard**

- Sort headers are `<button>`s inside the `th`; Enter or Space sorts.
- **Rows are one Tab stop** (decided 12/18/2026, first used on the Student Store records table; use it on every table whose rows have links or buttons). Tab enters the rows once, on the current row (the last one used, else the first). Up and Down move to the same column in the next or previous row; Home and End go to the first or last loaded row. Tab moves through that row's links and buttons, then leaves the table. Without this, a 100-row table with 9 controls a row is about 900 Tab presses (2.1.1, 2.4.3).
- Build it with a roving tabindex: the current row's links and buttons have `tabindex="0"`, every other row's have `tabindex="-1"`. Focusing or clicking a control makes its row current. Arrow keys do nothing while focus is in a text field, or with Alt, Ctrl, Cmd or Shift held.
- Coming back from a row's detail page puts focus on that row's link (2.4.3).
- There's no visible hint on the page. Screen reader users get the instructions from a `cc-sr-only` description tied to the `<table>` with `aria-describedby`: "Up and Down arrows move between records. Tab moves through a record's links and buttons."
- When the table is wider than the screen, its scroll wrapper is focusable (`tabindex="0"`) so keyboard users can scroll it (2.1.1). Tables are exempt from reflow (1.4.10), the rest of the page isn't.

**Screen readers**

- A real `<table>` with a `<caption>` (it can be `cc-sr-only`), `th scope="col"` headers and the order number as `th scope="row"` (1.3.1).
- `aria-sort` on the sorted `th` only; the others can leave it out. Announce the new order ("Sorted by date, newest first") in a polite live region.
- Status is a badge with a word, not just a colored dot.

**Don't**

- Don't make a whole row clickable without a real link in it; put the link on the order number.
- Don't leave every link and button in every row as its own Tab stop; use the row pattern above.

### Accessible code

```html
<div class="table-scroll" role="region" aria-labelledby="orders-cap" tabindex="0">
  <table>
    <caption id="orders-cap" class="cc-sr-only">Orders, sorted by date, newest first</caption>
    <thead>
      <tr>
        <th scope="col">Order</th>
        <th scope="col" aria-sort="descending">
          <button type="button" class="cc-th-sort is-desc">Date <span class="cc-th-sort__icon" aria-hidden="true">…</span></button>
        </th>
        <th scope="col">Status</th>
        <th scope="col"><span class="cc-sr-only">Actions</span></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row"><a class="cc-link" href="/orders/CC-2026-04-0421">CC-2026-04-0421</a></th>
        <td>Apr 21, 2026</td>
        <td><span class="cc-badge cc-badge--success cc-badge--square">Complete</span></td>
        <td><button type="button" class="cc-icon-btn cc-icon-btn--xs" aria-label="More actions for CC-2026-04-0421">…</button></td>
      </tr>
    </tbody>
  </table>
</div>
<div class="cc-sr-only" role="status" aria-live="polite"></div>
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
