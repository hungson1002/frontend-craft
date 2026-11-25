---
name: frontend-craft
description: Create, redesign, review, or polish frontend interfaces with brief-led creative direction, material depth, tactile micro-interactions, product correctness, responsive accessibility, and rendered visual QA. Use for web pages, brand experiences, product surfaces, dashboards, commerce, forms, portfolios, and design systems. Do not use for backend-only work or native interfaces with no web surface.
---

# Frontend Craft

Create interfaces that are visually magnetic, tactile, useful, and unmistakably particular to the current product. This skill has no house style. It must neither imitate another frontend skill's preset look nor retreat into a dry, flat engineering wireframe.

## Independence and selective loading

This skill is method-driven, not descended from a visual preset. Do not load, imitate, or treat Anthropic's `frontend-design` skill as an art-direction authority, and never transplant another skill's palette, font habit, page skeleton, or demo copy into the output.

Load companion references selectively so context stays lean and sharp:

- **Create or Redesign:** read `references/design-data.md` (palettes with light/dark parity, Vietnamese-ready type pairings, optical scales, domain centerpieces, chart & motion values) and `references/micro-craft.md` (four-tier tonal surfaces, alpha borders, concentric radii, tactile press physics, interruptible transitions).
- **Polish, Critique, or Targeted Refinement:** read `references/moves.md` (`polish`, `quieter`, `bolder`, `typeset`, `animate`, `distill`, `colorize`, `harden`, `clarify`, `adapt`, `onboard`).
- **Pre-flight Anti-Slop Check:** consult `references/slop-rules.md` to eliminate statistical LLM tells before finalizing.

## Modes and scope scaling

- **Create:** explore, commit to a structural concept, and build a complete, resolved interface.
- **Redesign:** inventory and preserve existing routes, workflows, fields, and copy contracts, then elevate structure and finish.
- **Review:** diagnose structural, visual, interaction, and accessibility defects without editing unless asked.
- **Polish:** refine optical alignment, materiality, typography, or motion on an existing surface without expanding scope.

Scale ceremony to the task:
- **Multi-file repository create/redesign** (when writing auxiliary files is permitted): maintain `.frontend-craft/PRODUCT.md` and `.frontend-craft/DESIGN.md` as cross-session memory.
- **Single-file deliverable (e.g., standalone `index.html`), constrained sandbox, or narrow component polish:** keep product and token decisions concise in working reasoning; do **not** emit extra markdown files when workspace rules restrict output files.

Proceed when the mode is clear. Ask at most one question only when a missing product or visual choice would materially change the architecture.

## Surface register

Classify the surface before deciding how expressive it should be:

- **Persuade:** landing, campaign, launch, brand story, portfolio. Art direction, tonal materiality, and an interactive product centerpiece lead; claims still require credible proof and effortless conversion.
- **Operate:** application, dashboard, commerce, configurator, form, admin. Task speed, state clarity, scanability, and tactile responsiveness outrank theatrical effects.
- **Read:** documentation, editorial, archive, knowledge surface. Typographic voice, measure, rhythm, and effortless wayfinding lead.
- **Experience:** interactive story, exhibition, creative tool. Spatial, procedural Canvas/WebGL, and kinetic choreography systems lead (see `references/micro-craft.md` §6) while orientation, fail-open scroll visibility, keyboard/semantic access, mobile usability, and reduced-motion parity remain intact.

Mixed surfaces pick one primary register per route. Never apply landing-page theatrics to a dense operating table or sterile admin boxes to a persuasive brand story.

## Evidence order & brief fidelity

Resolve every decision in this exact order:

1. User requirements, explicit style/era requests, prohibitions, references, and workspace rules.
2. Existing brand assets, tokens, content, workflows, and repository conventions.
3. Audience task, usage environment, script/language (e.g., Vietnamese diacritics), and familiarity needs.
4. Relevant production references or established design systems.
5. General frontend judgment.

Never reverse this order to chase a trend. Words like *modern, premium, xịn, clean, bold, refined* set a craft bar, not a preset template.

Before coding, separate the brief into:
- **Non-negotiable identity:** product category, named era/culture/genre, required content, core workflows, brand tokens, and explicit constraints.
- **Interpretive qualities:** warmth, prestige, calm, precision, energy — qualities with multiple valid structural expressions.
- **Optional mechanisms:** libraries or embellishments permitted if they genuinely serve the task.

Run a **copy-free recognition test** before and after building: if the brand name and hero headline disappeared, would the layout silhouette, interactive artifact, tonal material, and controls still reveal what kind of product this is? If it looks like a generic SaaS template with swapped nouns, redesign the structure.

## Creative engine

### 1. Ground in domain raw material & bespoke centerpieces

Identify what is genuinely specific to the subject: its core object, unit of work, transformation, sensory profile, dataset, ritual, or physical gesture.

When no real photographs are supplied, **never leave a bare text hero and never build fake SaaS window chrome out of empty `div`s**. Construct **one domain-authentic, interactive code-native centerpiece** (see `references/micro-craft.md` §5 and `references/design-data.md`): e.g., an operable SVG tasting/flavor instrument, a live brew/pricing/capacity configurator with real calculated outputs, a comparative telemetry canvas, or an archival specimen sheet with live filters.

### 2. Explore structural concepts, not surface skins

For visually important Create/Redesign work, privately form 2–3 distinct **structural concepts** differing in first-viewport owner, user manipulation model, density rhythm, and mobile recomposition — not merely font or color swaps. Commit to the strongest one.

Write a private one-sentence provenance anchor: *“This interface could only belong to this product because…”* anchored in a concrete object, data relationship, or interaction.

### 3. Originality & motif repetition gates

Audit your chosen direction against statistical LLM defaults (`references/slop-rules.md`) and any prior examples in the repository:
- Avoid unprompted reflex clusters: three equal icon-top feature cards, reflex marketing pills/eyebrows above every heading, purple/cyan gradients, glowing halos, nested box-in-box cards, fake metric walls (`99.9% / 10x / 50K+`), and default display faces (`Inter`, `Roboto`, `Geist`, `Fraunces`, `Plus Jakarta Sans`, `Space Grotesk`).
- If the repository contains prior examples or `.frontend-craft/DESIGN.md`, differ on at least **three** observable axes (light/dark material, type category, accent role, boundary treatment, shape family, layout silhouette, centerpiece model, motion feel) unless brand continuity is requested.
- Spend novelty deliberately: give each viewport **one clear visual owner** and surround peak density with quiet breathing room so hierarchy reads effortlessly at thumbnail scale.

## Materiality, optical craft, and tactile motion ("Đẹp, Xịn, Mịn")

Technical correctness without sensory craft feels unfinished. Apply the engineering primitives in `references/micro-craft.md`:

- **Four-tier tonal depth & dual-theme parity:** Define semantic CSS custom properties (`--surface-sunken`, `--surface`, `--surface-raised`, `--surface-overlay`, `--ink`, `--ink-muted`, `--accent`, `--accent-ink`). Consumer-facing pages ship **both light and dark presentations** (respecting `prefers-color-scheme` plus an accessible theme toggle when appropriate) unless the brief locks one theme. Avoid pure `#000000` or `#FFFFFF`; tint neutrals `2%–4%` toward the material hue.
- **Hairline alpha borders & physical elevation:** Use `color-mix(in oklab, var(--ink) 9%, transparent)` (light) / `13%` (dark) instead of opaque grey hexes. Pair raised surfaces with whisper-light layered shadows in light mode and stepped surface lightness + `inset 0 1px 0` specular top highlights in dark mode.
- **Optical geometry & concentric radii:** Lock major vertical edges onto **2–3 shared alignment rails** per viewport. Enforce concentric nested border radii (`R_inner = max(0px, R_outer - padding)`) so inner frames never pinch corners. Match inline SVG icon stroke weights (`1.5px–1.75px`, round caps/joins) across the entire interface; never use emojis as UI icons.
- **Typographic craft & Vietnamese diacritic safety:** Set a decisive scale (`>= 1.25x` steps), `text-wrap: balance` on headings, `text-wrap: pretty` on prose (`60–72ch`), and `font-variant-numeric: tabular-nums` on every price, counter, timestamp, slider readout, table column, and chart axis so dynamic updates never jitter horizontally. When rendering **Vietnamese**, serve fonts with verified Vietnamese subsets (`Be Vietnam Pro`, `Bricolage Grotesque`, `Newsreader`, `Literata`, `Sora`, `Archivo`, `IBM Plex Sans`) and set display heading `line-height: 1.16–1.24` so stacked tone marks (`ấ, ề, ổ, ữ, ậ`) never clip or collide.
- **Tactile press & fluid state choreography:** Interactive buttons, pills, and cards respond within `110–150ms cubic-bezier(0.22, 1, 0.36, 1)` with subtle `:active` compression (`scale(0.985)` or `translateY(1px)`). Animate only compositor-safe properties (`transform`, `opacity`, `clip-path`) or CSS Grid `0fr -> 1fr` for disclosures — never `transition: all`. Filter, tab, sort, and chart updates must be **interruptible** (`180–240ms cubic-bezier(0.16, 1, 0.3, 1)`), updating dependent counts, charts, and summaries synchronously without locking clicks. Honor `prefers-reduced-motion` by removing spatial travel while keeping crisp `100ms` opacity/color state acknowledgment.

## Workflow

1. **Read & Inventory:** identify register, audience, task, script/locale, stack, and constraints. On redesigns, inventory routes, anchor IDs, field names/order, labels, analytics hooks, and states that must survive untouched.
2. **Concept & Systemize:** choose the structural concept, centerpiece interaction, semantic theme tokens (light & dark), script-safe type scale, and spacing rhythm (`references/design-data.md`).
3. **Prototype Truthfully:** build semantic HTML and a single coherent state model first (**input -> state -> dependent views/charts/totals -> feedback -> recovery**). Every visible filter, search, tab, sort, stepper, configurator, copy/download button, or form must genuinely work.
4. **Craft & Harden:** apply four focused passes — **Shape** (silhouette, visual owner, alignment rails) -> **Critique** (slop check, copy clarity, subtraction of competing gimmicks) -> **Harden** (`320px`, `200%` zoom, empty/error/boundary states, `inert` on hidden overlays, keyboard focus flow, Vietnamese/long-copy wrapping) -> **Polish** (`references/micro-craft.md` optical radii, alpha borders, tabular numerals, tactile `:active` & smooth transitions).
5. **Verify in Render:** run deterministic static and browser probes; fix defects in priority order (broken behavior/a11y -> overflow/collision/contrast -> hierarchy -> micro-polish).

## Geometry and overlap contract

Before styling layered, sticky, absolute, transformed, or animated regions, verify spatial bounds across **initial, active/expanded, densest selection, empty/error, `320px`, and `200%` zoom** states:

- Keep geometry scaffolding invisible: do not turn internal grid plans into gratuitous crosshairs, mono coordinates, or connector lines unless the product itself is a spatial/node instrument.
- Two elements may overlap only under an explicit contract: one shared owning container marked with `data-overlap-owner`, deterministic stacking order, zero obscured essential text/controls/focus rings, and a clean narrow-screen + reduced-motion layout. Never add `data-probe-ignore-collision` to silence a defect.
- Every flex/grid ancestor of wide content needs `min-width: 0`; wide tables or matrices need an intentional mobile priority, disclosure, or contained-scroll pattern without horizontal document overflow.
- Keep closed drawers, modals, and inactive tab panels `hidden` or `inert` so focus never escapes into invisible DOM; conversely, when a modal or slide-over drawer opens, set `inert` on `<main>` (and trap `Tab` / restore focus on `Escape`) so keyboard focus stays inside the active layer. Never interpolate untrusted input into `innerHTML`.

## Named moves (for targeted iteration)

When steering or refining a specific region rather than building from scratch, apply one named move per pass from `references/moves.md` (`polish`, `quieter`, `bolder`, `typeset`, `animate`, `distill`, `colorize`, `harden`, `clarify`, `adapt`, `onboard`) with a stated target and measurable exit criterion.

## Deterministic gates

When shell/python execution is permitted, run the dependency-free static audit:

```bash
python <frontend-craft-directory>/scripts/audit_frontend.py <file-or-directory> --fail-on warning
```

When browser evaluation is available, evaluate both `scripts/viewport_probe.js` and `scripts/render_audit.js` at inspected widths (`320`, `390`, `768`, `1024`, `1440` CSS px as applicable) across both light and dark themes:

- `viewport_probe.js`: require `0` unresolved `overflowingElements`, `unownedCollisionSuspects`, and `clippedTextSuspects`; resolve container misalignments and tiny SVG labels.
- `render_audit.js`: require `contrastSuspects: 0` (body `>= 4.5:1`, large `>= 3:1` against resolved blended backgrounds), `undersizedTargets: 0` (`< 24px`), `headingIssues: 0` (single visible `h1`, no skipped levels), and `textOverflowSuspects: 0`. Justify or fix any `tapTargetSuspects` below `44px`.

### Countable pre-flight

Verify on the built surface before delivery:

| Check | Requirement |
| --- | --- |
| Hero text elements | Max 4 (headline, subtext, CTA/control group, optional semantic metadata) |
| Unprompted marketing eyebrows / pills | `0` (allowed only when brief-mandated or encoding real data metadata) |
| Three-equal-card feature rows as page skeleton | `0` |
| Type hierarchy steps | `>= 1.25x` scale ratio; `tabular-nums` on dynamic/aligned figures |
| Distinct section layout silhouettes | At least 3 across 5+ sections; max 2 identical silhouettes back-to-back |
| Decorative purple/neon glows, gradient text, side-stripes | `0` unless explicitly owned by the brand brief |
| Em/en dashes in visible copy | `0` in headlines/controls; `< 1` per 500 chars in body |
| Dead or purely cosmetic interactive controls | `0` (every control updates real state and dependent views) |
| Document horizontal overflow or clipped text at `320px` | `0` |

Report only checks, viewports, themes, and interaction paths actually exercised. If browser rendering is unavailable in the current environment, state that honestly rather than claiming visual verification from source alone.
