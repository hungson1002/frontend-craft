# Responsive composition

Use for dense data, intermediate-width risk, long content, or a central mobile requirement. Responsive design changes composition and priority; it is not desktop scaled down.

## Resilient primitives

- Use `minmax(0, 1fr)` and `min-width: 0` where grid/flex children can force overflow.
- Give fluid sizes explicit readable bounds; treat fixed widths as component constraints, not page assumptions.
- Prefer containers and content measure over viewport-positioned decoration.
- Test long labels, translations, large values, validation, filters, code, and missing media.

Choose per region: stack, prioritize, disclose, transform, contain-scroll, or remove decoration. Keep DOM and keyboard order logical. Removing meaningful data or an action is not a responsive strategy.

## Narrow-screen invariants

- Preserve page identity, primary action, current location, active filters, and task-critical values.
- Keep labels and metadata readable; avoid tiny type as a density solution.
- Keep functional text at least 12px and ordinary metadata preferably 13px or larger at the narrowest viewport. Do not use oversized meaningful words that visibly clip at the page edge.
- If a table scrolls, contain it, signal the overflow, keep row identity visible, and provide a way to reach status and row actions. Otherwise transform rows into an equivalent detail representation.
- Do not let fixed/sticky bars, toast messages, dialogs, or decoration cover controls, focus, errors, or keyboard input. Reserve space or use in-flow feedback.
- Recompose brand art for portrait space; check staggered grids for large accidental gaps or separated captions.
- Use dynamic viewport units and safe areas for edge-aligned mobile UI.

Inspect 320, 390, 768, 1024, and 1440 CSS pixels plus at least one intermediate width. Check document and regional overflow, clipped focus rings, awkward wraps, fixed/sticky collisions, touch targets, navigation, reading order, and preserved state. At 200% zoom, content and actions must remain reachable without two-dimensional page scrolling.

When browser rendering is unavailable, defensively ensure every page-level grid/flex child has a shrink path and every wide region is bounded. A table's internal width must never increase `documentElement.scrollWidth`; offscreen focusable controls are a failure even if the document itself does not overflow.
