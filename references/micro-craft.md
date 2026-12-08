# Micro-craft, photographic direction, and morphology-aware motion

What separates an interface that feels museum-grade or flagship-authored ("đẹp, xịn, mịn") from a templated wireframe is matching surface physics, control geometry, photographic direction, typography, and motion tempo to the locked **Morphology Archetype**.

## 1. Tonal surface hierarchy & archetype boundaries

Never use flat uncalibrated white/black paired with opaque `#CCC` borders. Tint neutrals `2%–4%` toward the material hue and select the boundary physics of your archetype:

- **Borderless Monograph Ground (`editorial-monograph`, `kinetic-exhibition`):**
  - Set `--shadow: none`. Express spatial planes purely through stepped mineral/paper tones (`--surface`, `--surface-sunken`, `--surface-raised`), full-bleed or column-width `1px` alpha hairlines (`color-mix(in oklab, var(--ink) 11%, transparent)` light / `13%` dark), and generous negative space.
  - **Mineral / washi paper grain (optional polish):** On warm stone, paper, or dark basalt editorial surfaces, a fixed `pointer-events: none` SVG `feTurbulence` grain overlay at `opacity: 0.022–0.036` lends subtle tactile materiality without muddying typography or photos.
- **Stepped Layered Elevation (`modern-saas`, `operating-console`, `tactile-commerce`):**
  - Build four clear tiers (`--surface-sunken`, `--surface`, `--surface-raised`, `--surface-overlay`) paired with `1px` alpha hairlines (`9%–13%` ink alpha).
  - In light mode, pair raised planes with whisper-light layered shadows (`0 1px 2px rgba(0,0,0,0.04), 0 12px 28px -12px rgba(0,0,0,0.08)`). In dark mode, step surface lightness up (`+4%` to `+7%` L) plus a crisp specular top edge (`inset 0 1px 0 rgba(255,255,255,0.07)`).
  - **Anti-gloom SaaS rule:** Avoid monotonous dark charcoal cards from top to bottom unless dark-first is requested; alternate crisp daylight stone/chalk narrative chapters with a single high-contrast dark interactive product stage when appropriate.

## 2. Optical geometry, morphology-specific controls & header discipline

- **Archetype control shapes & hairline economy:**
  - **`editorial-monograph`:** Sharp `0px–2px` architectural corners (`rounded-none`). **Zero `rounded-full` pills** in headers, hero CTAs, toggles, or forms. Over full-bleed hero photography, prefer a **whisper-light continuous bottom hairline rail** (`border-t`) carrying uppercase text links (`min-h-11` transparent hit target) + micro-arrow (`↘` / `→`) or an understated ghost outline rather than a heavy opaque block button that competes with the image. Use `1px` hairlines strictly as major structural datum lines (1–2 per module) — never draw separate bordered boxes around `- / +` stepper buttons or multi-column mini-spec tables when open inline controls and a single middot line (`A · B · C`, max 3 metadata points) read cleaner.
  - **`modern-saas` / `operating-console` / `tactile-commerce`:** Enforce concentric nested radii (`R_inner = max(0px, R_outer - padding)`) so nested images/wells never pinch corners. Pill buttons (only when appropriate to the archetype) need `1.35x–1.6x` horizontal-to-vertical padding.
- **Opaque scrolled sticky header & mobile masthead cap (`<= 3` items below `640px`):**
  - Single-row compact masthead (`64px–80px` desktop), `white-space: nowrap` on nav links, 4–5 concise labels. Below `640px`, show **at most 2–3 visible items** (Brand Wordmark + Menu trigger, plus at most 1 compact icon toggle) and place secondary CTAs inside the accessible drawer (`inert` background + `Escape` focus return) so narrow mobile headers stay serene and uncrowded.
  - Over hero photography (`scrollY <= 32px`), back transparent nav text with a top atmospheric scrim (`linear-gradient(180deg, rgba(12,14,13,0.58), transparent)`).
  - Once `scrollY > 32px`, immediately transition to a high-opacity frosted background (`rgba(..., 0.84–0.92)` + `backdrop-blur-md` + `1px` bottom hairline) AND set `scroll-padding-top` on `html` so scrolled headings and mobile cards **never bleed behind the navbar**.
- **Overflow-proof code, JSON & mobile action reflow:**
  - Every flex/grid parent of `<pre>`, `<code>`, JSON inspectors, or data tables MUST include `min-w-0`, and code containers MUST allow `overflow-x-auto` (or clean `whitespace-pre-wrap break-words`) — zero silent horizontal edge clipping.
  - Below `480px`, stack multi-word CTA button pairs vertically (`flex-col sm:flex-row`, `w-full sm:w-auto`) so buttons never crush onto awkward 2-line stubs. Lay out 4-item timelines or tabs in `grid-cols-2 sm:grid-cols-4` or scrollable `whitespace-nowrap` rails.
- **Optical icon & alignment rails:** Lock major vertical edges onto 2–3 shared rails per viewport; match inline SVG stroke weights (`1.35px–1.75px`) globally; never use emojis as structural UI icons.

## 3. Typographic precision, sculpted two-beat serifs & Vietnamese script safety

- **Sculpted two-beat editorial headings with strict page budget (`editorial-monograph`, `tactile-commerce`):**
  - Load light/regular serif weights (`300`, `400`, `500`) in **both `normal` and `italic`**. Reserve colored or italic two-beat display emphasis for **at most 1–2 focal moments across the entire page** (typically the Hero `H1` or one manifesto pull-quote). Set all remaining `H2`/`H3` section headings in **pure, serene monochrome `--ink` Roman** — repeating the exact same 2-tone Roman/Italic split on every single `H2` down the page turns elegance into visual noise.
  - Pair quiet typographic chapter rails (`Chương I ——— Triết Lý Kiến Trúc`) at `11px–12px` (`0.6875rem–0.75rem`, `tracking-[0.18em–0.22em]`, `uppercase`) using humanist sans — **not monospace**. Always add `whitespace-nowrap` to short chapter tokens (`Chương I`, `01 ·`) so narrow screens never split `"CHƯƠNG / I"` across two lines.
- **Wrapping & numerals:** Set `text-wrap: balance` on `h1`–`h3`, `text-wrap: pretty` on body prose (`60–72ch`), and `font-variant-numeric: tabular-nums` on every price, coordinate, timestamp, counter, table column, and chart axis.
- **Vietnamese diacritic safety:** Serve verified `vietnamese` font subsets (`next/font/google` `subsets: ["latin", "vietnamese"]`). Stacked Vietnamese tone marks (`ấ, ề, ổ, ữ, ậ`) collide when display leading drops below `1.04` or when tight `overflow: hidden` clips ascenders: keep Vietnamese display `line-height` at `1.08–1.18` (and `1.16–1.24` for dense multi-line uppercase/grotesque headings) with `letter-spacing >= -0.015em`.

## 4. Photographic art direction & layered magazine spreads

When real local photography exists, treat the photographs as the primary architectural material of the page:

1. **Inspect every photograph first:** Note each image's aspect ratio, where the hero subject sits (e.g. pavilion right-of-center -> anchor hero headline left), where bright highlights lie (morning mist/sky where white text requires a localized directional scrim to guarantee `>= 4.5:1` contrast), and natural color temperatures.
2. **Page-wide storyboard — ZERO adjacent duplicate photos:**
   - Map all available images across sections before writing JSX. **Never display the exact same photograph in two consecutive sections**, and never set an interactive gallery's default active item to the same photo shown in the spread immediately above it.
   - If you have 5 unique photos across 5–6 chapters, distribute all 5 visibly on desktop first load (e.g., Hero = Photo 1, Philosophy Spread = Photo 2 + Diptych Collage of Photo 3 & Photo 4, Sanctuary Explorer default = Photo 5 or distinct Plate, Light Rhythm = discrete tabs starting on a photo different from the section immediately above, Reservation preview = distinct suite photo).
3. **Single-idea spreads, counter-weighted diptychs & passe-partout collages (authored overlap):**
   - **One focal gesture per spread:** Never jam an interactive accordion, two body paragraphs, an overlapping 2-photo collage, and two long captions into a single crowded viewport. When a chapter contains both a manifesto and a diptych collage, split them into **two airy sequential spreads** (`96–144px` apart) so negative space owns `35%–45%` of every viewport. Never duplicate CTA links within the same section or add `"Viewing 01 / 05"` status counters when the active row is already clear.
   - Break monotony on `editorial-monograph` and `tactile-commerce` pages with at least one asymmetric collage inside a shared `data-overlap-owner` container: pair a primary architectural plate (`aspect-[4/3]` or `aspect-[10/11]`) with a secondary detail photograph (`w-[76%] sm:w-[46%]`) overlapping the bottom-right corner (`sm:-mt-24 ml-auto relative z-10 sm:border-[10px] sm:border-[var(--surface)] bg-[var(--surface)]`) on desktop, cleanly unstacking with `mt-8` below `640px`.
4. **Unobstructed cinema plates & single-scene transitions:**
   - For mid-page showcase frames (e.g. Time-of-Day / Rhythm galleries), keep the photograph 100% clean — place narrative titles, poetic descriptions, and ritual notes **below or beside** the frame (at most a whisper-light top-edge timestamp over a localized top scrim `from-[#0b0d0c]/55 to-transparent`).
   - **Never blend two different scenes together with an `<input type="range">` opacity slider**, which produces a muddy double-exposed ghost. Use clean discrete chapter/moment tabs with `AnimatePresence` single-scene crossfades (`100%` Scene A -> `100%` Scene B).
5. **Mobile hero continuity (`< 640px`):**
   - Never leave a huge dead black void above a shrunk mobile photo, and never let large headlines bury the hero architecture. Either render an unobstructed `aspect-[16/11]` / `aspect-[4/3]` top architectural stage that feathers smoothly via a bottom gradient (`#121614` / tonal bed) into the copy bed directly below, OR crop with mobile-specific `object-[x%_y%]` positioning so the focal subject sits cleanly above the headline scrim.

## 5. Quiet concierge inquiry forms vs. transactional checkouts

Match form presentation to the brand's register:
- **`editorial-monograph` / private hospitality / bespoke studios:** Place the inquiry directly on the open stone/paper canvas separated by `1px` hairlines (`border-t border-[var(--border-strong)] pt-10`) — **zero shadow-boxed `.card` wrapper**. Use hairline radio rows (`divide-y`), transparent bottom-border inputs (`border-b bg-transparent`), a crisp rectangular submit button, accessible inline + focusable error summary, and a serene editorial confirmation folio. Show indicative rates quietly (`Từ 18.500.000đ / đêm`) rather than an e-commerce multiplication receipt unless the brief explicitly requests live checkout pricing.
- **`tactile-commerce` / `modern-saas` pricing:** Provide truthful interactive variant/seat/billing toggles with live `tabular-nums` unit and total calculations, explicit tax/shipping notes, and crisp confirmation feedback.

## 6. Tactile physics & fluid state choreography

- Animate only compositor-safe properties (`transform`, `opacity`, `clip-path`) or CSS Grid `grid-template-rows: 0fr -> 1fr` (inner wrapper `min-height: 0`). Never write `transition: all` or Tailwind `transition-all`.
- Match motion personality to the archetype:
  - `editorial-monograph`: `EASE_EDITORIAL = [0.22, 1, 0.36, 1]`, `600–950ms` dissolves, hairline active indicators (`layoutId` `2px` accent bar), calm hover opacity/color shifts — no rubbery `scale(0.985)` bounce on text links.
  - `modern-saas` / `operating-console`: `120–220ms` interruptible press (`scale(0.985)` on buttons/chips only, never multi-line cards) and instant synchronous filter/chart updates.
- **Designed `prefers-reduced-motion`:** Remove spatial travel (`translate`, `scale`, parallax, infinite loops) while preserving crisp `90–120ms` opacity/color state acknowledgment.

## 7. Bespoke code-native centerpieces (when photography is absent)

When no real photography is supplied, neither leave a bare text hero nor fake empty window chrome — and never drop in off-topic stock photos. Build one operable, domain-authentic visual artifact:
- **B2B SaaS / workflow / AI platforms:** Live interactive DAG/pipeline workspace with real scenario switches, execution logs, and a companion simultaneous multi-cell Bento/architecture proof grid.
- **Analytics / fintech / operations:** Custom crisp SVG multi-series chart with hover crosshair scrubber, cohort matrix, or live capacity simulator backed by coherent data.
- **Developer tools / audio / systems:** Interactive CLI/config playground with overflow-safe syntax output (`overflow-x-auto`) or tactile signal routing diagram.
- **Craft / F&B / cultural:** Interactive SVG sensory wheel, ratio vessel simulator, or archival specimen drawer.

## 8. Spatial & scroll-driven layout choreography + procedural craft (`kinetic-exhibition` & flagship `Persuade`)

When a brief explicitly calls for showcase aesthetics, creative layout effects ("hiệu ứng bố cục sáng tạo & đỉnh"), studio flagships, or Awwwards-level interactive experiences, **do NOT settle for 4 conventional top-to-bottom 2-column sections**. Make the **layout geometry itself** respond spatially to scroll and interaction using 100% native browser scroll (zero wheel-hijacking) and GPU compositor-only properties (`transform`, `opacity`, `clip-path`):

1. **Pinned Split-Typography & `clip-path` Portal Expansion (`h-[240vh–280vh]` outer track + `sticky top-0 h-dvh overflow-hidden` stage):**
   - As native scroll progress advances `0 -> 1`, split display lines part horizontally (`translateX(-16vw)` / `translateX(+16vw)`) while a central architectural/visual aperture expands smoothly via `clip-path: inset(18% 24% 18% 24%)` -> `inset(0% 0% 0% 0%)` into an edge-to-edge cinema stage, docking metadata calmly into viewport corners.
2. **Vertical-to-Horizontal Exhibition Filmstrip Corridor (`h-[300vh–360vh]` track + `sticky top-0 h-dvh overflow-hidden` on `md+`):**
   - Native vertical scrolling drives horizontal gallery translation (`x: 0% -> -66.6%` / `-75%`) across staggered asymmetric plates with multi-plane internal X-parallax (background datum grid, mid-plane visual sculpture, foreground folio index moving at distinct speeds) and a live Vernier millimeter progress rail. Below `768px` (and under `prefers-reduced-motion: reduce`), unpin cleanly into a vertical/snap sequence with `0px` horizontal overflow.
3. **Shared-Element FLIP Mosaic / Bento Morphing (`layout` + `layoutId`):**
   - Clicking a tile in an asymmetric Swiss mosaic physically morphs its bounding box across the layout (`layoutId`) into an expanded interactive blueprint/detail stage (e.g. toggling Solid / Wireframe / Optical-Section views) while sibling tiles fluidly reflow around it.
4. **Stacked Sticky Z-Depth Card Peel (`sticky top-20 / top-28 / top-36`):**
   - Consecutive folio boards stack physically in Z-depth: as the incoming board rises from below, scroll progress scales the receding board subtly (`scale: 1 -> 0.94`) and dims contrast for tactile architectural layering.
5. **Velocity-Reactive Kinetic Ribbons & Magnetic Spring Controls (`useVelocity(scrollY)` + `useSpring`):**
   - Dual counter-moving typographic datum bands accelerate and skew subtly in response to scroll momentum (bound directly to MotionValues — zero React state re-renders on scroll!), paired with self-drawing `1px` grid hairlines (`scaleX: 0 -> 1`) and magnetic cursor-pull CTAs (`±6–10px` damped spring).
6. **The Sticky-Scroll CSS Preservation Law (`overflow-x: clip`, NEVER `overflow-x: hidden`):**
   - Setting `overflow-x: hidden` (or `overflow: hidden`) on `html`, `body`, `<main>`, or any ancestor wrapper **breaks `position: sticky`** in browsers. Always use **`overflow-x: clip`** on `html` and `body`, and confine `overflow: hidden` strictly inside the `sticky top-0 h-dvh` frame itself.
7. **Subject-driven 60fps `<canvas>` / WebGL & fail-open scroll visibility:**
   - Drive real mathematical/architectural physics of the subject, cap `devicePixelRatio` at `2`, pause `requestAnimationFrame` offscreen via `IntersectionObserver`, and render a rich static harmonic frame when `prefers-reduced-motion: reduce` is active.
   - Trigger `whileInView` / `IntersectionObserver` generously (`amount: 0.12` / `threshold: 0.05`) so below-the-fold sections can never remain stuck at `opacity: 0`.
