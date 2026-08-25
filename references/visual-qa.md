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
- chart values, axes, legends, and table row identity remain readable without screenshot zooming;
- images preserve subject and do not create layout shift;
- image boxes preserve the intended source ratio, use `cover` only for an authored crop, use `contain` when the whole artifact matters, and do not expand beyond their narrative role;
- full-height regions work with content taller than the viewport.

Treat collision and unintended misalignment as geometry failures, not styling flaws. Check major siblings after text wraps and at intermediate widths; ordinary sections must remain in document flow and reserve their measured height. Elements intended to share an axis should resolve to the same edge within 2 CSS pixels. Accept intentional overlap or asymmetry only when it visibly supports the composition and has an explicit mobile/reduced-motion state.

Execute `scripts/viewport_probe.js` at each required width. Investigate every reported overflowing element, bounded-container misalignment, sibling collision, large hidden-content region, image-sizing suspect, `smallSvgTextSuspect`, and `chartSizingSuspect` rather than hiding overflow globally or assuming an entrance animation will run. For `imageSizingSuspects`, distinguish actual stretching, unintended severe cropping, failed media, and viewport-dominating media from a deliberate crop inside a clearly owned composition. For SVG text, judge the rendered bounding box rather than its viewBox font-size attribute. For charts, confirm the actual plot occupies the intended region and labels do not collapse into one edge after breakpoint grid changes. A successful build or static audit cannot close a visually led task without this rendered pass; if no browser path works, report the result as visually unverified.

For any intended table or code scroller, inspect the complete ancestor chain when the document is wider than the viewport. The wide child must remain inside an owning scroller, every intervening grid/flex item must have a shrink path, and `documentElement.scrollWidth` must equal `innerWidth` at 320px and 390px. Do not accept a visible overflow cue as proof of containment.

## Interaction pass

Use pointer and keyboard to test the primary journey:

- tab order and focus visibility;
- menu, disclosure, dialog, tooltip, tabs, and selection behavior;
- form entry, invalid submission, correction, loading, success, and failure;
- disabled and destructive actions;
- escape, outside click, back navigation, refresh, and interrupted operations where relevant;
- touch-sized targets and hover-independent behavior.

Also make an action-to-state trace for each distinct visible verb. Record the state before interaction, exercise the control, and confirm the promised content, persistence scope, navigation, clipboard/file result, or next state. For range, filter, and comparison controls, test a non-default plus a boundary or empty-producing option and compare dependent values, record membership, chart sample count, domain/axis labels, and status copy. A toast, pressed style, animation, scroll, changed total, or rewritten caption is not proof that the underlying data state changed coherently. When the true destination is outside the artifact's scope, confirm that the control and adjacent copy describe the simulated boundary honestly.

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

Compare against the design direction, not an abstract idea of beauty. When the task used a visual source, place the render beside it and compare hierarchy, silhouette, type contrast, image role, density, material behavior, and motion rhythm. A dense operations tool and a cultural campaign should not converge on the same composition.

For a visually led surface, also compare the first viewport and full-page silhouette at thumbnail scale. Confirm that the dominant element is meaningful product evidence, density changes follow the story, and the page does not rely on abstract hero art, repeated bands, micro-labels, or decorative rules to simulate authorship. If two or more high-level failures remain, return to direction or composition instead of polishing effects.

## Fix order

1. Broken behavior, inaccessible controls, or lost data
2. Overflow, clipping, unusable responsive composition
3. Task clarity and information hierarchy
4. Readability, contrast, and state communication
5. System inconsistency and alignment
6. Motion and decorative finish

After a fix, rerun the affected viewport and interaction path. For high-polish work, allow at most two visual correction passes; a third mismatch indicates the direction or source should be replaced rather than polished further. Do not rerun unrelated checks without evidence they could be affected.

## Evidence for delivery

Report the viewports and interactions actually tested. Mention known limitations honestly. Do not say “fully responsive,” “accessible,” or “pixel-perfect” based only on source inspection or a single screenshot.
