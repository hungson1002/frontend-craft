# Micro-craft, materiality, and tactile motion

What separates an interface that feels authored ("đẹp, xịn, mịn") from a merely correct wireframe is tonal surface depth, optical geometry, tactile response, and domain-specific visual artifacts. Apply these rules during Systemize, Prototype, and Craft.

## 1. Tonal surface hierarchy (never flat paint)

Flat uniform backgrounds paired with opaque `#ccc` borders read as raw engineering scaffolds. Build quiet physical depth through four semantic surface tiers in both light and dark themes:

- `--surface-sunken`: page canvas, inset wells, code blocks, track backgrounds.
- `--surface`: primary reading and operating plane.
- `--surface-raised`: elevated cards, active rows, segmented control thumbs, floating sheets.
- `--surface-overlay`: popovers, drawers, modals, command palettes.

### Border and elevation physics

- **Hairline alpha borders:** Never bind opaque grey hexes to borders. Use `color-mix(in oklab, var(--ink) 9%, transparent)` in light themes and `color-mix(in oklab, var(--ink) 13%, transparent)` in dark themes so edges blend seamlessly across tinted surfaces.
- **Choose edge OR elevation per tier, or pair whisper-light:**
  - *Flat / architectural worlds:* crisp `1px` alpha hairlines, zero blur shadow.
  - *Tactile / layered worlds:* combine a `1px` outer alpha border with a dual-layer ambient + key shadow (`0 1px 2px rgba(0,0,0,0.04), 0 10px 28px -8px rgba(0,0,0,0.08)` in light). In dark themes, drop shadows disappear; convey elevation by stepping surface lightness up (`+4%` to `+7%` L) and adding a specular top edge (`box-shadow: inset 0 1px 0 rgba(255,255,255,0.07)`).
- **Tinted neutrals:** Mix `2%–4%` of the primary brand or material hue into `--surface`, `--surface-sunken`, and `--ink-muted` so the palette belongs to one physical room rather than neutral grey plus a pasted accent.

## 2. Optical geometry and alignment

Mathematical equality often looks optically wrong. Tune geometry for the human eye:

- **Concentric border radii:** When a rounded child sits inside a padded rounded parent, enforce `R_inner = max(0px, R_outer - padding)`. Putting a `16px` inner image inside a `16px` card with `10px` padding creates pinched, amateurish corners (`R_inner` must be `6px`).
- **Strict vertical alignment rails:** Lock major left edges across sections onto **2–3 shared vertical axes** per viewport. Near-miss offsets of `4–12px` between headings, form fields, and data columns read as sloppy layout.
- **Compact single-row header across all widths (`<= 68px`):** On desktop (`>= 768px`), set `white-space: nowrap` on nav items, cap primary links at 4–5 concise labels, and leave `>= 24px` flex gap so navigation never wraps to two lines or collides with brand subtitles. Below `768px`, collapse secondary links into a compact menu/drawer trigger (`>= 44px`) so both the hero headline and a glimpse of the visual centerpiece appear inside the first mobile viewport.
- **Optical icon and button balance:**
  - Triangular/directional glyphs (play, chevron-right, send) shift `1px` toward their point inside circular or square containers.
  - Pill buttons require `1.35x–1.6x` more horizontal padding than vertical padding so rounded caps do not crowd the first and last letter.
  - Match icon stroke weight (`1.5px` or `1.75px`, `stroke-linecap="round"`, `stroke-linejoin="round"`) to the body font weight across the entire page. Never mix filled, thin-line, and emoji icons in one system.

## 3. Typographic precision and script safety

- **Wrapping discipline:** Apply `text-wrap: balance` to `h1`–`h3` and compact callouts so headlines never leave a single orphan word on the final line. Apply `text-wrap: pretty` to body paragraphs (`max-width: 62ch–70ch`).
- **Tabular numerals everywhere numbers change or align:** Apply `font-variant-numeric: tabular-nums` to prices, counters, KPIs, timestamps, sliders, badge counts, table columns, and chart axes. Updating a filter or stepper must never cause horizontal layout jitter.
- **Script-aware leading (Vietnamese vs. pure ASCII):**
  - Pure ASCII display type (`48px+`) looks sharpest at tight leading (`0.98–1.08`) and slight negative tracking (`-0.02em` to `-0.035em`).
  - **Vietnamese display type** carries stacked diacritics (`ấ, ề, ổ, ữ, ậ`). Tight leading clips or collides tone marks across lines. For Vietnamese headings, keep `line-height: 1.16–1.24`, keep `letter-spacing >= -0.015em`, and never apply `overflow: hidden` tightly around heading boxes.

## 4. Tactile physics and fluid state choreography

Interfaces feel "mịn" (silky and responsive) when every direct action has immediate physical acknowledgment and state transitions preserve spatial continuity:

- **Tactile press & hover acknowledgment:**
  - Buttons, filter pills, and interactive cards respond within `110–150ms` using `cubic-bezier(0.22, 1, 0.36, 1)`.
  - `:hover` subtly shifts surface luminance or border contrast (`14% -> 24%` ink alpha).
  - `:active` applies subtle physical compression: `transform: scale(0.985)` or `translateY(1px)` on buttons/chips (never scale large multi-line containers, which blurs subpixel text).
- **Compositor-friendly properties only:** Animate `transform`, `opacity`, and `clip-path`. For expandable panels/accordions, animate CSS Grid rows (`grid-template-rows: 0fr -> 1fr` with `min-height: 0` on the inner wrapper) instead of `height` or `max-height` hacks. Never write `transition: all`.
- **Interruptible live transitions:**
  - Clicking rapidly across tabs, filters, variants, or steppers must never lock controls or flash blank frames.
  - Give segmented controls and tabs a smooth active indicator or crisp `160–220ms cubic-bezier(0.16, 1, 0.3, 1)` cross-fade + micro-translate (`4px–6px`) on updated views.
  - When filtering or recalculating SVG charts, gauges, or totals, interpolate bar widths/heights, SVG `stroke-dashoffset`/coordinates, or numeric deltas smoothly while keeping DOM state synchronous for screen readers and probes.
- **Designed `prefers-reduced-motion`:** Never nuke every transition to `0ms` globally if state feedback disappears. Remove spatial travel (`translate`, `scale`, parallax, auto-play) while preserving fast `90–120ms` opacity and color transitions so buttons and tabs still acknowledge input.

## 5. Bespoke code-native centerpieces (when photography is absent)

When a brief supplies no real photography, neither leave a bare text-only hero nor fabricate fake SaaS window chrome out of empty `div`s. Build **one interactive, domain-authentic visual artifact** that carries the hero or primary section:

- **Craft, F&B, physical goods, hospitality:** Interactive SVG sensory/flavor wheel, roast/blend/ratio calculator with live visual vessel fill, archival batch specimen card with tactile perforations/stamps, or material cross-section diagram with clickable callouts.
- **Analytics, fintech, operations, SaaS:** Real interactive data instrument (custom crisp SVG multi-series chart with hover crosshair/focus scrubber, cohort matrix, or live pricing/ROI/capacity simulator) backed by a coherent state dataset.
- **Developer tools, systems, audio/creative tools:** Live interactive playground, signal/node routing diagram with real toggleable paths, syntax-highlighted live output diff, or tactile rotary/slider control strip that mutates the preview in real time.
- **Editorial, education, cultural events:** Interactive timetable/stage matrix, annotated timeline scrubber, or kinetic typographic index with instant filter and detail drawer.

## 6. High-expression kinetic & procedural craft (`Experience` & flagship `Persuade`)

When a brief explicitly calls for showcase aesthetics, immersive art direction, or peak visual effects ("chuẩn thẩm mỹ, hiệu ứng đỉnh chóp", exhibitions, flagship launches, creative studios), elevate sensory ambition without falling into cheap neon slop:

- **Subject-driven procedural Canvas / WebGL:** Build a 60fps `<canvas>` or shader centerpiece driven by real mathematical physics of the subject — e.g., Chladni standing-wave nodal patterns, harmonic interference ripples, orbital/pendulum kinematics, optical light caustics, or fluid particle fields. Scale cleanly by `Math.min(window.devicePixelRatio || 1, 2)`, pause `requestAnimationFrame` via `IntersectionObserver` when offscreen, and render a rich static harmonic frame when `prefers-reduced-motion: reduce` is active.
- **Direct manipulation & pointer physics:** Let pointer movement, drag, or click directly perturb the physics (e.g., cursor acts as an acoustic resonator, light source, or magnetic lens interpolated via damped spring `pos += (target - pos) * 0.12`), paired with optional user-initiated Web Audio synthesis where domain-appropriate (never unmuted autoplay!).
- **Scroll choreography that never blanks the page:**
  - Use masked baseline text reveals (`overflow: clip` wrapper + `translateY(100% -> 0%)` over `550–750ms cubic-bezier(0.16, 1, 0.3, 1)`), subtle CSS custom-property scroll progress (`--scroll-p`), and asymmetric editorial sticky chapters.
  - **Fail-open visibility rule:** Never leave below-the-fold sections permanently at `opacity: 0` if `IntersectionObserver` has not yet fired in full-page captures or non-scrolling viewports — trigger reveal on `threshold: 0.05` with generous `rootMargin: "0px 0px 12% 0px"`, and apply CSS progressive enhancement (`.js-ready .reveal`) with a safety fallback so no section can stay invisible.
- **Gallery-grade pacing:** Alternate high-spectacle interactive stages with calm, museum-like typographic breathing space (`96–140px` vertical rhythm, large contrast between `clamp(44px, 6.2vw, 84px)` display type and crisp `12–13px` archival tabular annotations).

