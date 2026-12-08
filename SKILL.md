---
name: frontend-craft
description: Create, redesign, review, or polish frontend interfaces across every web archetype (editorial monographs, modern SaaS, operating consoles, craft commerce, kinetic exhibitions, civic portals) with morphology-adaptive art direction, photographic composition, framework mastery, tactile motion, accessibility, and rendered visual QA. Do not use for backend-only work or native interfaces with no web surface.
---

# Frontend Craft

Create interfaces that are visually magnetic, materially authentic, useful, and unmistakably native to the subject's world. This skill has **no house style** — not a preset template and never a disguised web-app/SaaS skin forced onto editorial, architectural, or cultural work.

## Independence, blueprint & selective loading

This skill is method-driven and archetype-adaptive. Never transplant another skill's preset look, and never retreat into a generic wireframe or monotonous dark-grey dashboard wall.

Load companion tools and references selectively so context stays sharp:

- **Create or Redesign:**
  1. When shell/python execution is permitted, run the dependency-free blueprint resolver first to lock visual morphology, dials, stack guardrails, and detected local assets:
     ```bash
     python <frontend-craft-directory>/scripts/design_blueprint.py "<brief summary and domain keywords>" --project-dir "<workspace>"
     ```
  2. Read `references/design-data.md` (6-archetype morphology matrix, palettes, Vietnamese-ready type pairings, dual-tempo motion values) and `references/micro-craft.md` (archetype boundaries, photographic art direction, magazine collages, quiet forms, tactile motion, code-native centerpieces).
  3. For Next.js, React, Tailwind CSS v4, shadcn/ui, Framer Motion, Vue, Svelte, or Astro repos, also read `references/stack-patterns.md`.
- **Polish, Critique, or Targeted Refinement:** read `references/moves.md` (`polish`, `editorialize`, `quieter`, `bolder`, `typeset`, `animate`, `distill`, `colorize`, `harden`, `clarify`, `adapt`, `onboard`).
- **Pre-flight Anti-Slop Check:** consult `references/slop-rules.md` to catch statistical LLM tells without stripping authentic editorial craft.

## Modes and scope scaling

- **Create:** lock register + visual morphology + dials, explore structural concepts, and build a complete, resolved interface.
- **Redesign:** inventory and preserve existing routes, workflows, fields, and copy contracts, then elevate structure and visual finish.
- **Review:** diagnose structural, visual, interaction, and accessibility defects without editing unless asked.
- **Polish:** refine optical alignment, materiality, typography, or motion on an existing surface without expanding scope.

Scale ceremony to the task:
- **Multi-file repository create/redesign** (when auxiliary docs are permitted): optionally keep `.frontend-craft/PRODUCT.md` and `.frontend-craft/DESIGN.md` for cross-session continuity.
- **Single-file deliverable, constrained workspace, or strict root rules:** keep concept and token choices concise in working reasoning; do **not** emit extra markdown files when workspace rules keep the root clean.

Proceed when the mode is clear. Ask at most one question only when a missing product or visual decision would materially split the architecture.

## Surface register, visual morphology & three dials

First classify the **Surface register** (`Persuade` | `Operate` | `Read` | `Experience`) — one primary register per route. Never apply landing-page theatrics to a dense operating table or sterile admin boxes to a luxury brand monograph.

Second, lock **one Visual Morphology Archetype** (see `references/design-data.md` §1) and calibrate three dials (`VARIANCE`, `MOTION`, `DENSITY`, `1–10`) so **font roles, corner radii, button chrome, surface/form boundaries, spacing rhythm, and motion tempo transform completely** to fit the subject:

1. **`editorial-monograph`** *(luxury hospitality, architecture, galleries, fashion, fine dining, cultural monographs)*:
   - **MAX 2 font families** (light/regular optical serif `300–500` Roman + Italic + humanist sans). **OMIT monospace completely** — set numerals, coordinates, and rates in serif or sans with `tabular-nums`.
   - **`0px–2px` architectural corners (`rounded-none`)**; **ZERO `rounded-full` pills** in headers, hero CTAs, toggles, or forms. Over full-bleed hero photography, prefer a **whisper-light bottom hairline rail** with uppercase text links (`min-h-11` hit area without capsule bulk) + micro-arrow (`↘` / `→`) or an understated hairline-bordered ghost action rather than a heavy opaque block button fighting the photograph.
   - **Borderless stone/paper canvas (`--shadow: none`)** separated by `1px` alpha hairlines (`border-t`/`border-b`) and generous whitespace (`py-28 sm:py-36 lg:py-44`, `max-w-[1440px]`). Concierge/inquiry forms sit directly on the open canvas with bottom-border-only transparent inputs (`border-b bg-transparent`) — **zero shadow-boxed form cards and zero noisy e-commerce cart calculators** unless checkout is explicitly requested.
   - **Meditative motion (`600–950ms cubic-bezier(0.22, 1, 0.36, 1)`)** and optional whisper-subtle `2%–3%` fixed SVG `feTurbulence` mineral/paper grain.
2. **`modern-saas`** *(B2B SaaS, AI platforms, devtools, fintech, productivity launches)*:
   - Expressive geometric/grotesque display + UI sans + monospace **strictly for real code, CLI, JSON, hashes, and telemetry**.
   - Concentric `8px–14px` radii, four-tier tonal depth, tactile `140–220ms` interruptible controls. **Do not default every SaaS brief to a gloomy dark-grey wall** — prefer crisp daylight stone/chalk OR high-contrast dual-surface pacing (light narrative chapters + one dramatic dark interactive product stage) unless dark-first is requested.
   - Pair the interactive hero workspace with a **simultaneous multi-cell Bento/architecture proof & trust rail** (never hide all capabilities behind tabs).
3. **`operating-console`** *(dashboards, admin, analytics, observability, trading, POS)*: compact `6px–8px` radii, dense `16–28px` rhythm, `tabular-nums` everywhere, instant `90–140ms` updates, direct SVG charts & sortable/filterable tables.
4. **`tactile-commerce`** *(specialty retail, hardware, audio, roasteries, apparel, D2C)*: product specimen/photography owns `55%–65%` of first viewport, physical packaging cues, tactile swatches, transparent unit/shipping math.
5. **`kinetic-exhibition`** *(creative studios, interactive stories, WebGL/Canvas showcases, flagship layout choreography, cultural events)*: bold display scale (`clamp(3rem, 7vw, 6.8rem)`), **native-scroll spatial layout choreography** (combining at least 3 distinct spatial mechanics: pinned `clip-path` portal expansion, vertical-to-horizontal exhibition corridor, FLIP `layoutId` morphing mosaic, sticky Z-depth card peel, or velocity-reactive kinetic ribbons — never 4 flat stacked 2-column sections!) + 60fps procedural Canvas/shader alternating with `96–160px` museum quiet space, `overflow-x: clip` sticky safety, and fail-open visibility.
6. **`civic-trust`** *(healthcare, public sector, banking/legal portals, accessibility-critical)*: conventional `4px–8px` visible borders (`>= 3:1`), `7:1+` body contrast target, high-x-height native sans, focusable error summaries.

## Evidence order & brief fidelity

Resolve every decision in this exact order:

1. User requirements, explicit style/era requests, prohibitions, references, and workspace rules.
2. Existing brand assets, local photography, tokens, content, workflows, and repository conventions.
3. Audience task, usage environment, script/language (e.g., Vietnamese diacritics), and familiarity needs.
4. Relevant production references or established design systems.
5. General frontend judgment.

Run a **copy-free recognition test** before and after building: strip the logo and hero headline — do the morphology, spatial cadence, photography/artifact, tonal material, and controls still immediately announce this exact product?

## Creative engine — dual media doctrine

### 1A. When real photography or brand media is supplied

Never treat photography as passive filler inside rigid boxes (see `references/micro-craft.md` §4):
- **Visually inspect every local image before designing:** note natural aspect ratio, focal subject position (e.g., pavilion on right third -> anchor hero copy left), high-luminance mist/sky zones requiring localized directional scrims (`>= 4.5:1`), and dominant mineral/wood hues for `--surface` and `--accent`.
- **Page-wide storyboard with ZERO back-to-back duplicates:** allocate every available photo across chapters upfront. Never repeat the exact same photograph in two consecutive sections, and never initialize an interactive gallery's default tab to the exact photo displayed immediately above it.
- **Layered editorial diptychs & passe-partout collages:** on `editorial-monograph` and `tactile-commerce` pages, compose at least one counter-weighted spread where a secondary detail plate (`40%–48%` width) overlaps a primary plate (`sm:-mt-20` to `sm:-mt-28`) framed by an `8px–12px` `--surface` mat border on desktop (`sm+`), cleanly unstacking on mobile (`< 640px`), inside a shared `data-overlap-owner`.
- **Unobstructed subjects & pure single-scene transitions:** place long narrative captions **below/outside** mid-page cinema plates. Crossfade cleanly from 100% Scene A to 100% Scene B (`AnimatePresence`) — **never muddy double-expose two different photographs via a partial-opacity range slider**. On `< 640px` mobile heroes, preserve the focal architectural subject cleanly (unobstructed top media stage feathering into the tonal bed OR responsive `object-position` above the bottom scrim — never a giant empty black void or text crushing the building).

### 1B. When no photography is supplied

- **Never leave a bare text hero, never build fake empty `div` window chrome, and NEVER paste off-topic stock URLs** (e.g., random landscapes/animals on technical products).
- Build **one domain-authentic, interactive code-native centerpiece** (`references/micro-craft.md` §7): an operable live workflow/DAG canvas, crisp SVG telemetry chart with hover scrubber, tactile configurator, or archival specimen sheet. On SaaS pages, follow with a simultaneous multi-facet capability showcase + ecosystem trust proof.

### 2. Explore structural concepts & originality gates

Privately form 2–3 distinct structural concepts (varying first-viewport owner, density rhythm, and mobile recomposition) and commit to the strongest one with a one-sentence provenance anchor: *“This interface could only belong to this product because…”*.

Audit against `references/slop-rules.md` — eliminate statistical AI reflexes (SaaS hype pills, 3 equal icon-top feature cards, purple/cyan neon halos, box-in-box nesting, mismatched pastel SaaS buttons on earth-toned architecture) while **preserving** genuine editorial craft (quiet chapter markers `Chương I — ...`, two-beat light Roman + Italic serif headlines, authentic site coordinates).

## Materiality, typography, chrome & motion

Apply the archetype-calibrated engineering primitives in `references/micro-craft.md` and `references/stack-patterns.md`:

- **Archetype-matched surfaces & themes:** Define semantic CSS custom properties (`--surface-sunken`, `--surface`, `--surface-raised`, `--surface-overlay`, `--ink`, `--ink-secondary`, `--ink-muted`, `--accent`, `--border-hairline`, `--border-strong`). Avoid pure `#000000` / `#FFFFFF`; tint neutrals `2%–4%` toward the material hue. Ship coherent light/dark (or dawn/twilight) parity when appropriate to the brief.
- **Sculpted typography & Vietnamese script safety:** Set decisive hierarchy (`>= 1.25x` operating, `>= 1.333x` persuasive/editorial), `text-wrap: balance` on headings, `text-wrap: pretty` on prose (`60–72ch`), and `font-variant-numeric: tabular-nums` on every dynamic or aligned figure. For Vietnamese, load verified `vietnamese` subsets (`Cormorant Garamond` `300–500` normal + italic, `Newsreader`, `Literata`, `Bricolage Grotesque`, `Be Vietnam Pro`, `Sora`, `Archivo`, `IBM Plex Sans`), test display `line-height` (`1.08–1.20`) free of diacritic clash, and set `whitespace-nowrap` on short chapter prefixes (`Chương I`, `01 ·`) so narrow viewports never split them across two lines. On `editorial-monograph` pages, reserve colored or italic two-beat display emphasis for **at most 1–2 focal headings across the entire page** (typically the Hero `H1` or one pull-quote), keeping all remaining `H2`/`H3` headings in pure, serene monochrome `--ink` Roman.
- **Visual Calm & Subtraction Law (Anti-Clutter):**
  - **Strict viewport element budget:** Allow **max 1 primary focal gesture per spread** and **max 3 metadata points per item** formatted inline on one quiet middot line (`A · B · C`) rather than multi-column bordered mini-tables plus footnotes. If a chapter combines a manifesto AND a collage diptych, split them into two airy sequential spreads (`96–144px` apart) or keep the companion column static and sparse (`<= 4` short items) so negative space owns `35%–45%` of the frame.
  - **Zero duplicate CTAs & zero micro-chrome clutter:** Never place two links pointing to the same destination inside one section; omit redundant `"Viewing 01 / 05"` status chrome, floating top-right intro blurbs opposite every `H2`, and unnecessary borders around `- / +` stepper buttons (use open inline controls along one single bottom hairline).
  - **Clean mobile masthead (`<= 3` items below `640px`):** Display at most 2–3 visible controls on narrow mobile headers (Brand Wordmark left + Menu trigger and at most 1 compact icon toggle right); move secondary CTAs into the drawer and hero so the mobile top bar never feels cramped.
- **Opaque scrolled sticky headers, overflow-proof code & mobile action reflow:**
  - Any fixed/sticky header over hero imagery or scrolling text MUST switch at `scrollY > 32px` to `>= 84%–90%` background opacity + `backdrop-blur-md` + `1px` bottom hairline, paired with `scroll-padding-top` on `html`, so scrolled content never bleeds behind nav links.
  - Wrap `<pre>`, `<code>`, JSON inspectors, and wide matrices inside `min-w-0` + `overflow-x-auto` so lines never clip silently at container edges.
  - Below `480px`, stack multi-word CTA pairs full-width (`flex-col sm:flex-row`, `w-full sm:w-auto`) and keep tab bars in crisp `grid-cols-2 sm:grid-cols-4` or scrollable `whitespace-nowrap` rails.
- **Morphology-calibrated motion, layout choreography & reduced-motion:** Animate only compositor-safe properties (`transform`, `opacity`, `clip-path`) or CSS Grid `0fr -> 1fr` — never `transition: all` / `transition-all`. Use meditative `600–950ms` dissolves on `editorial-monograph` and crisp interruptible `140–220ms` press/tab physics on `modern-saas`/`operating-console`. On flagship creative / `kinetic-exhibition` surfaces, break vertical-stack monotony using **native-scroll spatial choreography** (`position: sticky` tracks + `useScroll`/`useTransform` `clip-path` portal expansion, vertical-to-horizontal gallery corridors, `layoutId` FLIP mosaic morphing, sticky Z-depth card peels — see `references/micro-craft.md` §8 & `references/stack-patterns.md` §3). **Sticky-Scroll CSS Law:** set `overflow-x: clip` (NEVER `overflow-x: hidden`) on `html`/`body` and ancestors of sticky scroll tracks so `position: sticky` never breaks, and never hijack native wheel events with `preventDefault()`. Honor `prefers-reduced-motion` by unpinning tall tracks cleanly while keeping crisp `100ms` state acknowledgment.

## Workflow

1. **Read, Detect & Inspect:** run `scripts/design_blueprint.py` (when available), detect stack/packages from `package.json`, visually inspect any local photography, and lock Register + Morphology Archetype + 3 Dials.
2. **Systemize & Storyboard:** define semantic theme tokens, script-safe font pairings (no mono on `editorial-monograph`), photo storyboard (zero adjacent reuse), and section silhouette rhythm.
3. **Prototype Truthfully:** build semantic HTML/modular components with coherent state (**input -> state -> dependent views -> feedback -> recovery**) matching the surface's form/interaction tone (quiet concierge letter vs. live SaaS configurator).
4. **Craft & Harden:** run four focused passes — **Shape** (silhouette, visual owner, collage/rails) -> **Critique** (`references/slop-rules.md`, subtract competing chrome) -> **Harden** (`320px`, `390px`, `768px`, `1440px`, `200%` zoom, opaque sticky scroll, `min-w-0` code overflow, `inert` on modals, keyboard flow, Vietnamese wrapping) -> **Polish** (`references/micro-craft.md`).
5. **Verify in Render:** run static audits and browser probes; fix defects in priority order (broken behavior/a11y -> overflow/bleed/clipping/contrast -> hierarchy -> micro-polish).

## Geometry and overlap contract

- **Authored editorial overlap is welcomed** (e.g., passe-partout inset photograph overlapping a primary spread on `sm+` with `8px–12px` surface mat border, cleanly unstacked on `< 640px`) when wrapped in one shared `data-overlap-owner` ancestor with deterministic stacking, zero obscured essential text/controls/focus rings, and clean reduced-motion behavior. Never add `data-probe-ignore-collision` to silence a real bug.
- Every flex/grid ancestor of wide content requires `min-width: 0`.
- Keep closed drawers, modals, and inactive panels `hidden` or `inert`; when a modal/drawer opens, set `inert` on `<main>`, trap `Tab`, and restore focus on `Escape`. Never interpolate untrusted input into `innerHTML`.

## Named moves (targeted iteration)

When refining a specific region, apply one named move per pass from `references/moves.md` (`polish`, `editorialize`, `quieter`, `bolder`, `typeset`, `animate`, `distill`, `colorize`, `harden`, `clarify`, `adapt`, `onboard`) with a stated target and measurable exit criterion.

## Deterministic gates

When shell/python execution is permitted, run the dependency-free static audit (on built HTML or with `--check-source` on `.tsx`/`.jsx`/`.vue`/`.svelte`/`.css` component trees):

```bash
python <frontend-craft-directory>/scripts/audit_frontend.py <file-or-directory> --fail-on warning
python <frontend-craft-directory>/scripts/audit_frontend.py <src-directory> --check-source --fail-on warning
```

When browser evaluation is available, run `scripts/viewport_probe.js` and `scripts/render_audit.js` across inspected widths (`320`, `390`, `768`, `1024`, `1440` CSS px) and themes:
- `viewport_probe.js`: require `0` unresolved `overflowingElements`, `unownedCollisionSuspects`, `clippedTextSuspects`, and `hiddenContentSuspects`.
- `render_audit.js`: require `contrastSuspects: 0`, `undersizedTargets: 0` (`< 24px`), `headingIssues: 0`, and `textOverflowSuspects: 0` (including `<pre>`/`<code>` blocks).

### Countable pre-flight

| Check | Requirement |
| --- | --- |
| Morphology fidelity | `editorial-monograph` ships `0` mono fonts, `0` `rounded-full` pills, and `0` shadow-boxed form cards |
| Generic SaaS hype pill badges (`✨ AI-POWERED` / `BETA`) | `0` (quiet typographic chapter/folio eyebrows like `Chương I — ...` welcome on editorial pages with `whitespace-nowrap`) |
| Back-to-back duplicate photos or muddy 2-photo opacity sliders | `0` (never repeat the same photo in adjacent sections or default gallery tab) |
| Sticky header scroll bleed or clipped `<pre>`/`<code>`/JSON | `0` (`>= 84%` frosted scrolled header + `min-w-0` + `overflow-x-auto`) |
| Three-equal-card icon feature rows as page skeleton | `0` |
| Distinct section layout silhouettes | At least 3 across 5+ sections; max 2 identical silhouettes back-to-back |
| Heading italic/color split repetition | Max 2 focal headings per page (keep remaining `H2`/`H3` monochrome Roman) |
| Mobile masthead items (`< 640px`) & duplicate CTAs | Max 3 visible mobile header items; `0` duplicate CTAs within one section |
| LLM em-dash sentence chains | `<= 1` em-dash per paragraph (en-dashes allowed for numeric/time ranges) |
| Dead controls or `transition: all` / `transition-all` | `0` |
| Document horizontal overflow or clipped text at `320px` / `390px` | `0` |

Report only checks, viewports, themes, and interaction paths actually exercised.
