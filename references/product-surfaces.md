# Product surfaces

Use for apps, dashboards, settings, forms, commerce, internal tools, and other task-led interfaces.

## Expose the task model

Identify the object, current state, primary and secondary actions, decision information, failure/latency points, and destination after completion. Build hierarchy around this model. Use familiar navigation, controls, tables, dialogs, pagination, and destructive-action patterns; character should not change their meaning.

Match density to use: guide novices, optimize repeated expert tasks for scanning, make high-stakes steps explicit, and show monitoring data with time, threshold, and change context. Compact must not mean cramped.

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

Contain scrolling with `max-width: 100%`, `min-width: 0`, and overflow on the region—not the document. Keep destructive action names and pagination labels as visible or accessible text, not ambiguous glyphs. If user-entered data is rendered, construct nodes or escape it; never interpolate raw values into `innerHTML`.

## States and navigation

Navigation must show location, scope, and recovery. On mobile preserve current context and important destinations. Distinguish first-use empty, filtered empty, loading, system error, offline/stale, permission, success/undo, disabled, and destructive confirmation where relevant.

Inactive sections must use `hidden` or `inert` so their controls cannot remain offscreen in the tab order. A horizontally clipped navigation rail is not acceptable at zoom: wrap it, disclose it through a named control, or use a select-like section switcher.

Release questions: Is the primary task obvious? Can a returning user act efficiently? Are state and consequences visible? Do keyboard, errors, and recovery work? Do long content, no data, failed data, and mobile preserve the task?
