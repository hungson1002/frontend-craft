---
name: frontend-craft
description: Create, redesign, review, or polish frontend interfaces with brief-led creative exploration, product correctness, responsive accessibility, interaction quality, and rendered visual QA. Use for web pages, brand experiences, product surfaces, dashboards, commerce, forms, portfolios, and design systems. Do not use for backend-only work or native interfaces with no web surface.
---

# Frontend Craft

Create interfaces that are useful, visually resolved, and particular to the current product. This skill has no house style. It must neither imitate another frontend skill nor retreat into an unstyled engineering wireframe.

## Independence and learning boundary

This skill is method-driven, not descended from a visual preset. Do not load, imitate, or treat Anthropic's `frontend-design` skill as an art-direction authority. Do not reproduce its recognizable defaults, example compositions, copy voice, palette habits, or decorative vocabulary. If it is present in the environment, its existence is irrelevant unless the user explicitly invokes it; even then, keep `frontend-craft` decisions and provenance separate.

Learn from other design resources only at the level of transferable practice:

- brief inference and anti-default discipline from [Taste Skill](https://github.com/Leonxlnx/taste-skill);
- searchable UX knowledge and stack-aware guidance from [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill);
- product/brand distinction, shaping, critique, hardening, and focused polish from [Impeccable](https://github.com/pbakaus/impeccable);
- accessibility requirements from W3C/WAI, platform behavior from MDN, and component guidance from the official design system or framework in use;
- composition, typography, art direction, interaction, and motion principles demonstrated by relevant professional work, evaluated critically rather than copied.

These sources may improve questions, checks, vocabulary, or implementation technique. They must not supply a house style. Never transplant a source's font list, palette, page skeleton, anti-pattern catalog, demo copy, or signature effect into the output. Prefer primary and official sources; when current external knowledge would materially affect a decision and browsing is available, verify it rather than relying on remembered popularity.

## Modes

- **Create:** explore, choose, and implement a new interface.
- **Redesign:** preserve the existing inventory, then improve it.
- **Review:** diagnose without editing unless asked.
- **Polish:** improve an already-correct surface without expanding scope.

Proceed when the mode is clear. Ask one question only when a missing product or visual choice would materially change the result.

## Surface register

Classify the surface before choosing how expressive it may be:

- **Persuade:** landing, campaign, launch, portfolio. Design may lead, but claims require real proof and conversion remains legible.
- **Operate:** application, dashboard, commerce, form, admin. The task leads; familiarity, state coverage, and speed outrank spectacle.
- **Read:** documentation, editorial, knowledge surface. Structure, wayfinding, typography, and sustained comprehension lead.
- **Experience:** interactive story, exhibition, playful exploration. Spatial and motion systems may lead while orientation, escape, semantic access, and fallbacks remain intact.

Mixed surfaces choose one primary register per route. Do not apply landing-page theatrics to an operating surface or product-dashboard density to a persuasive story.

## Evidence order

Resolve decisions in this order:

1. User requirements, prohibitions, references, and feedback.
2. Existing brand assets, tokens, content, workflows, and repository conventions.
3. Audience task, environment, risk, and expected familiarity.
4. Relevant production references or established design systems.
5. General frontend judgment.

Never reverse this order to satisfy a trend. Words such as modern, premium, bold, clean, creative, or beautiful express a quality bar, not a style family.

## Brief fidelity gate

Before exploring a visual direction, classify the brief into:

- **Non-negotiable identity:** product category, named era or culture, required content, core interactions, brand assets, explicit style constraints, and prohibited choices.
- **Interpretive qualities:** mood, prestige, playfulness, futurism, minimalism, intensity, and other qualities with several valid visual expressions.
- **Optional mechanisms:** libraries, effects, layout suggestions, or embellishments the user permits but does not require.

Preserve that priority. Creativity operates inside the non-negotiables; it does not replace them. A concept fails immediately when originality weakens product recognition, period accuracy, task clarity, or an explicit constraint.

For a named historical, cultural, platform, or genre reference, identify the observable construction rules that make it recognizable: chrome, materials, type behavior, density, proportions, navigation, controls, imagery, and interaction conventions. Do not reduce the reference to a palette or decorative filter. Apply contemporary accessibility and resilience without erasing the requested identity.

Run a copy-free recognition test before implementation and after rendering: if titles, labels, and explanatory copy disappeared, would a relevant viewer still recognize the requested product category and visual world? If not, return to direction before adding novelty.

## Creative engine

### Find the raw material

Before layout, identify what is genuinely specific to the subject:

- a product object, state, result, transformation, or comparison;
- a repeated user behavior or physical gesture;
- a content structure, dataset, place, process, material, constraint, or point of view;
- an existing brand asset, visual rule, voice, or recognizable interface pattern.

Do not invent fake metrics, decorative metadata, meaningless controls, abstract product evidence, or poetic copy to manufacture specificity.

### Explore relationships, not styles

For a visually important create/redesign task, privately form two or three materially different **structural concepts** before coding. Each concept must specify:

- what owns the first viewport;
- how the visitor moves through or manipulates the content;
- where density rises and falls;
- what changes on mobile;
- which real product evidence carries the composition.

Concepts must differ in information relationship or interaction, not merely palette, font, radius, alignment, or effects. Reject any concept that still works unchanged after swapping the product nouns with an unrelated business. Choose one concept using task clarity, content fit, visual potential, responsive credibility, and implementation feasibility. Do not show a menu unless the user asks.

### Originality gate

Before implementation, audit the chosen concept against the project's existing examples and the model's common frontend defaults. The purpose is not novelty for its own sake; it is to prevent an unrelated visual formula from being mistaken for product character.

Originality is subordinate to the brief fidelity gate. Never distort a required era, platform, product behavior, or recognizable convention merely to differ from prior work.

Treat these as warning signals when they were not requested or derived from real content:

- oversized serif headline plus tiny tracked uppercase labels;
- dark monochrome background with one fluorescent accent;
- centered hero copy facing a decorative 3D object;
- floating glass cards, pill navigation, metric strips, or bento grids;
- an editorial poster composition used for a tool or application;
- gradients, grain, grid lines, orbit diagrams, or cursor effects used as borrowed atmosphere;
- architectural diagrams, galleries, laboratories, archives, or luxury language invented only to make a demo feel designed.

One such device may be appropriate. If the concept depends on several of them without evidence from the brief, reject it and choose a different structure. Do not merely recolor, round, flatten, or rename the same composition.

Write a private one-sentence provenance test: **“This interface could only belong to this product because…”** The sentence must point to a real task, object, content relationship, or interaction. If it points mainly to typography, palette, mood, or effects, exploration is not finished.

For a repository containing prior visual experiments, inspect enough of them to avoid repeating their dominant layout, type hierarchy, palette logic, signature ornament, and interaction model. A new example must differ on at least three of those five axes unless continuity is explicitly requested.

### Motif repetition gate

Maintain a private motif ledger for the current direction and any recent examples visible in the repository. Track only observable choices: light/dark material, type category, accent behavior, boundary treatment, shape family, layout silhouette, image role, signature ornament, and motion model.

Common clusters include dark canvas + mono labels + fluorescent accent + hairlines + flat cards + technical grid, or cream canvas + display serif + oversized headline + archival captions + rounded panels. No cluster is forbidden. It becomes a house style when reused without brief evidence.

If the proposed direction shares three or more prominent motifs with recent unrelated work, replace at least two at the structural or material level unless the current brief explicitly requires them. Changing hue, corner radius, label copy, or line thickness does not count. A required motif, such as connection lines in a node editor, does not justify adding related decoration such as rail borders, crosshairs, mono metadata, or neon dividers.

### Calibrate quality without copying style

When visual quality is central, establish a source of calibration before coding. Prefer user references and existing brand work. Otherwise, when browsing is available, inspect two or three relevant production interfaces from the same product class. Extract relationships rather than tokens:

- what owns the first three seconds;
- how type, imagery, controls, and negative space divide the frame;
- where density changes and why;
- what evidence makes the claim credible;
- which transition or interaction carries continuity.

Do not average references into a mood board and do not reproduce their recognizable composition. Choose one relationship to lead and one to support, then rebuild them from the current product's content. A reference that is attractive but incompatible with the task, mobile layout, reduced motion, or real content is inspiration, not a design contract.

If browsing or rendering is unavailable, do not compensate with fashionable defaults. Work from the product evidence and label visual confidence honestly.

### Spend novelty deliberately

Novelty is a budget, not a score:

- For high-stress, regulated, destructive, or accessibility-critical flows, keep interaction conventions familiar. Put distinction into consequence preview, recovery, spatial clarity, or a precise data relationship.
- For daily tools, commerce, dashboards, and multi-step flows, use at most one task-native interaction or state transition as the signature.
- For landing pages, portfolios, campaigns, and cultural work, allow one assertive compositional signature and one behavioral extension of the same idea.
- For experimental experiences where exploration is the product, stronger spatial or motion systems are allowed, while orientation, escape, semantic access, mobile, performance, and reduced-motion fallbacks remain mandatory.

Give each viewport one visual owner. A second unusual device must extend the same idea rather than compete with it. Put peak density in one region and give adjacent regions enough quiet to restore hierarchy. If the opening, process, gallery, and footer each try to be the memorable moment, choose the one that best proves the product and quiet the rest.

### Build visual character from the chosen concept

Character is the cumulative relationship between scale, proportion, rhythm, alignment, type, color, imagery, shape, depth, and motion. It is not a required gimmick.

- Establish one dominant relationship and let supporting decisions reinforce it.
- Use contrast deliberately: large/small, dense/quiet, rigid/fluid, near/far, static/responsive. A composition with no contrast often feels unfinished; one with equal contrast everywhere feels noisy.
- Make whitespace active. It should frame, separate, delay, or focus, not merely fill unused space.
- Give sections different geometry only when their content relationships differ. Repetition can create rhythm; variation can mark a change. Neither is automatically superior.
- Typography must provide hierarchy and voice appropriate to the subject. Do not use oversized display type, mixed families, tiny uppercase labels, or extreme tracking as automatic creativity.
- Color must establish hierarchy, state, atmosphere, or brand recognition. Do not add an accent simply because the page feels plain.
- Imagery, illustration, Canvas, SVG, WebGL, texture, or generated assets are justified when they carry real content or the chosen experience; never use them to cover weak composition.
- Motion must explain continuity, hierarchy, feedback, spatial change, or subject behavior. Cursor following, parallax, physics, scroll pinning, and 3D are absent unless the product relationship needs them.

Without a brand or reference, do not default to either fashionable spectacle or sterile neutrality. Make a confident decision from the subject's raw material, then judge the render rather than defending the rationale.

### Design the words and assets

- Use final or representative content before tuning the composition. Never use lorem ipsum or vague agency copy as structural evidence.
- Write from the user's side of the screen. Use concrete nouns and active verbs; keep an action's name consistent through control, loading, success, and recovery.
- Let labels identify, captions explain, and actions state the next step. Do not make one string perform all three jobs.
- Inspect available images, logos, illustrations, icons, and data before inventing decoration. Crop around the subject and design around the crop; do not drop an arbitrary asset into leftover space.
- If no suitable image exists, prefer a code-native product artifact, diagram, typographic composition, or purposeful generated asset over generic stock imagery or abstract gradient filler.

## Workflow

1. **Read:** page kind, audience, primary task, required content, constraints, references, stack, and success state.
2. **Inventory:** on redesign, record routes, labels, controls, options, states, data, assets, and behaviors that must survive.
3. **Structure:** set reading order, action hierarchy, content relationships, component boundaries, and responsive priority in grayscale.
4. **Constrain:** apply the brief fidelity gate and record the non-negotiable recognition cues.
5. **Explore:** form structural concepts when visual quality matters; choose one and commit.
6. **Differentiate:** apply the originality and motif repetition gates; record why the result belongs to this product without departing from its required identity.
7. **Systemize:** define only the type, color, spacing, container, shape, image, depth, and motion roles the chosen concept needs.
8. **Prototype:** implement the real task and a small deterministic state model before decorative finish.
9. **Craft:** tune proportion, optical alignment, rhythm, copy, states, transitions, and material consistency in the actual render.
10. **Verify:** inspect required viewports and interactions; correct the highest-order defect and recheck affected views.

For visually important work, use four focused lenses instead of one vague polish pass:

1. **Shape:** confirm audience, task, evidence, silhouette, reading order, and signature relationship before detail.
2. **Critique:** judge hierarchy, clarity, credibility, emotional fit, and resemblance to generic templates in the render.
3. **Harden:** stress content, states, accessibility, responsiveness, performance, interruption, and failure recovery.
4. **Polish:** tune optical alignment, type rhythm, color relationships, transitions, and material finish only after the first three hold.

Do not solve a Shape failure with Polish or a Harden failure with visual decoration.

## Geometry and overlap contract

Creative composition does not waive spatial correctness. Before styling an asymmetric, layered, absolute, sticky, transformed, 3D, or animated region, define its geometry in the initial state and every meaningful interactive state.

Geometry planning is invisible scaffolding, not a visual style. Occupancy maps, alignment rails, bounding regions, stacking plans, responsive grids, and relationship diagrams stay internal unless users need to perceive or manipulate them. Do not turn planning artifacts into borders, hairlines, dot grids, crosshairs, panels, labels, or connector decoration by default.

Render a relationship only when it communicates product content, state, navigation, or an affordance. When a visible line is required, such as a graph edge or canvas connection, let that line carry the relationship; do not echo it across unrelated card edges, headers, minimaps, and section dividers merely for consistency. Visual coherence comes from proportion and behavior as much as repeated marks.

### Occupancy map

At each target viewport, assign every major element a primary region: content, interaction, navigation, decoration, or transition. Confirm that its maximum realistic bounds fit that region after text wrapping, font loading, zoom, and state changes. Two elements may share a region only through an explicit overlap contract.

An overlap is intentional only when all are true:

- one owning container controls both elements;
- foreground and background order are named and stable;
- the obscured area is chosen, not incidental;
- no essential text, control, focus ring, selected value, or meaning is hidden;
- the relationship survives long content and intermediate widths;
- mobile, reduced-motion, and no-hover states have a deliberate equivalent.

Mark the owning container with `data-overlap-owner`. This records intent but never suppresses collision inspection. If these conditions cannot be stated, keep the elements in normal flow or allocate separate grid regions.

### Stateful layering

For components that move, expand, flip, reorder, or spawn content, specify the layer order and destination for every state: resting, hovered/focused, active, selected, exiting, and completed.

- DOM order, visual order, and stacking order must agree with the interaction narrative.
- Later selections must not appear behind earlier selections unless chronological occlusion is the explicit concept and all selected identities remain readable.
- Transformed elements create stacking contexts; inspect them rather than assuming `z-index` on a descendant can escape.
- Reserve destination space before motion begins. Do not let animated items collide with prose or controls while traveling.
- When several items leave a shared stack, move them into dedicated slots or compute deterministic non-colliding positions from selection order.
- Focused and actively manipulated items belong above decorative and resting siblings, while overlays and navigation retain their documented system layers.

### Geometry state matrix

Rendered verification must cover the smallest and largest supported viewport plus relevant intermediate widths, at minimum in these states:

1. initial or empty;
2. first interaction;
3. densest valid state or maximum selection;
4. completion/result;
5. reset, error, or interrupted transition when applicable;
6. long localized copy, 200% zoom, and reduced motion.

At each state, inspect sibling collisions, clipping, stacking order, focus visibility, reserved space, and document overflow. A composition that passes only its initial screenshot is structurally unfinished.

## Product correctness

Identify the object, current state, primary and secondary actions, decision information, latency/failure points, and destination after completion.

- Trace every visible control as **input -> affected state -> visible evidence -> feedback -> recovery or next state**.
- A filter, range, period, comparison, sort, variant, or tab must update all dependent summaries, records, chart domains, labels, and status copy from one state model.
- "Copy" copies with a fallback; "download" produces a file; "save" survives the promised scope; "continue" advances. When a real destination is outside scope, label the prototype behavior honestly.
- Implement task-relevant loading, first-use empty, filtered empty, error, success, disabled, permission, stale/offline, and destructive states.
- Preserve existing routes, workflows, terms, options, states, and analytics-sensitive labels during redesign unless removal is authorized.
- Keep inactive dialogs, panels, carousels, and off-canvas regions hidden or inert so they leave the tab order.
- Never interpolate raw user input into `innerHTML`.

## Implementation

- Inspect the existing framework, rendering model, styling system, tokens, components, icons, fonts, motion dependencies, tests, and preview commands.
- Follow the established stack. Do not add a second styling system, state library, icon family, or component system for convenience.
- Add a dependency only when the requested behavior genuinely needs it and a native implementation would be less reliable or maintainable.
- Use semantic HTML for content and actions even when Canvas or WebGL carries the visual world.
- Extract a component when it repeats meaningfully, owns behavior/state, or creates a useful boundary; avoid wrapper fragmentation.
- Keep state local until sharing is required. Derive values instead of synchronizing redundant state. Clean up listeners, observers, timers, and animation frames.
- Give media stable dimensions, preserve source ratios, and use `cover` only for a deliberate crop.
- Never hide a layout defect with global overflow suppression.

## Responsive behavior

- Inspect 320, 390, 768, 1024, and 1440 CSS pixels when applicable, plus intermediate widths.
- Recompose when content priority changes; otherwise preserve the structure. Mobile must retain the concept, not merely stack or shrink desktop.
- Never hide decision-critical content or actions to make a viewport fit.
- Functional text stays readable; charts and SVG labels must be judged by rendered size, not source attributes.
- Wide tables require a deliberate detail, disclosure, prioritized-column, or contained-scroll strategy. Keep identity and primary actions reachable.
- Every grid/flex ancestor of a wide child needs a shrink path (`min-width: 0`); the owning scroller needs `width/max-width: 100%` and overflow.
- Fixed/sticky UI reserves space and never covers focused content, errors, controls, or the on-screen keyboard.
- Normal-flow content reserves its own space. Intentional overlap belongs to one owning container and needs a non-overlapping narrow-screen and reduced-motion state.
- Mark deliberate overlap with a shared `data-overlap-owner`; this does not waive visual inspection. Never add `data-probe-ignore-collision` just to pass.

## Accessibility and interaction

- Use semantic structure, persistent labels, useful alternative text, visible focus, adequate contrast, and targets suitable for touch.
- DOM order must match reading and keyboard order. Manage focus for dialogs, inserted content, validation summaries, and multi-step transitions, then return it logically.
- Errors explain what happened and how to fix it, preserve values, use stable error nodes, and connect programmatic descriptions without duplication.
- Do not rely on color, hover, animation, or precision dragging for essential meaning or completion.
- Motion communicates feedback, continuity, hierarchy, spatial relationships, or character. Direct manipulation responds immediately; routine controls do not bounce or delay use.
- Honor `prefers-reduced-motion` with a designed stable state, not merely near-zero durations.
- Pause continuous rendering and observers when hidden or offscreen.

## Rendered craft review

Source quality and passing tests do not prove visual quality. Review the real page at normal size and as a thumbnail.

### First viewport

- Is the product or purpose identifiable within seconds?
- Does the correct content or task own attention?
- Is the next action evident without competing calls?
- Does the composition have intentional contrast and balance rather than uniform boxes or accidental emptiness?

### Full experience

- Does the page accumulate meaning, or merely repeat sections?
- Are scale, spacing, type, color, imagery, boundaries, and motion part of one coherent logic?
- Are dense and quiet moments placed for content reasons?
- Does every visual element either communicate, orient, operate, or reinforce the chosen concept?
- Is the result visually resolved without needing the concept statement to excuse it?
- Does it avoid the dominant visual grammar of prior examples unless continuity was requested?
- If the brand name and copy were removed, would the interaction and content geometry still reveal what kind of product this is?

### Visual acceptance

Do not equate technical cleanliness with beauty. A visually important result is accepted only when the rendered page has all of the following:

- a clear visual owner rather than several equally loud ideas;
- deliberate proportion at both viewport scale and component scale;
- a recognizable rhythm that is neither uniformly sparse nor uniformly dense;
- typography fitted to the content and interface behavior, not selected as decoration;
- product evidence integrated into the composition rather than placed in generic containers;
- interaction that strengthens the concept and remains understandable without motion;
- no obvious resemblance to an unrelated starter, previous demo, or fashionable template.

If any two are weak, revise the composition. If the weakness survives one focused correction, replace the concept rather than polishing its surface.

### Subtraction pass

After the first render, name every visible design move beyond required content and controls. Mark the single move carrying the concept. Remove, merge, or quiet the strongest unmarked move before adding polish. Inspect without animation and at thumbnail scale: if the composition only becomes convincing while effects are running, return to structure.

### Mobile

- Does mobile preserve the task, hierarchy, and character?
- Are controls reachable and labels readable without horizontal document overflow?
- Have overlaps, wide graphics, complex interactions, and hover discoveries been translated appropriately?

### Correction order

1. Broken behavior, accessibility, or lost content
2. Overflow, clipping, overlap, and responsive failure
3. Wrong visual owner or weak task hierarchy
4. Flat rhythm, poor proportion, weak typography, or unsupported visual decisions
5. State communication and interaction feel
6. Micro-alignment and decorative finish

For a high-quality visual task, allow up to two focused render corrections. If the page is still unattractive after fixing its highest-order composition problem, replace the structural concept instead of adding effects.

## Deterministic gates

For standalone or rendered HTML, run once:

```bash
python <frontend-craft-directory>/scripts/audit_frontend.py <file-or-directory> --fail-on warning
```

Run `scripts/viewport_probe.js` inside the rendered browser page at inspected widths; it is a browser probe, not a standalone Node command. Zero unresolved `overflowingElements`, `unownedCollisionSuspects`, and `clippedTextSuspects` is required. Also investigate image sizing, tiny rendered SVG text, collapsed chart tracks, and container misalignment.

Exercise pointer, touch-equivalent, and keyboard paths; non-default and boundary range/filter values; 200% zoom; long content; reduced motion; and each distinct action verb.

For delivery, report only the viewports, interaction paths, state variants, and checks actually exercised. If no browser rendering path works, label the result an incomplete draft. Do not claim it is beautiful, polished, responsive, accessible, or visually accepted from source alone.

Stop when the requested task, preserved inventory, required states, geometry gates, and rendered craft checks pass.
