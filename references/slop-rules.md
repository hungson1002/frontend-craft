# Generated-interface tells

Catalogue of what a model produces when it is running on statistical autopilot
instead of deciding from the brief. Each entry says how it looks, why it reads
as generated, and what to do instead.

**Rule of provenance:** If the user's brief or existing brand system explicitly
requests an element in its own words, honor the brief and execute it cleanly. If
you reached for it unprompted to fill space or "look designed", it is an AI
reflex — replace it with real product structure.

## Hero

- **Reflex marketing pill / eyebrow above every heading** (`✨ NEXT-GEN PLATFORM`,
  `WHY CHOOSE US`, tiny tracked uppercase with a glowing dot). A heading should
  carry its own meaning. Only use a pre-heading label when the brief explicitly
  requires it or when it encodes genuine variable metadata (e.g., an archival
  catalog code, issue date, breadcrumb, or live status tied to state).
- **Unprompted version badges** (`v2.0`, `BETA`, `INVITE ONLY`). Only a real
  release/changelog brief earns these.
- **Oversized full-sentence headline.** A 16-word sentence at `72px` swallows
  the viewport and crowds out product evidence. Keep display type concise or use
  `h1` scale (`36–52px`) with `text-wrap: balance`.
- **Centred copy above a fake `div` dashboard mockup.** The single loudest AI
  landing-page tell. Build a genuinely interactive domain artifact, show real
  operable UI, or lead with typographic + data craft.
- **Agency decoration strip across the hero bottom** (`BRAND · MOTION · SPATIAL`
  or `LIS 14:23 · 18°C`) when unrelated to the product's actual function.
- **Scroll cue** (`Scroll ↓`, mouse outline icon). Visitors know how pages scroll.

## Cards and structure

- **Three equal cards (icon tile + heading + 2-line blurb) repeated down the
  page.** Replace with an asymmetric split, an interactive selector/inspector, a
  comparative matrix, or a narrative sequence with real proof.
- **Rounded square icon badge stacked above every heading.** Reserve icons for
  genuine wayfinding, status differentiation, or compact toolbars.
- **Nested cards (box-in-box-in-box).** Separate content inside a container
  using tonal background steps (`--surface-sunken`), whitespace, or subtle
  hairline dividers rather than wrapping every group in another bordered card.
- **Default bento grid with filler cells.** Use asymmetric multi-column grids
  only when each cell's aspect ratio matches its actual content payload.
- **Decorative section numbering** (`01 / 02 / 03`) on unordered topics. Number
  items only when sequence matters (steps, chronology, ranked results).
- **Unanchored metric strip** (`99.99%`, `10x Faster`, `50K+` in three big
  columns). Tie metrics to real context, methodology, or interactive calculation.

## Colour and surface

- **Purple-to-indigo-to-cyan gradients** or neon-on-pure-black when unrelated to
  the brand.
- **Flat uncalibrated beige** (`#F5F5DC`) or sterile pure `#FFFFFF` / `#000000`
  with `#CCCCCC` borders. Use tinted four-tier semantic surfaces (`--surface-sunken`
  through `--surface-overlay`) and alpha hairlines.
- **Zero-offset coloured glow halos** (`box-shadow: 0 0 30px rgba(...)`) used as
  generic button or card decoration.
- **Gradient text** on headlines. Create focal power through scale, weight,
  contrast, and composition.
- **Thick coloured `border-left: 4px solid`** on cards (the classic LLM callout
  box). Use subtle tonal fills, clean hairlines, or typographic hierarchy instead.
- **Hairline border PLUS heavy dark drop shadow** on every card in a grid. Keep
  elevation subtle and physically consistent across light and dark modes.

## Type

- **Unconsidered default display faces** (`Inter`, `Roboto`, `Geist`, `Fraunces`,
  `Plus Jakarta Sans`, `Space Grotesk`). Choose a typeface with genuine affinity
  for the subject and verified script support (especially Vietnamese diacritics).
- **Single-word italic/coloured highlight inside every H1** (" Craft *timeless*
  experiences "). Let the copy and composition speak without typographic tricks.
- **Tiny uppercase labels (`9–10px`, `0.2em` tracking) spammed everywhere.**
- **Proportional numerals on dynamic UI** causing layout horizontal jump when
  numbers change — always set `font-variant-numeric: tabular-nums`.
- **Emoji used as interface icons** (`🔥`, `🚀`, `⚡`, `✅`). Draw crisp, consistent
  inline SVGs matching the stroke weight of the typography.

## Copy

- **Em-dash overuse** (three or more `—` per viewport). Write direct sentences
  with commas, colons, or periods.
- **Empty AI buzzwords**: *streamline, elevate, empower, supercharge, seamless,
  cutting-edge, next-generation, reimagined, unlock*.
- **Aphoristic AI closers** ("Not just coffee. A ritual." / "Built for speed.
  Designed for humans."). State concrete facts, origins, specs, or actions.
- **Placeholder identities** (`Acme Corp`, `Jane Doe`, `Lorem ipsum`). Write
  authentic, domain-accurate names, locations, prices, and records.

## Chrome and interaction

- **Dead controls** (filter pills, search inputs, period tabs, or theme toggles
  that change active CSS class without updating the data, totals, or view).
- **`transition: all 0.3s ease`** causing layout thrashing on resize or theme
  switch.
- **Custom cursor followers or scroll-hijacking** on task or reading surfaces.

## The decisive test

Strip the logo and the hero headline. Does the remaining layout silhouette,
interactive centerpiece, tonal material, and data structure immediately reveal
what specific product this is? If it could be swapped into a CRM, a law firm, or
an AI wrapper by changing nouns, redesign the structure.
