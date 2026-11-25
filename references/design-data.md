# Lookup tables

Compact reference for decisions that are usually made from memory. One row per
decision. A table is a source, not a style: copying a palette because the page
feels plain is the same failure as inventing one.

Every colour pair listed here still has to be measured in the render. Ratios
move when a tint sits on a tint.

## Palette families (Light & Dark parity)

Pick by material and use scene (who, where, under what light), never by product
category alone. Bind semantic roles (`--surface-sunken`, `--surface`,
`--surface-raised`, `--ink`, `--ink-muted`, `--accent`, `--accent-ink`), never
raw hex inside components.

| Family | Light (`surface` / `raised` / `ink`) | Dark (`surface` / `raised` / `ink`) | Accent (Light / Dark) | Reads as | Weak when |
| --- | --- | --- | --- | --- | --- |
| Paper and ink | `#F5F2EA` / `#FCFBF7` / `#1B1A17` | `#151412` / `#1E1C19` / `#F2EFE9` | `#7A3B2E` / `#E08A76` | printed, calm, archival | every premium brief uses it uncritically |
| Cold studio | `#F4F5F7` / `#FFFFFF` / `#14161A` | `#0F1216` / `#171B21` / `#EDF0F5` | `#1D56B8` / `#6BA3FF` | technical, calibrated | applied to warm human hospitality |
| Deep field | `#EEF2EE` / `#F9FBF9` / `#131916` | `#101418` / `#171D23` / `#EDEFF2` | `#246B3D` / `#C6F24E` | nocturnal, instrument-led | neon accent becomes the whole design |
| Clay & kiln | `#EFE6DC` / `#F9F4EE` / `#241C15` | `#191410` / `#231C17` / `#F3EAE0` | `#8A4B2A` / `#E2956B` | warm, tactile, culinary, craft | drifts into bland beige without dark ink contrast |
| Lacquer & cinnabar | `#F7F1E8` / `#FFFDF9` / `#1D1614` | `#141010` / `#1E1717` / `#F5EDE3` | `#9E2A2B` / `#F07167` | heritage, ceremonial, artisan | gold/red becomes cliché without quiet space |
| Sea glass | `#E9F1ED` / `#F7FAF8` / `#12211C` | `#0E1815` / `#15231F` / `#E7F2EE` | `#0F6B57` / `#52C7A9` | botanical, clinical-calm, cold-brew | muted greens lose primary CTA punch |
| Oxide & workshop | `#F6EDE8` / `#FFF9F5` / `#1E1512` | `#171210` / `#211A17` / `#F6ECE7` | `#B3401F` / `#FF7B54` | energetic, industrial, roastery, street | orange on warm white drops under 4.5:1 |
| Slate and signal | `#F2F4F7` / `#FFFFFF` / `#16191E` | `#16191E` / `#1F242B` / `#F1F3F6` | `#C93B1E` / `#FF6B4A` | operational, dispatch, telemetry | signal colour overused as decoration |
| Chalk & forest | `#FBFBF8` / `#FFFFFF` / `#16181A` | `#121514` / `#1A1F1D` / `#EFF2F0` | `#285E45` / `#6CD4A3` | editorial, quiet retail, wealth | lacks hierarchy without strong scale contrast |
| Ultramarine | `#F2F4FA` / `#FFFFFF` / `#111B36` | `#0E1B40` / `#152759` / `#F3F1E7` | `#163B8C` / `#E4C36A` | civic, maritime, institutional | cream on cobalt drops under 4.5:1 at small sizes |

Contrast traps to catch before shipping:
- Warm accent on warm white (`#A16207` on `#FAFAF9` is `4.47:1` — fails!). Use a darkened shade for text/icons and the vibrant shade for fills with light ink (`#FFFDF9`) only when measured `>= 4.5:1`.
- Muted grey (`--ink-muted`) over `--surface-sunken` or translucent pills: always verify in `render_audit.js` (`contrastSuspects: 0`).

## Type pairings with full Vietnamese & Latin support

Avoid overused LLM display defaults (`Inter`, `Roboto`, `Geist`, `Fraunces`, `Plus Jakarta Sans`, `Space Grotesk`). Verify the Vietnamese subset is served (`subset=vietnamese` on Google Fonts or local variable `.woff2`) so tone marks never fall back to system fonts.

| Display | Body / UI | Mono (Data / Code) | Character | Vietnamese & Craft Note |
| --- | --- | --- | --- | --- |
| `Bricolage Grotesque` (600–800) | `Be Vietnam Pro` (400–500) | `JetBrains Mono` | expressive, contemporary, tactile | high character without serif cliché; keep Vietnamese H1 leading `>= 1.18` |
| `Newsreader` (500–600, optical) | `Be Vietnam Pro` (400–500) | `IBM Plex Mono` | editorial, literary, artisanal | crisp Vietnamese diacritics; reserve italic for short emphasis, not whole heroes |
| `Literata` (600–700, optical) | `Be Vietnam Pro` (400–500) | `IBM Plex Mono` | warm heritage, culinary, bookish | exceptional Vietnamese serif legibility across optical sizes |
| `Sora` (600–700) | `Lexend` or `Be Vietnam Pro` (400) | `JetBrains Mono` | precision product, fintech, audio | clean geometric apertures; set `tabular-nums` on metrics |
| `Archivo` (700, semi-expanded/normal) | `IBM Plex Sans` (400–500) | `IBM Plex Mono` | industrial, telemetry, instruments | strong vertical rhythm for dense dashboards and schedules |
| `Be Vietnam Pro` (600–700) | `Be Vietnam Pro` (400–500) | `IBM Plex Mono` | native Vietnamese clarity, civic, SaaS | purpose-built for Vietnamese diacritics; create hierarchy via weight & scale |
| `Cormorant Garamond` (600–700) | `Be Vietnam Pro` (400) | `JetBrains Mono` | gallery, architecture, botanical, spirits | high-contrast strokes; use `>= 32px` only, never for small labels |

Never let a display face carry body copy, and never mix two display faces.
Diacritics add vertical mass: keep `line-height: 1.16–1.24` on stacked Vietnamese headings.

## Optical type scale

Base `16px`. Body measure `60–72ch`. Ratio `1.25` for operating/reading surfaces, `1.333` for persuasive/experiential ones. Use fluid `clamp()` between `390px` and `1440px` for `h1` and `display` roles.

| Role | `1.25` (Operate / Read) | `1.333` (Persuade / Experience) | Wrapping & Numerals |
| --- | --- | --- | --- |
| `caption` | `12px` | `12px` | `line-height: 1.4`, never below `12px` |
| `small / control` | `13px–14px` | `14px` | `font-weight: 500`, `tabular-nums` on counts |
| `body` | `16px` | `16px–17px` | `line-height: 1.55–1.65`, `text-wrap: pretty` |
| `lead` | `20px` | `21px` | `max-width: 56ch`, `line-height: 1.45` |
| `h3` | `24px–25px` | `28px` | `text-wrap: balance`, `line-height: 1.22` |
| `h2` | `31px` | `36px–38px` | `text-wrap: balance`, `line-height: 1.16–1.22` |
| `h1` | `39px` | `clamp(36px, 4.2vw, 54px)` | `text-wrap: balance`, Vietnamese `lh >= 1.16` |
| `display` | `48px–56px` | `clamp(42px, 5.5vw, 76px)` | 2–6 words max; full sentences use `h1` size |

## Spacing rhythm

`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128` CSS px.
- Internal component rhythm: `8 / 12 / 16 / 24`.
- Section vertical padding: `56–80px` mobile, `88–120px` desktop (tighter `24–36px` on `Operate` dashboards).
- Space above a heading is always `1.5x–2x` larger than space below it so headings bind to the content they govern.

## Section choreography & centerpiece by product type

| Type | Flow | Code-Native Centerpiece (if no real photos) | Notes |
| --- | --- | --- | --- |
| Physical craft / F&B / single SKU | hero with interactive specimen, origin/process, live ratio or pack builder, proof, order | interactive tasting/flavor radar, roast/steep simulator, tactile batch label | product artifact owns first viewport, not adjectives |
| Product range / curated shop | featured flagship + asymmetric catalog filter, deep-dive comparison, provenance, cart/checkout | live attribute filter + side-by-side spec comparator with tactile swatches | never 3 identical icon-boxes; real filtering & cart math |
| B2B SaaS / workflow tool | live interactive workspace preview, bottleneck contrast, real workflow states, pricing calculator | operable mini-product surface with real state switches | show the working tool, never a fake `div` screenshot |
| Analytics / operations dashboard | KPI strip with period delta, primary comparative SVG chart, filterable cohort/account table, detail drawer | interactive SVG time-series/bar instrument + live multi-facet table | `Operate` register: instant scanability, zero theatrics |
| Developer tool | working command/config playground, live output/AST/latency inspector, architecture matrix | copyable CLI + interactive config-to-output transformer | real syntax, real copy feedback, zero buzzwords |
| Service / studio / clinic | clear capability & booking availability, transparent process timeline, real case outcomes, intake form | interactive scope/schedule estimator or slot picker with live summary | process clarity and truthful form states build trust |
| Editorial / archive / cultural | lead feature specimen, filterable index/chronology, reading room preview, colophon/subscribe | archival index card drawer, timeline scrubber, or audio/specimen player | density rewards reading; typography carries the voice |

## Chart choice

| Question | Chart | Avoid |
| --- | --- | --- |
| Change over time | crisp SVG line/area with direct endpoint or hover readout | pie, 3D bars |
| Comparison across categories | horizontal bar with inline tabular values | radial gauges |
| Part of a whole (2–4 parts) | segmented horizontal bar with direct labels & patterns/swatches | 8-slice donut |
| Distribution / risk tiers | stacked tier strip or histogram with clickable filter | average-only card |
| Correlation | scatter with labelled quadrants | dual-axis spaghetti line |
| Progress to a target | linear track with explicit target tick & delta | speedometer gauge |

Encode series meaning with **label + shape/dash/pattern + colour**, never colour alone. Ensure rendered SVG text stays `>= 12px` on mobile.

## Motion values

| Purpose | Duration | Easing | Rule |
| --- | --- | --- | --- |
| Press / active compression | `90–120 ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | `scale(0.985)` on buttons/pills |
| Hover / focus highlight | `120–160 ms` | `ease-out` | surface tint & border alpha |
| Filter / tab / view switch | `180–240 ms` | `cubic-bezier(0.16, 1, 0.3, 1)` | interruptible; never lock clicks |
| Drawer / dialog / accordion | `220–320 ms` | `cubic-bezier(0.16, 1, 0.3, 1)` | `0fr -> 1fr` grid or transform; trap/restore focus |
| Exit transition | `140–190 ms` | `cubic-bezier(0.4, 0, 1, 1)` | `65%` of enter duration |

## Contrast thresholds

| Element | Minimum | Target |
| --- | --- | --- |
| Body copy (`< 24px`) | `4.5:1` | `7:1+` |
| Large display (`>= 24px`, or `>= 18.66px` at `700`) | `3:1` | `4.5:1+` |
| Inputs, placeholders, helper copy, table metadata | `4.5:1` | `5.5:1+` |
| Interactive control boundaries, chart marks, focus ring | `3:1` | `4.5:1` |
