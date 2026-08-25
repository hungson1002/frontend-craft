# Product surfaces

Use for apps, dashboards, settings, forms, commerce, internal tools, and other task-led interfaces.

## Expose the task model

Identify the object, current state, primary and secondary actions, decision information, failure/latency points, and destination after completion. Build hierarchy around this model. Use familiar navigation, controls, tables, dialogs, pagination, and destructive-action patterns; character should not change their meaning.

Match density to use: guide novices, optimize repeated expert tasks for scanning, make high-stakes steps explicit, and show monitoring data with time, threshold, and change context. Compact must not mean cramped.

## Bind controls to real state

Before styling, define the smallest credible behavior contract for each distinct control family: **input, affected state, visible evidence, feedback, and recovery or next state**.

- A filter, period, comparison, tab, sort, variant, or quantity control must change the content it claims to govern. Update every dependent summary, chart, table, price, or status from one state model so the surface cannot contradict itself.
- Treat time as data, not copy. A range change must select or aggregate the corresponding sample window, regenerate axis/domain labels, and update dependent metrics and records coherently. Do not multiply totals or rewrite a caption while leaving the same samples and fixed dates in the chart. Offer only ranges the prototype dataset can truthfully demonstrate.
- In a standalone prototype, use a small deterministic dataset that proves the requested transitions. Do not replace state change with a toast, decorative selection, or hard-coded success message.
- Match action language to capability. “Copy” copies with a fallback, “download” produces a file, “save” survives the promised scope, and “start” or “continue” advances somewhere real. When an external service or backend is intentionally out of scope, use an honest label such as “Preview next step” and explain the boundary in adjacent copy or resulting state.
- Audit the verbs after implementation. Exercise one representative of each action family and compare the before/after state; for a range/filter family also test a non-default and boundary or empty-producing option. Compare values, record membership, sample count, axis/domain labels, status copy, and persistence scope. A control that only animates, scrolls, acknowledges itself, or updates one dependent while leaving another stale is incomplete unless that is its stated purpose.

## Forms and transactions

- Keep labels persistent; placeholders are examples.
- Explain unusual or sensitive requests where they occur.
- Preserve values after error and connect each message programmatically.
- Make validation updates idempotent: reuse error nodes and de-duplicate `aria-describedby` tokens.
- Match input type, input mode, autocomplete, and formatting to the data.
- Focus a useful error summary for multi-field failure; make programmatic heading targets focusable with `tabindex="-1"`.
- Require confirmation for high-consequence credentials such as a new password, and validate the two values together.
- Preserve product, price, quantity, delivery, discount, tax, total, payment, and confirmation continuity in commerce flows.
- Make every visible option functional as labeled. A “remember me” control needs meaningful persistence in a standalone prototype; skip/resume must return to the first unfinished step rather than a hard-coded destination.

## Data and tables

Start from the decisions users make. Order identifiers, status, measures, comparison, filters, and actions accordingly. Align numbers, keep units, expose sort/filter state, and keep row actions discoverable.

For narrow screens choose one strategy deliberately: prioritized columns plus disclosure, an equivalent detail view, or contained horizontal scrolling with a clear cue. Never hide the values or actions needed for the decision, and never lose row identity. Color is supplementary; direct labels, shape, position, patterns, or a data table must carry meaning.

Do not shrink a desktop chart as a bitmap-like unit. At the narrowest viewport, keep values, axes, legends, and interactive targets readable; reduce tick density, change the aspect ratio, prioritize the decision series, or pair the chart with an equivalent summary/table. SVG font sizes are viewBox units, not guaranteed CSS pixels: when the SVG is scaled, inspect `getBoundingClientRect()` for its text or render labels outside the SVG. Preserve the plot track when changing chart grids at a breakpoint and verify the rendered plot occupies the intended chart width. Treat rendered labels below 12px, severely small `smallSvgTextSuspects`, `chartSizingSuspects`, illegible screenshot-scale annotations, and hover-only values as failed responsive behavior. Test zero, negative, large, and missing values without changing the layout's meaning.

Use horizontal table scrolling only when the comparison relationship genuinely requires columns. Keep the row identifier visible through a sticky first column or repeated mobile heading, place a clear overflow cue before the scroll region, and ensure status and primary row action remain reachable without guesswork. Prefer disclosure or a row-detail view when users inspect one record at a time.

Containment is an ancestor-chain invariant, not a property of the table wrapper alone. Give every grid/flex item from the wide region through the page track `min-width: 0`; give the scroller `width: 100%`, `max-width: 100%`, and `overflow-x: auto`; keep the table's minimum width inside that scroller. At 320px and 390px, fail the layout when `documentElement.scrollWidth` exceeds `innerWidth`, even if the table itself appears to have an overflow rule.

Contain scrolling with `max-width: 100%`, `min-width: 0`, and overflow on the region—not the document. Keep destructive action names and pagination labels as visible or accessible text, not ambiguous glyphs. If user-entered data is rendered, construct nodes or escape it; never interpolate raw values into `innerHTML`.

## States and navigation

Navigation must show location, scope, and recovery. On mobile preserve current context and important destinations. Distinguish first-use empty, filtered empty, loading, system error, offline/stale, permission, success/undo, disabled, and destructive confirmation where relevant.

Inactive sections must use `hidden` or `inert` so their controls cannot remain offscreen in the tab order. A horizontally clipped navigation rail is not acceptable at zoom: wrap it, disclose it through a named control, or use a select-like section switcher.

Release questions: Is the primary task obvious? Can a returning user act efficiently? Are state and consequences visible? Do keyboard, errors, and recovery work? Do long content, no data, failed data, and mobile preserve the task?
