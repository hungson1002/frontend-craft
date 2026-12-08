# Lookup tables & morphology matrices

Compact reference for visual morphology, palettes, script-safe type pairings, spacing, and dual-tempo motion. A table is a starting calibration, never a rigid preset — always measure contrast and proportion in the render.

## 1. Visual morphology archetypes & design dials

Lock one archetype before authoring tokens or components so **every visual axis** matches the product's world instead of defaulting to a SaaS web-app skin.

| Archetype | Default Dials (`V/M/D`) | Font Roles | Corner Radius | Button & Control Chrome | Surface & Form Boundary | Spacing & Measure | Motion & Texture |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **`editorial-monograph`** *(luxury hospitality, architecture, fashion, gallery, monograph)* | `6 / 5 / 2` | **MAX 2** (Light/Regular Serif `300–500` Roman+Italic + Humanist Sans). **OMIT Mono**; max `1–2` italic/colored headings per page (rest monochrome Roman) | **`0px–2px`** (`rounded-none`); **0 pills** | Whisper-light hero bottom hairline rail (`border-t`) with uppercase text links (`min-h-11` hit area) + `↘`/`→` (avoid heavy solid block CTA over hero photo); `<= 3` mobile header items; open unboxed `- 02 +` steppers | **Borderless ground (`--shadow: none`)**; `1px` structural datum hairlines only; inline middot specs (`max 3` points, no mini-spec grids or duplicate CTAs); open-canvas `border-b bg-transparent` inquiry forms | Gallery airy: `112–168px` section padding (`py-28 sm:py-36 lg:py-44`), `max-w-[1440px]`, single-idea spreads with `35%–45%` open canvas | Meditative `600–950ms cubic-bezier(0.22, 1, 0.36, 1)` dissolves; optional `2%–3%` SVG `feTurbulence` paper/mineral grain |
| **`modern-saas`** *(B2B SaaS, AI platform, devtool, fintech, productivity)* | `7 / 6 / 4` | **2–3**: Display + UI Sans + Mono **strictly for real code, CLI, JSON & telemetry** | **`8px–14px`** concentric (`R_inner = max(0, R_outer - pad)`) | High-contrast solid primary + bordered secondary (`flex-col sm:flex-row`, `w-full sm:w-auto` below `480px`); tactile `120–160ms` press | 4-tier tonal depth + `1px` alpha hairlines; prefer **daylight stone/chalk OR light narrative + dark interactive stage** (avoid gloomy all-dark grey walls unless dark-first requested) | Balanced: `80–112px` section padding, `max-w-[1320px–1380px]`; hero live stage + simultaneous Bento proof | Crisp interruptible `150–220ms cubic-bezier(0.16, 1, 0.3, 1)`; `min-w-0` + `overflow-x-auto` on code/JSON |
| **`operating-console`** *(dashboard, admin, analytics, trading, observability, POS)* | `3 / 3 / 8` | **2**: High-legibility UI Sans + Tabular Mono (`tabular-nums` everywhere) | **`6px–8px`** compact | Dense `32–36px` desktop toolbars (`>=44px` touch/`<768px`), inline filter chips, sortable table headers | High data-to-chrome ratio; zero decorative shadows; sunken inset wells + `1px` hairlines; slide-over drawers | Cockpit dense: `16–28px` rhythm, fluid `100%` or `max-w-[1600px]` | Instantaneous `90–140ms`; zero theatrical reveal delays on data tables |
| **`tactile-commerce`** *(specialty retail, hardware, audio, roastery, apparel, D2C)* | `7 / 5 / 4` | **2** (+ optional Mono for SKU/batch codes only): Character Display + Clean Sans | **`2px–10px`** matched to physical form | Tactile swatches, variant steppers, unmistakable CTA with transparent unit & shipping math | Product photography/specimen owns `55%–65%` of viewport; hairline spec tables, zero 3-icon filler rows | Editorial-retail: `72–112px` section padding, `max-w-[1360px]` | Silky physical `180–320ms` variant crossfades |
| **`kinetic-exhibition`** *(creative studio, WebGL/Canvas showcase, spatial layout choreography, cultural event)* | `9 / 8 / 3` | **2 primary**: Sculpted Display (`clamp(3rem, 7vw, 6.8rem)`) + clean Sans (mono optional for serial codes only; max `1–2` italic/accent headings) | **`0px`** or bold architectural (zero pill clutter) | Direct pointer/canvas manipulation, FLIP `layoutId` morphing tiles, magnetic spring CTAs, `<= 3` mobile header items | **Multi-mechanism spatial layout choreography** (combine `>= 3`: pinned `clip-path` portal split, vertical-to-horizontal scroll corridor, FLIP mosaic morph, sticky Z-depth card peel, velocity kinetic ribbon — never 4 flat vertical 2-col stacks!); `overflow-x: clip` sticky safety | Dramatic: `96–160px` breathing space around pinned stages (`h-[250vh–340vh]` tracks on `md+`, natural stack on mobile), `max-w-[1440px]` | Choreographed `550–800ms` reveals, native-scroll `useScroll`/`useTransform` MotionValues, damped spring pointer physics, fail-open visibility |
| **`civic-trust`** *(healthcare, public sector, banking/legal portal, regulated)* | `3 / 2 / 5` | **1–2**: High-x-height native Sans (`Be Vietnam Pro` / `IBM Plex Sans`) | **`4px–8px`** conventional | Clear verb buttons, explicit `>=3:1` input borders, step progress, focusable error summaries | `7:1+` body contrast target; zero translucent text-over-photo gambles | Calm & scannable: `48–72px` rhythm, `60–68ch` reading measure, `max-w-[1120px]` | Restrained `100–150ms` opacity/color feedback; zero parallax |

## 2. Palette families (Light & Dark parity)

Pick by material and light scene, never by generic category autopilot. Bind semantic CSS custom properties (`--surface-sunken`, `--surface`, `--surface-raised`, `--ink`, `--ink-secondary`, `--ink-muted`, `--accent`, `--accent-ink`), never raw hexes inside JSX.

| Family | Light (`surface` / `raised` / `ink`) | Dark (`surface` / `raised` / `ink`) | Accent (Light / Dark) | Reads as | Weak when |
| --- | --- | --- | --- | --- | --- |
| **Basalt & cedar** | `#F4F1EA` / `#FAF8F4` / `#181917` | `#121413` / `#1F2321` / `#F2EEE6` | `#8C6239` / `#D4A56A` | quiet luxury, stone, timber, Aman/Kinfolk | light hero text placed over bright morning mist without a calibrated directional scrim (`--on-photo-primary: #F7F4EE`) |
| **Daylight product & ink stage** | `#F7F7F5` / `#FFFFFF` / `#141518` | `#0D1015` / `#161B23` / `#F2F4F8` | `#D94E28` / `#FF7852` (or `#1D56B8` / `#6BA3FF`) | luminous modern SaaS (Stripe/Linear daylight + dark live product stage) | dark interactive stage lacks crisp `1px` specular edge or code contrast |
| **Paper and ink** | `#F5F2EA` / `#FCFBF7` / `#1B1A17` | `#151412` / `#1E1C19` / `#F2EFE9` | `#7A3B2E` / `#E08A76` | printed, archival, literary | used lazily without tonal stepping or type craft |
| **Cold studio** | `#F4F5F7` / `#FFFFFF` / `#14161A` | `#0F1216` / `#171B21` / `#EDF0F5` | `#1D56B8` / `#6BA3FF` | technical, calibrated, console | applied to warm human hospitality |
| **Deep field** | `#EEF2EE` / `#F9FBF9` / `#131916` | `#101418` / `#171D23` / `#EDEFF2` | `#246B3D` / `#C6F24E` | nocturnal, instrument-led | neon accent spills beyond primary signal role |
| **Clay & kiln** | `#EFE6DC` / `#F9F4EE` / `#241C15` | `#191410` / `#231C17` / `#F3EAE0` | `#8A4B2A` / `#E2956B` | warm, tactile, culinary, craft | drifts into bland beige without crisp ink contrast |
| **Lacquer & cinnabar** | `#F7F1E8` / `#FFFDF9` / `#1D1614` | `#141010` / `#1E1717` / `#F5EDE3` | `#9E2A2B` / `#F07167` | heritage, ceremonial, gallery | red/gold overused without generous negative space |
| **Sea glass** | `#E9F1ED` / `#F7FAF8` / `#12211C` | `#0E1815` / `#15231F` / `#E7F2EE` | `#0F6B57` / `#52C7A9` | botanical, clinical-calm, wellness | pastel mint clashes harshly with dark basalt/cedar architecture |
| **Oxide & workshop** | `#F6EDE8` / `#FFF9F5` / `#1E1512` | `#171210` / `#211A17` / `#F6ECE7` | `#B3401F` / `#FF7B54` | energetic, industrial, roastery | orange text on warm white drops below `4.5:1` |
| **Slate and signal** | `#F2F4F7` / `#FFFFFF` / `#16191E` | `#16191E` / `#1F242B` / `#F1F3F6` | `#C93B1E` / `#FF6B4A` | operational, dispatch, telemetry | signal colour used as wallpaper |
| **Chalk & forest** | `#FBFBF8` / `#FFFFFF` / `#16181A` | `#121514` / `#1A1F1D` / `#EFF2F0` | `#285E45` / `#6CD4A3` | editorial retail, wealth, quiet commerce | lacks focal weight without strong type scale |
| **Ultramarine** | `#F2F4FA` / `#FFFFFF` / `#111B36` | `#0E1B40` / `#152759` / `#F3F1E7` | `#163B8C` / `#E4C36A` | civic, maritime, institutional | light cream on medium blue drops below `4.5:1` |

Contrast traps:
- Warm accent on warm paper (`#A16207` on `#FAFAF9` = `4.47:1` — fails). Use darkened mineral bronze/ochre (`#8C6239` or `#734F2C`) for large display accents and `#6B4826` for body-sized accent links (`>= 4.5:1`).
- Never paste synthetic pastel mint/teal SaaS accents onto warm timber, basalt, or terracotta photography — derive `--accent` directly from the photograph's warm bronze, ochre, moss, or clay undertones.

## 3. Type pairings with full Vietnamese & Latin support

Verify the Vietnamese subset is loaded (`subsets: ["latin", "vietnamese"]`). Avoid unconsidered LLM display autopilot (`Inter`, `Roboto`, `Space Grotesk`, `Fraunces`); `Geist` or `Plus Jakarta Sans` are acceptable only when matching a repo's established SaaS design system.

| Display | Body / UI | Optional Mono *(Code / Telemetry ONLY — OMIT on `editorial-monograph`)* | Character | Vietnamese & Craft Note |
| --- | --- | --- | --- | --- |
| `Cormorant Garamond` (**300–500**, normal + italic) | `Be Vietnam Pro` (300–500) | **None** *(use serif/sans `tabular-nums`)* | quiet luxury, architecture, gallery, hospitality | sculpted **light `300`** Roman + bronze Italic phrasing at `>= 32px`; avoid heavy `700` bolding; test Vietnamese display leading `1.08–1.18` |
| `Newsreader` (**300–500**, optical, normal + italic) | `Be Vietnam Pro` (400–500) | **None on editorial** *(optional `IBM Plex Mono` for archives)* | literary, monograph, cultural essay | refined optical italics & crisp Vietnamese diacritics |
| `Playfair Display` (400–600, normal + italic) | `Be Vietnam Pro` (400–500) | **None** | fashion, high-contrast magazine, culinary | expressive high-contrast strokes for short 2–6 word display titles |
| `Literata` (500–700, optical) | `Be Vietnam Pro` (400–500) | Optional `IBM Plex Mono` *(SKU/batch only)* | heritage craft, bookish retail, specialty F&B | superior long-form Vietnamese serif legibility |
| `Bricolage Grotesque` (600–800) | `Be Vietnam Pro` (400–500) | `JetBrains Mono` *(code/CLI/logs only)* | expressive contemporary SaaS, product, exhibition | strong personality without serif cliché; keep Vietnamese H1 leading `>= 1.16` |
| `Sora` (600–700) | `Be Vietnam Pro` or `Lexend` (400–500) | `JetBrains Mono` *(code/telemetry only)* | precision SaaS, fintech, audio hardware | clean geometric apertures; `tabular-nums` on metrics |
| `Archivo` (600–700) | `IBM Plex Sans` (400–500) | `IBM Plex Mono` | industrial, telemetry, dense instruments | crisp vertical rhythm for consoles and schedules |
| `Be Vietnam Pro` (600–700) | `Be Vietnam Pro` (400–500) | `IBM Plex Mono` *(data/IDs only)* | native Vietnamese clarity, civic, SaaS | purpose-built Vietnamese diacritics; build hierarchy via weight & scale |

## 4. Optical type scale

Base `16px`. Body measure `60–72ch`. Ratio `1.25` for `Operate`/`Read`, `1.333+` for `Persuade`/`Experience`.

| Role | `1.25` (Operate / Read) | `1.333` (Editorial / Persuade) | Wrapping & Numerals |
| --- | --- | --- | --- |
| `editorial eyebrow` | `12px` | `11px–12px` (`0.6875rem–0.75rem`) | `uppercase`, `letter-spacing: 0.18em–0.22em`, `whitespace-nowrap` on short chapter prefixes (`Chương I`) — **never** use `< 12px` for sentence prose |
| `small / control` | `13px–14px` | `13px–14px` | `font-weight: 400–500`, `tabular-nums` on counts/rates |
| `body` | `16px` | `16px–17px` | `line-height: 1.6–1.82`, `text-wrap: pretty` |
| `lead` | `20px` | `21px–22px` | `max-width: 54ch`, `line-height: 1.48` |
| `h3` | `24px–25px` | `28px–34px` | `text-wrap: balance`, `line-height: 1.18–1.24` |
| `h2` | `31px` | `clamp(34px, 4vw, 58px)` | `text-wrap: balance`, `line-height: 1.12–1.18` |
| `display / h1` | `39px–48px` | `clamp(44px, 6.2vw, 92px)` | concise poetic phrasing; Vietnamese leading `1.08–1.18` tested free of tone-mark clash |

## 5. Spacing rhythm

`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128 · 160` CSS px.
- `operating-console`: `16–28px` panel rhythm.
- `modern-saas` / `tactile-commerce`: `64–112px` desktop section padding.
- `editorial-monograph` / `kinetic-exhibition`: `112–168px` (`py-28 sm:py-36 lg:py-44`) desktop section padding so photography and typography breathe like printed spreads.
- Space above a heading is always `1.5x–2x` larger than space below it.

## 6. Section choreography & centerpiece by product type

| Type | Flow | Primary Visual Owner | Notes |
| --- | --- | --- | --- |
| Architectural / luxury hospitality | full-bleed atmospheric hero, philosophy & material diptych + collage, interactive space/ritual explorer, discrete light-rhythm gallery, quiet borderless inquiry letter, editorial footer | real photography + sculpted two-beat serif type | zero pills, zero mono fonts, zero shadow boxes, zero adjacent duplicate photos |
| B2B SaaS / AI platform | luminous hero + live operable workspace/DAG, simultaneous multi-cell Bento/architecture showcase, SDK/telemetry proof (`overflow-x-auto`), ecosystem trust + pricing, clean CTA | working interactive mini-product surface + architectural grid | avoid gloomy all-dark grey walls; never hide all capabilities behind tabs |
| Analytics / operations console | KPI strip with period delta, primary comparative SVG chart, filterable/sortable cohort table, slide-over detail drawer | crisp interactive SVG chart + dense tabular grid | `Operate` register: instant scanability, zero theatrics |
| Craft commerce / physical SKU | hero specimen/photo (`60%` viewport), origin & material story, live variant/ratio selector, hairline spec sheet, honest cart/order | product photography or interactive vessel/specimen | zero 3-icon SaaS card rows; truthful totals |
| Editorial / archive / cultural | lead feature spread, filterable index/chronology, reading room, colophon | typographic cadence + archival plates | generous measure & quiet hierarchy |

## 7. Dual-tempo motion values

| Register | Purpose | Duration | Easing | Rule |
| --- | --- | --- | --- | --- |
| **Product / Console** | Press / active compression | `90–130 ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | `scale(0.985)` on rounded app buttons/chips |
| **Product / Console** | Filter / tab / chart switch | `160–220 ms` | `cubic-bezier(0.16, 1, 0.3, 1)` | interruptible; never lock rapid clicks |
| **Product / Console** | Drawer / accordion | `220–300 ms` | `cubic-bezier(0.16, 1, 0.3, 1)` | CSS Grid `0fr -> 1fr` or transform; trap/restore focus |
| **Editorial / Monograph** | Hairline link / border hover | `260–350 ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | underline draw or tone shift — no rubbery scale bounce |
| **Editorial / Monograph** | Space/chapter crossfade & reveal | `550–850 ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | single-scene `AnimatePresence` + subtle `1.03 -> 1` settle |
| **Editorial / Monograph** | Dawn ↔ Twilight atmosphere dissolve | `680–950 ms` | `cubic-bezier(0.22, 1, 0.36, 1)` | synchronized canvas, hairline, and ink tone transition |

## 8. Contrast thresholds

| Element | Minimum | Target |
| --- | --- | --- |
| Body copy (`< 24px`) | `4.5:1` | `7:1+` |
| Large display (`>= 24px`, or `>= 18.66px` at `700`) | `3:1` | `4.5:1+` |
| Inputs, placeholders, helper copy, captions over scrims | `4.5:1` | `5.5:1+` |
| Interactive control boundaries, chart marks, focus rings | `3:1` | `4.5:1` |
