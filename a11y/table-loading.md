## Accessibility (WCAG 2.2 AA)

**Built in** (comes with components.css, nothing to add)

- Skeleton shimmer stops when reduced motion is on (2.3.3)
- Re-sorting keeps rows at full strength (no fading), so text stays above 4.5:1 (1.4.3)
- Windows high contrast mode: real outlines replace the ring and the edges, which would otherwise disappear

**Notes**

- Reduced motion stops the shimmer, bar and spinner (built into `bundle.css`). Loading indicators are allowed to move under 2.2.2.

**Keyboard**

- Loading never moves focus. If focus was on a sort button, it stays there.

**Screen readers**

- `aria-busy="true"` on the table while it loads; skeletons, the bar and the spinner are `aria-hidden="true"`.
- One polite `role="status"` region says "Loading records", then the result (4.1.3).

**Don't**

- Don't announce every skeleton row; one status message is enough.

### Accessible code

```html
<table aria-busy="true" aria-describedby="tbl-status">…</table>
<div class="cc-table-progress" aria-hidden="true"></div>
<div id="tbl-status" class="cc-sr-only" role="status">Loading records</div>
<!-- when done: aria-busy="false", status text "25 records" -->
```

See the [Accessibility](../../Accessibility.md) page for the rules every component follows.
