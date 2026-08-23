# Accessibility, content, and states

Use for accessibility-critical work, complex forms, keyboard flows, and recovery-heavy tasks.

## Semantics and focus

Use native landmarks, headings, links, buttons, inputs, lists, tables, details, and dialogs. Names must describe action or value; labels, descriptions, errors, and status must be programmatically connected. DOM order should match reading and keyboard order.

All actions need keyboard operation and visible `:focus-visible` treatment. Manage focus for dialogs, inserted content, validation summaries, and multi-step changes, then return it logically. Only focus native focus targets or add `tabindex="-1"`; never use positive tabindex ordering.

Hidden or off-canvas content must not remain tabbable. Use `hidden`, `inert`, a closed native dialog, or equivalent state synchronization. Composite menus need expected arrow-key and Escape behavior; otherwise prefer a simpler native control.

## Forms and state updates

- Explain constraints early enough to act on them.
- On failure say what happened and how to fix it, preserve values, set `aria-invalid`, and connect one stable error node.
- Repeated validation must update, not append: de-duplicate IDs, `aria-describedby` tokens, live messages, and listeners.
- Announce async status without stealing focus.
- Match type, input mode, autocomplete, and formatting to the data.
- Do not disable submit merely to conceal validation.

Model loading, first-use empty, filtered empty, error, success, disabled, permission, and stale/offline states that the task can reach. Each state explains cause, impact, recovery, and preserved work.

## Perceivable and robust output

Meet contrast requirements for text and interactive boundaries in rendered colors. Do not rely on color alone for validation, selection, status, or charts. Icon-only controls need names; media needs purpose-appropriate alternatives and control.

At 200% zoom and 320px, fixed feedback must not cover the current question, control, error, or help path. Prefer in-flow messages or reserve space. Keep urgent help and recovery reachable on mobile. Respect reduced motion while preserving meaning.

Accept only when the core task works with keyboard and magnification; names, roles, values, errors, and changes are exposed; content works without color or motion; and recovery is specific and non-destructive.
