# Production stack patterns

Apply these framework and styling rules whenever working in a multi-file web repository. Always inspect `package.json`, `next.config.*`, and `globals.css` first — never guess package versions or import paths.

## 1. Next.js App Router (`14 / 15 / 16`)

- **Server-first page shell, client leaves:** Keep `app/layout.tsx` and `app/page.tsx` thin and modular. Isolate `"use client"` to interactive components and lightweight atmosphere/theme context providers rather than wrapping the entire application in one monolithic client file.
- **`next/font/google` & Vietnamese discipline:**
  - Always include `subsets: ["latin", "vietnamese"]` whenever Vietnamese copy may render so tone marks never fall back to system fonts.
  - For editorial serifs (`Cormorant_Garamond`, `Newsreader`, `Literata`, `Playfair_Display`), explicitly load light and regular weights (`weight: ["300", "400", "500", "600"]`) AND `style: ["normal", "italic"]`, exposing CSS variables (`variable: "--font-display"`) on `<html>`.
  - On `editorial-monograph` pages, **omit monospace font imports completely**; style numerals, coordinates, and rates in serif or humanist sans with `tabular-nums`.
- **`next/image` & static exports:**
  - Use `<Image fill priority sizes="100vw" />` on full-bleed heroes with breakpoint-tuned `object-[x%_y%]` positioning so focal architecture/subjects never collide with headline typography.
  - When `next.config.*` sets `output: "export"`, honor `images: { unoptimized: true }` and avoid server-only runtime APIs.
- **Metadata & viewport:** Declare `viewport.themeColor` matching both light and dark surface bases so mobile browser chrome blends into the canvas.

## 2. Tailwind CSS v4 (`@import "tailwindcss";` + `@theme inline`)

- **Semantic token architecture:** Declare surface, ink, accent, and hairline CSS custom properties under `:root` and `[data-theme="..."]` (or `[data-atmosphere="..."]`), then map them once in `@theme inline`. Never scatter raw hex values or mismatched Tailwind palette utilities (e.g. generic `slate-900`, `indigo-500`, or synthetic SaaS-mint accents over warm stone photography) across JSX components.
- **Opaque Scrolled Sticky Header Contract:**
  - Over full-bleed hero media at `scrollY === 0`, pair the transparent header with a top atmospheric scrim (`linear-gradient(180deg, rgba(12,14,13,0.58), transparent)`) so brand marks and links maintain `>= 4.5:1` contrast over bright sky or mist.
  - Once `window.scrollY > 32`, transition immediately to a high-opacity frosted surface (`rgba(..., 0.85–0.92)` + `backdrop-blur-md` + `1px` bottom hairline) so scrolled headings and mobile cards **never bleed behind the header**.
  - Set `scroll-padding-top` on `html` equal to header height plus `12–16px` so anchor links and keyboard `:focus` never land obscured under the fixed bar.
- **Overflow-proof code, JSON, and wide data blocks:**
  - Every flex/grid column holding `<pre>`, `<code>`, JSON payloads, CLI commands, or wide tables MUST declare `min-w-0` on its flex/grid parent AND `overflow-x-auto` (or intentional `whitespace-pre-wrap break-words`) on the code container so text never clips silently at right edges.
- **Mobile CTA & tab reflow (`320px–480px`):**
  - Multi-word CTA button pairs must stack full-width below `480px` (`flex-col sm:flex-row`, `w-full sm:w-auto`) rather than wrapping awkwardly onto cramped 2-line stubs side by side.
  - Lay out 4-item timelines or feature tabs in a clean `grid-cols-2 sm:grid-cols-4` architectural ledger or horizontal `overflow-x-auto whitespace-nowrap` rail — never ragged `2 + 1` orphan wraps inside bordered boxes.
  - Add `whitespace-nowrap` to short chapter/index prefixes (`Chương I`, `01 ·`) so narrow viewports never split `"CHƯƠNG / I"` across two lines.

## 3. React 19 + Framer Motion (`framer-motion` vs `motion`)

- **Verify import path from `package.json`:** Import from `"framer-motion"` when `framer-motion` is installed, or `"motion/react"` when `motion` is installed. Never guess the opposite package.
- **Reduced-motion parity:** Wrap interactive roots in `<MotionConfig reducedMotion="user">` or guard scroll parallax/loops with `useReducedMotion()`.
- **Morphology-matched easing & timing:**
  - `editorial-monograph` / `kinetic-exhibition`: `EASE_EDITORIAL = [0.22, 1, 0.36, 1]` with meditative `600–950ms` image/atmosphere dissolves and `layoutId` razor-thin `1px–2px` active hairline indicators.
  - `modern-saas` / `operating-console`: `[0.16, 1, 0.3, 1]` at `150–240ms`, fully interruptible on rapid clicks.
- **Single-scene transitions & fail-open reveals:**
  - Use `AnimatePresence` (`mode="sync"` or `"wait"`) to crossfade cleanly from 100% Scene A to 100% Scene B — never leave two distinct photographs permanently blended at partial opacity via a range slider.
  - Set `viewport={{ once: true, amount: 0.12 }}` on `whileInView` reveals and avoid locking critical content at `opacity: 0` if scroll triggers have not fired.
- **Scroll-driven spatial layout choreography (`useScroll` + `useTransform` + `useVelocity` + `layoutId`):**
  - Bind pinned spatial stages (`relative h-[260vh]` outer track -> `sticky top-0 h-dvh overflow-hidden` inner stage) directly to `useScroll({ target: trackRef, offset: ["start start", "end end"] })` and `useTransform` MotionValues (`clipPath`, `x`, `scale`, `opacity`) — **never call `setState` inside scroll listeners** and never call `preventDefault()` on wheel events.
  - **Sticky preservation law:** On `html`, `body`, and `<main>` wrapping any `position: sticky` track, ALWAYS use `overflow-x: clip` (`overflow-x-clip`) — **NEVER `overflow-x: hidden`** (`overflow-x-hidden`), which silently disables `position: sticky`!
  - **Full-domain / mapper law for `useTransform(scrollYProgress, ...)`:** In Framer Motion 12/13, never pass partial input sub-ranges like `useTransform(scrollYProgress, [0, 0.3], [1, 0])` or `[0.55, 0.85]` in array form on `opacity` or `transform` — Motion's hardware-accelerated WAAPI `ScrollTimeline` interpolates back toward the base CSS value outside the specified sub-range. Always span the full `[0, ..., 1]` domain (e.g. `[0, 0.3, 1], [1, 0, 0]`) or pass a clamped mapper callback (`useTransform(scrollYProgress, (p) => ...)`).
  - **Horizontal filmstrip flex-shrink & slide-boundary law:** Inside a sticky horizontal scroll corridor, keep the outer `overflow-hidden` viewport clip container `block` (or add `shrink-0` to the multi-viewport `w-[400%]` track) and give every slide panel `w-1/4 shrink-0` (for `N = 4`) so Flexbox never shrinks the track back down to `100%` width. Enclose each slide's diagram + plaque inside a cohesive card/hairline boundary (or generous inter-plate margin `px-8 lg:px-16`) so mid-scroll (`25%–75%`) never visually pairs Slide `N`'s copy next to Slide `N+1`'s diagram, and keep bordered blueprint/elevation headers overflow-safe with `min-w-0 overflow-hidden` and `flex-wrap justify-between gap-x-4 gap-y-1`.
  - **Procedural SVG label-stroke clearance:** Inside code-drawn `<svg>` elevations and cross-sections, keep `<text>` labels clear of dashed datum/grid lines (offset `y` above/below the stroke or place a solid surface knock-out `<rect>` behind the text) so strokes never cut through numerals or callouts.
  - Drive velocity-reactive kinetic ribbons via `useVelocity(scrollY)` -> `useSpring(..., { damping: 45, stiffness: 320 })` -> `useTransform` (`skewX`, `x`).
  - Gate pinned heights & horizontal filmstrip transforms behind desktop media queries (`md:h-[320vh] md:sticky md:top-0 md:h-dvh`) and `useReducedMotion()` so `< 768px` mobile and reduced-motion visitors receive a clean, natural-height editorial layout with `0px` horizontal overflow.

## 4. Official Design Systems (`shadcn/ui`, Radix, Fluent, Carbon, GOV.UK)

- **One system per project tree:** Never mix component libraries (e.g. MUI inside a shadcn/Tailwind tree).
- **Never ship default grey shadcn boilerplate:** Immediately re-tokenize `--background`, `--foreground`, `--card`, `--border`, `--primary`, and `--radius` in `globals.css` to match the locked Morphology Archetype (`--radius: 0rem` for `editorial-monograph`, calibrated concentric `0.625rem–0.875rem` for `modern-saas`, `0.375rem–0.5rem` for `operating-console`).

## 5. Vue / Nuxt, SvelteKit, Astro & Standalone HTML

- **Vue / Nuxt & SvelteKit:** Mirror the exact same semantic CSS custom property architecture (`:root` + `[data-theme]`), scoped hairline transitions, and `prefers-reduced-motion` media queries.
- **Astro:** Render editorial prose, typography, and photography as zero-JS static HTML; hydrate only genuine interactive islands (`client:visible` or `client:load`).
- **Standalone HTML/CSS/JS:** Keep semantic landmarks (`<header>`, `<main>`, `<nav>`, `<footer>`), accessible ARIA states (`aria-expanded`, `aria-pressed`, `aria-live`, `inert` on closed modals), and run `scripts/audit_frontend.py` before finishing.
