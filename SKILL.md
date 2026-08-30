---
name: frontend-craft
description: Design, build, review, or improve context-aware frontend interfaces with senior-level visual judgment, task clarity, responsive behavior, accessibility, and rendered QA. Use for landing pages, product surfaces, dashboards, commerce, forms, portfolios, design systems, and frontend redesigns. Do not use for backend-only work or native interfaces with no frontend surface.
---

# Frontend Craft

Ship interfaces that are specific to their product, complete the real task, and survive narrow screens and edge states. Treat design, implementation, and verification as one job.

## Select a mode

- **Create:** shape and build a new surface.
- **Redesign:** inventory what must survive, then improve the existing surface.
- **Review:** diagnose without editing unless asked.
- **Polish:** improve an already-correct surface without expanding scope.

Proceed when the mode is evident. Ask one question only when two plausible answers would materially change the product.

### Design-lead stance

For visually led creation or redesign, work as the design lead responsible for a client who will reject an interchangeable result. Use available project and conversation evidence about their preferences. Ground the direction in the subject's own materials, instruments, artifacts, behaviors, and language; take one aesthetic risk that strengthens that fit, then keep the rest disciplined. Do not confuse risk with adding more effects.

### Brief-fidelity gate

Before visual exploration, privately lock five buckets: **required outcome and content**, **hard prohibitions**, **safe creative freedom**, **product or repository evidence**, and **high-impact unknowns**. Preserve the user's exact negatives; do not reinterpret a forbidden style, dependency, asset type, feature, or deliverable shape as a soft preference. Ask only when a high-impact unknown changes the product. During verification, trace every requirement and prohibition to rendered or behavioral evidence. A visually strong result that violates this contract fails before aesthetic scoring.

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
- Impeccable or another design-agent layer is already configured: [ecosystem-cooperation.md](references/ecosystem-cooperation.md)
- Diagnose a generic/noisy draft: [anti-patterns.md](references/anti-patterns.md)
- High-polish work, an explicit beauty bar, or a visually rejected draft: [visual-judgment.md](references/visual-judgment.md)
- Existing browser path is ready for final inspection: [visual-qa.md](references/visual-qa.md)

Do not load a specialist reference merely because its topic appears in the universal floor below. For a clear product task, start with `product-surfaces.md` plus the single highest-risk specialist. For clear brand work, use `brief-and-direction.md` plus `brand-surfaces.md`; add one specialist only when the brief makes that risk central.

Read all selected references in **one batched tool call**. Do not discover them one at a time across separate turns. If one reference plus this file already resolves the task, start building.

## Working loop

1. **Inspect:** locate the entry point, reusable components, tokens, assets, content, and constraints. On redesigns, inventory routes, terms, controls, options, states, and data before editing.
2. **Frame:** identify the concrete subject, user, single primary outcome, surface register, content density, and the subject's own visual or operational vocabulary. Keep it internal unless alignment is needed.
3. **Shape:** derive the opening and section grammar from the brief's strongest content objects, operations, and relationships before choosing a visual treatment; then establish actions, states, and responsive priority.
4. **Systemize:** choose only the type, color, spacing, container, shape, depth, and motion roles the surface needs. Define one reusable page-container primitive and the shared alignment axes before styling sections. A visible corner-radius role is required; outline borders and elevation remain optional. Reuse the project system first.
5. **Build:** use native stack patterns, semantic HTML, resilient layout primitives, real product copy, and only natural component boundaries.
6. **Verify:** run one combined static/syntax check and one existing browser viewport/interaction pass when visual quality or responsive composition is part of the result. Check computed geometry as well as screenshots. Fix evidence-backed defects once and recheck only what changed. If rendering is unavailable, deliver only as visually unverified and do not call the surface complete or high-polish.
7. **Stop:** finish when the core task, required states, responsive floor, and requested checks pass.

When project-owned design context already exists in `PRODUCT.md`, `DESIGN.md`, or `.impeccable/design.json`, treat it as repository evidence during `Inspect`; do not regenerate or silently overwrite it. If Impeccable is available, use `ecosystem-cooperation.md` to assign one owner to each planning, critique, audit, and polish pass instead of running duplicate workflows.

For a request where visual quality is the primary outcome, insert the visual-source workflow below before `Shape`, and compare the render against that source during `Verify`.

### Net-new surface gate

When no existing brand system or supplied asset establishes the direction, first derive a product-specific artifact, operation, or evidence shape. Only if two evidence-backed directions remain equally plausible, optionally run `scripts/direction_seed.py "<brand name> <primary task>"` once as a tie-breaker. Never let the seed invent the hero subject, palette, or visual style without product evidence.

For a new brand, landing page, or editorial surface, check the model's familiar clusters before coding: warm cream with serif display; teal/forest with a warm accent; tracked uppercase eyebrows; copy beside a raised module; repeated pale and dark bands; thin-frame card grids; or the alternate kit of extra-bold grotesque, micro-labels, hard rules, saturated bands, and outlined panels. These motifs are evidence signals, not defects. Keep them when the brief, supplied reference, core artifact, or material logic makes the exact combination convincing. Revise the composition, type, assets, and rhythm when the cluster is merely interchangeable with another brand. Do not reject a coherent direction by counting motifs.

When the user supplies a visual reference, extract its hierarchy, material relationships, image role, density, and motion rhythm as a quality anchor; do not copy its brand expression. For brand-led work without adequate assets, decide whether typography and code-native graphics are sufficient. If an available image-generation tool can materially improve the result within the user's scope, create the smallest coherent set of original, section-specific assets and design around them instead of compensating with generic gradients, glows, or card chrome.

Also reject the first visual stereotype suggested by the subject (for example soil becoming brown-green or civic transport becoming teal). A domain association is a clue, not sufficient art direction; combine it with a specific operation, constraint, place, era, audience behavior, or supplied asset.

### Visual-source workflow

Use this workflow for a beautiful or premium landing page, portfolio, campaign, visually led redesign, or a draft rejected for its appearance. Do not use it for a routine component change, bug fix, or task-heavy product surface whose visual system is already established.

1. Gather the strongest available anchors: supplied brand/reference material first, otherwise two to three relevant production references when browsing is available. Extract relationships rather than averaging them into a mood board.
2. Make a compact internal plan with palette roles, at least two type roles when typography carries identity, a one-sentence or ASCII page silhouette, the dominant artifact, one signature element, and one justified aesthetic risk.
3. Critique the plan against the brief and a neighboring unrelated product. Revise the first choice that feels reusable or fashionable, then commit. Do not keep generating directions after one evidence-backed correction.
4. When image generation can materially clarify a direction that supplied or production references do not, create one candidate frame for the opening and representative silhouette. Generate more only when the first frame leaves a specific unresolved relationship. A generated frame is a candidate source, not authority and not a mandatory asset.
5. Apply the reference acceptance gate in `visual-judgment.md`. Reject a frame that lacks one clear owner, replaces product evidence with invented spectacle, stacks unrelated visual mechanisms, or has no credible mobile translation. Revise one specific defect once; if it still fails, use the stronger production reference or proceed with a code-native direction.
6. From the accepted source, extract a compact internal contract: one leading relationship, one supporting relationship, dominant artifact, page silhouette, type relationship, palette roles, image-to-copy ratio, spacing rhythm, material behavior, motion idea, and mobile recomposition. Everything else in the source is optional noise. Do not treat generated text or invented UI as product truth.
7. Implement the interface as a translation of that contract while using real copy, semantic structure, believable states, and native controls. Invent only details the accepted source leaves unresolved.
8. Render the first viewport and full page at desktop and mobile. Compare them with the accepted source for hierarchy, composition, typography, asset role, density, and character. Make the first correction by subtracting or quieting the strongest unsupported design move; add detail only when subtraction cannot fix the highest-order mismatch. Re-render the affected views and allow at most one further visual correction.

If no visual source can be inspected and no render can be produced, continue only when useful to the user, label the result visually uncalibrated, and do not claim high polish. An accepted source guides the work; the rendered interface remains the final evidence.

## Universal craft floor

- Give the surface one coherent point of view derived from audience and purpose. Do not apply a fashionable style by default.
- On an expressive surface, treat novelty as a page-level budget: one dominant signature and one coherent motion relationship. Supporting regions may vary their layout, but they must not introduce equally loud identities or unrelated scroll mechanisms.
- Before styling a visually led surface, state an internal design thesis: the dominant content artifact, the composition rule that gives it priority, and the material/type relationship that supports it. If the thesis is only an adjective or trend label, it is not ready.
- Run a noun-swap check before styling: if the same type, palette, material, and composition would still fit an unrelated brief after its nouns change, revise the direction around a subject-specific operation, constraint, artifact, or behavior. Do not use a broad register such as creative, community, technical, or premium as sufficient visual evidence.
- When the brief explicitly sets a high visual bar, require one product-native signature moment and one coherent behavioral echo or tactile state detail. The second may be quiet, and on high-risk product flows clarity or recovery can be the signature. A display font, palette, gradient, corner radius, generic fade-up reveal, or hover lift is not sufficient authorship by itself.
- Do not assume a split marketing hero, repeated eyebrow-plus-headline sections, alternating full-width color bands, or a closing CTA block. Use any of them only when its information relationship or user task requires it.
- Make the primary task or message obvious in the first meaningful viewport.
- Use specific domain language. Do not add filler metrics, fake proof, badges, cards, gradients, icons, or motion just to look designed.
- Treat copy as interface material: write from the user's side, use concrete verbs, keep one name for each action across controls and feedback, and make errors or empty states explain the next step. Cleverness must not replace clarity.
- Treat persistent header text as functional type, not decorative metadata. Brand, navigation, and primary header actions should normally render around `0.875rem` or larger, with the brand around `1rem` or larger; preserve that optical legibility on narrow screens by collapsing navigation instead of shrinking it. Smaller sizes require an existing system plus rendered evidence at 100% and 200% zoom. Monospace, uppercase, and wide tracking need optical compensation; never use 7–11px navigation to manufacture technical sophistication.
- Prefer a real product state, meaningful photograph, specimen, diagram, or result as the dominant visual. Abstract generated art is not product evidence and must not carry the hero unless abstraction is itself the product or established brand language.
- Give every image stable geometry before it loads: use intrinsic `width` and `height` or an explicit aspect-ratio container, preserve the source ratio unless cropping is intentional, and choose `object-fit: contain` for complete artifacts versus `cover` only for a designed crop. Never stretch media to satisfy a layout, let a screenshot grow taller than its narrative role, or use one oversized image to conceal weak composition. At required viewports, investigate every `imageSizingSuspects` result from `scripts/viewport_probe.js`; confirm severe cover crops by inspecting the subject, not just the box.
- Express unequal importance with unequal scale, density, alignment, or rhythm; avoid repeated equal-weight sections.
- Give every delivered frontend a visible corner-radius role and apply it to at least one major container plus recurring interactive controls where the material permits. Define a coherent family rather than leaving every surface sharp or giving every object the same radius. Outline borders remain optional and must communicate a real boundary or state; do not use them as a substitute for shape, spacing, alignment, or contrast.
- Keep product controls familiar and primary actions scarce. Novelty must earn its cognitive cost.
- Recompose mobile; do not merely shrink desktop. Never hide decision-critical data or actions to make a layout fit. Transform, disclose, or contain them with an obvious affordance.
- Keep functional and metadata text readable on mobile; decorative scale may shrink, labels may not become fine print.
- Tables and charts need an explicit narrow-screen strategy. Preserve row identity and the fields required for the decision; if scrolling is necessary, contain it, signal it, and keep identity or actions reachable. A wide child is contained only when every grid/flex ancestor through the page track can shrink (`min-width: 0`) and the scroller itself owns `width/max-width: 100%` plus overflow; verify `documentElement.scrollWidth === innerWidth` rather than trusting the wrapper declaration. When overriding a grid at a breakpoint, preserve every content track or explicitly place/stack its children; declaring one column on a former axis-plus-plot grid can collapse the plot into an implicit min-content track. Do not scale a desktop visualization until axes, legends, values, or targets become fine print. SVG text uses the viewBox coordinate system and shrinks with it: `font-size="12"` is not 12 rendered CSS pixels when a 760-unit chart is fitted into 320px. Recompute a mobile coordinate system, move labels into HTML, simplify the view, or provide an equivalent readable summary; verify rendered text bounds and plot occupancy rather than source attributes.
- Fixed or sticky UI must reserve space and must not cover controls, focused content, errors, or the on-screen keyboard at 320px or 200% zoom.
- Regions intended to share a page axis must use the same container primitive or demonstrably equivalent insets. A bounded block intended to be centered needs an explicit centering mechanism; `width` or `max-width` alone is not centering. Treat a left/right inset difference above 2 CSS pixels as a defect unless the asymmetry is intentional and visibly supports the composition.
- Treat overlap as opt-in. Normal-flow content must reserve its own space; do not place major sibling regions with viewport-relative absolute or sticky coordinates where wrapping can make their bounds collide. When overlap is intentional, keep it inside one owning container, define stacking and clipping, provide a non-overlapping narrow-screen and reduced-motion state, and verify intermediate widths plus 200% zoom.
- Preserve every existing route, term, option, state, and workflow on redesign unless the user authorizes removal. Compare the inventory after editing.
- Implement necessary loading, empty, error, success, permission, disabled, and destructive states. State updates must be idempotent: do not duplicate error nodes, IDs, descriptions, or listeners.
- Before polishing a task-led surface, trace every visible control as **input → observable state change → feedback → recovery or next state**. A filter, comparison, period, variant, or sort control must update the affected content rather than only acknowledge the click. Time-range controls must change the actual sample window or aggregation and its axis/domain labels across dependent metrics, charts, and records; changing only totals, captions, or dates is false state. Remove options the available prototype data cannot truthfully represent. A copy, download, save, submit, start, or continue action must perform that verb or use an honest prototype label that names the local behavior. A toast is feedback, not a substitute for the promised state change. Inactive carousels, steps, panels, drawers, and off-canvas regions must be `hidden`, `inert`, or otherwise removed from keyboard access—not merely translated or clipped offscreen.
- Use semantic structure, keyboard operation, visible focus, adequate contrast, useful target sizes, and reduced-motion behavior. Before programmatic focus, make the target natively focusable or use `tabindex="-1"`.
- Prefer one coherent motion language plus purposeful control feedback. On an explicitly expressive brand surface, storyboard the opening, scroll progression, settled state, and reduced-motion alternative before implementation; motion must explain hierarchy, continuity, feedback, spatial change, or brand character.
- Do not add dependencies, external services, QA infrastructure, or broad refactors unless required. Generated assets are appropriate only when they materially carry the chosen art direction and an available tool can create them within scope; keep the set small and coherent.

## Execution budget

- Batch related discovery and reference reads. Do not echo large files or full diffs repeatedly.
- For a standalone page, use one implementation pass, one combined static/syntax check, one existing browser/probe pass, and one focused correction with affected recheck. For an explicitly high-polish brand surface, allow one additional visual correction only when the rendered evidence shows a material hierarchy, asset, or motion defect.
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

The audit is a deterministic gate, not proof of visual quality. If a reliable browser path already exists, inspect 320, 390, 768, 1024, and 1440 widths, core interactions, keyboard flow, overflow, wrapping, error/success behavior, and reduced motion. Exercise each distinct action verb once and confirm the promised state change, not only click feedback. For a range/filter/comparison family, exercise one non-default and one boundary or empty-producing option, then compare dependent values, sample count, chart domain/axis, records, and status copy. On dense data, inspect chart labels and table decisions at 320px and 200% zoom rather than accepting document-level overflow alone. For an aesthetic deliverable, also inspect the first viewport and full-page silhouette at thumbnail scale; if the visual idea needs a paragraph of explanation, redesign it instead of defending it. Otherwise state what remains unrendered; do not construct a new harness or claim senior-level polish.

For high-polish work with four rendered views, apply `evals/visual-editor-rubric.yaml`. A result can pass structural checks and still fail as middle-of-pack: if signature craft is below its threshold or the surface remains interchangeable, make one focused correction to composition, product evidence, or behavior. Do not compensate with more decoration across the page.

Lead with what changed, then validation and unresolved risks. Never claim responsive or visual quality without rendering the affected surface.
