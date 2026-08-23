# Visual QA

Read before claiming a frontend surface is complete. Static inspection and successful builds cannot prove layout quality.

## Prepare

- Run the project's narrowest relevant lint, typecheck, test, or build.
- Run `python scripts/audit_frontend.py <target>` when standalone or rendered HTML is available.
- Start the application through its normal development or preview command.
- Use stable representative data. Include long content, empty data, errors, and loading when the feature supports them.

## Execution budget

- Prefer one browser session that covers all target viewports and the primary interaction path.
- Use the project's existing preview, browser integration, or test harness. Ordinary interface delivery does not justify installing browser packages or writing a new CDP/screenshot runner.
- Retry a failed screenshot or browser mechanism once. If the failure is environmental, switch once to another already available path or record the limitation.
- Batch probes and screenshots. Avoid repeated commands that cause the complete generated file or diff to be re-emitted.
- After a fix, rerun only the affected checks. Stop when the acceptance criteria pass; QA plumbing is not the product.

## Viewport pass

Inspect at 320, 390, 768, 1024, and 1440 CSS pixels unless the product has a narrower supported range. Also drag between breakpoints.

At each width verify:

- no document-level horizontal overflow;
- intended regions scroll only within visible boundaries;
- text wraps without clipping, overlap, orphaned labels, or unreadable measures;
- fixed, sticky, and absolute elements do not cover content;
- focus rings remain visible;
- primary action and orientation remain available;
- images preserve subject and do not create layout shift;
- full-height regions work with content taller than the viewport.

When browser evaluation is available, execute `scripts/viewport_probe.js` in the page. Investigate every reported overflowing element rather than hiding overflow globally.

## Interaction pass

Use pointer and keyboard to test the primary journey:

- tab order and focus visibility;
- menu, disclosure, dialog, tooltip, tabs, and selection behavior;
- form entry, invalid submission, correction, loading, success, and failure;
- disabled and destructive actions;
- escape, outside click, back navigation, refresh, and interrupted operations where relevant;
- touch-sized targets and hover-independent behavior.

## Content and state pass

Check:

- shortest and longest realistic labels;
- localization expansion where relevant;
- zero, one, and many items;
- large numbers, prices, dates, and user-generated content;
- missing image and slow image behavior;
- empty by first use, empty by filter, permission failure, system failure, and stale data;
- zoom or increased text size.

## Motion pass

- Verify animations finish in a valid state and survive rapid interaction.
- Resize during or after motion.
- Test `prefers-reduced-motion: reduce` as an intentional static alternative.
- Confirm offscreen loops and listeners stop when appropriate.
- Check that no meaningful content depends on an entrance sequence.

## Visual hierarchy pass

View the page at normal scale and as a small screenshot. The primary message or task should remain evident. Check alignment anchors, repeated spacing relationships, type hierarchy, action emphasis, surface boundaries, and whether decorative effects compete with content.

Compare against the design direction, not an abstract idea of beauty. A dense operations tool and a cultural campaign should not converge on the same composition.

## Fix order

1. Broken behavior, inaccessible controls, or lost data
2. Overflow, clipping, unusable responsive composition
3. Task clarity and information hierarchy
4. Readability, contrast, and state communication
5. System inconsistency and alignment
6. Motion and decorative finish

After a fix, rerun the affected viewport and interaction path. Do not rerun unrelated checks without evidence they could be affected.

## Evidence for delivery

Report the viewports and interactions actually tested. Mention known limitations honestly. Do not say “fully responsive,” “accessible,” or “pixel-perfect” based only on source inspection or a single screenshot.
