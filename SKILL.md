---
name: frontend-craft
description: Design, build, review, or improve context-aware frontend interfaces with strong art direction, task clarity, responsive behavior, accessibility, and visual QA. Use for landing pages, product surfaces, dashboards, commerce, forms, portfolios, design systems, and frontend redesigns. Do not use for backend-only work or native interfaces with no frontend surface.
---

# Frontend Craft

Ship interfaces that are specific to their product, complete the real task, and survive narrow screens and edge states. Treat design, implementation, and verification as one job.

## Select a mode

- **Create:** shape and build a new surface.
- **Redesign:** inventory what must survive, then improve the existing surface.
- **Review:** diagnose without editing unless asked.
- **Polish:** improve an already-correct surface without expanding scope.

Proceed when the mode is evident. Ask one question only when two plausible answers would materially change the product.

## Spend context deliberately

Read only references that can change the result. The normal budget is **two references**, or **three** for a mixed, dense, or redesign task. Exceed three only for a multi-file application with independently verified risks.

- Ambiguous direction, brand-led work, or redesign: [brief-and-direction.md](references/brief-and-direction.md)
- Landing, campaign, portfolio, or editorial brand surface: [brand-surfaces.md](references/brand-surfaces.md)
- App, dashboard, form, commerce, settings, or internal tool: [product-surfaces.md](references/product-surfaces.md)
- Tokens, type, palette, spacing, or hierarchy is the central problem: [foundations.md](references/foundations.md)
- Dense data, intermediate widths, long content, or a known mobile risk: [responsive.md](references/responsive.md)
- Complex interaction or motion is central: [interaction-and-motion.md](references/interaction-and-motion.md)
- Accessibility-critical task, complex forms, keyboard, or recovery risk: [accessibility-and-states.md](references/accessibility-and-states.md)
- Existing framework or architecture integration: [stack-integration.md](references/stack-integration.md)
- Diagnose a generic/noisy draft: [anti-patterns.md](references/anti-patterns.md)
- Existing browser path is ready for final inspection: [visual-qa.md](references/visual-qa.md)

Do not load a specialist reference merely because its topic appears in the universal floor below. For a clear product task, start with `product-surfaces.md` plus the single highest-risk specialist. For clear brand work, use `brief-and-direction.md` plus `brand-surfaces.md`; add one specialist only when the brief makes that risk central.

Read all selected references in **one batched tool call**. Do not discover them one at a time across separate turns. If one reference plus this file already resolves the task, start building.

## Working loop

1. **Inspect:** locate the entry point, reusable components, tokens, assets, content, and constraints. On redesigns, inventory routes, terms, controls, options, states, and data before editing.
2. **Frame:** identify the user, primary outcome, surface register, and content density. Keep it internal unless alignment is needed.
3. **Shape:** derive the opening and section grammar from the brief's strongest content objects, operations, and relationships before choosing a visual treatment; then establish actions, states, and responsive priority.
4. **Systemize:** choose a small set of type, color, spacing, container, border, elevation, and motion roles; reuse the project system first.
5. **Build:** use native stack patterns, semantic HTML, resilient layout primitives, real product copy, and only natural component boundaries.
6. **Verify:** run one combined static/syntax check and, when an existing browser path is available, one viewport/interaction pass. Fix evidence-backed defects once and recheck only what changed.
7. **Stop:** finish when the core task, required states, responsive floor, and requested checks pass.

### Net-new surface gate

When no existing brand system or supplied asset establishes the direction, run `scripts/direction_seed.py "<brand name> <primary task>"` once from this skill directory. Treat its six axes as tie-breakers, not a substitute for the brief: preserve each suggestion when it fits; when one conflicts with user evidence or usability, move to the nearest materially different choice rather than falling back to a house default. Keep the result internal.

For a new brand, landing page, or editorial surface, reject the model's familiar house style before coding. Count these unsupported defaults: warm cream canvas; serif display plus sans body; teal/forest with a warm accent; tracked uppercase eyebrows; oversized copy left with a bordered module right; repeated pale sections interrupted by dark bands; thin-border rectangular card grids; dense multi-column footer. If three or more appear without direct evidence from the brief, existing brand, or core artifact, change the architecture, type, material, and section rhythm—not merely the colors.

Do not escape that cluster by adopting a second fashionable kit: condensed or extra-bold grotesque everywhere, uppercase micro-labels, hard black rules, offset shadows, saturated block bands, and square outlined panels. The same section-intro silhouette should not lead more than two major regions unless the repeated structure communicates a real series. Recount both clusters once in the final visual pass.

Also reject the first visual stereotype suggested by the subject (for example soil becoming brown-green or civic transport becoming teal). A domain association is a clue, not sufficient art direction; combine it with a specific operation, constraint, place, era, audience behavior, or supplied asset.

## Universal craft floor

- Give the surface one coherent point of view derived from audience and purpose. Do not apply a fashionable style by default.
- Run a noun-swap check before styling: if the same type, palette, material, and composition would still fit an unrelated brief after its nouns change, revise the direction around a subject-specific operation, constraint, artifact, or behavior. Do not use a broad register such as creative, community, technical, or premium as sufficient visual evidence.
- Do not assume a split marketing hero, repeated eyebrow-plus-headline sections, alternating full-width color bands, or a closing CTA block. Use any of them only when its information relationship or user task requires it.
- Make the primary task or message obvious in the first meaningful viewport.
- Use specific domain language. Do not add filler metrics, fake proof, badges, cards, gradients, icons, or motion just to look designed.
- Express unequal importance with unequal scale, density, alignment, or rhythm; avoid repeated equal-weight sections.
- Keep product controls familiar and primary actions scarce. Novelty must earn its cognitive cost.
- Recompose mobile; do not merely shrink desktop. Never hide decision-critical data or actions to make a layout fit. Transform, disclose, or contain them with an obvious affordance.
- Keep functional and metadata text readable on mobile; decorative scale may shrink, labels may not become fine print.
- Tables need an explicit narrow-screen strategy. Preserve row identity and the fields required for the decision; if scrolling is necessary, contain it and signal it.
- Fixed or sticky UI must reserve space and must not cover controls, focused content, errors, or the on-screen keyboard at 320px or 200% zoom.
- Preserve every existing route, term, option, state, and workflow on redesign unless the user authorizes removal. Compare the inventory after editing.
- Implement necessary loading, empty, error, success, permission, disabled, and destructive states. State updates must be idempotent: do not duplicate error nodes, IDs, descriptions, or listeners.
- Every visible control must do what its label promises. Inactive carousels, steps, panels, drawers, and off-canvas regions must be `hidden`, `inert`, or otherwise removed from keyboard access—not merely translated or clipped offscreen.
- Use semantic structure, keyboard operation, visible focus, adequate contrast, useful target sizes, and reduced-motion behavior. Before programmatic focus, make the target natively focusable or use `tabindex="-1"`.
- Prefer a few purposeful transitions. Motion must explain hierarchy, continuity, feedback, or spatial change.
- Do not add dependencies, generated assets, external services, QA infrastructure, or broad refactors unless required.

## Execution budget

- Batch related discovery and reference reads. Do not echo large files or full diffs repeatedly.
- For a standalone page, use one implementation pass and at most three post-write actions: combined static/syntax check, existing browser/probe pass, and one focused correction with affected recheck.
- Reuse an existing preview, browser session, or harness. Do not install browser packages or build screenshot/CDP tooling for ordinary delivery.
- Retry a failing browser mechanism once, then use one already-available alternative or report the limitation.
- Implement only requested workflows and enough realistic data to prove them. Prefer compact CSS/JS patterns over duplicated demo variants, while keeping semantics and clarity.
- For a standalone page, treat 40 KB of HTML as a complexity review point, not a target. If larger, remove duplicated markup, extra sample data, ornamental sections, and bespoke state variants before removing requirements. Centralize state and rendering; do not build a miniature application beyond the brief.
- After writing standalone HTML, run the exact audit command below with `--fail-on warning`. It also checks inline JavaScript when Node.js is available. Do not author ad hoc Node/PowerShell validators, required-ID scans, or size gates. Make at most one correction from its output.

## Verification and delivery

For standalone or rendered HTML, run once:

```bash
python <frontend-craft-directory>/scripts/audit_frontend.py <file-or-directory> --fail-on warning
```

The audit is a deterministic gate, not proof of visual quality. If a reliable browser path already exists, inspect 320, 390, 768, 1024, and 1440 widths, core interactions, keyboard flow, overflow, wrapping, error/success behavior, and reduced motion. Otherwise state what remains unrendered; do not construct a new harness.

Lead with what changed, then validation and unresolved risks. Never claim responsive or visual quality without rendering the affected surface.
