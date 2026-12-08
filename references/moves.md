# Named moves

A build decision and a steering decision are different jobs. Each move below is
one pass, one target, one exit criterion. Name the move before editing; a pass
that changes type, palette, and layout together cannot be judged or reverted.

State the target as an element or a region, not a page. "The reservation section",
not "the site".

## polish

**When:** structure and hierarchy are already right; only the finish is off.
**Change:** optical alignment onto shared rails, concentric nested border radii
(`R_inner = max(0, R_outer - padding)`), hairline alpha borders, `tabular-nums`
on figures, focus ring offset, hover and state transitions. No new elements, no
colour family changes.
**Exit:** at 100% zoom nothing sits half a pixel off a shared edge, nested
corners never pinch, and every interactive element has visible hover,
`:focus-visible`, and active states.

## editorialize

**When:** a narrative, hospitality, architectural, fashion, or luxury surface
reads like a commercial web app (white `rounded-full` pills, monospace labels,
shadow-boxed forms, e-commerce totals, or flat uniform headings).
**Change:** switch morphology to `editorial-monograph`: strip all `rounded-full`
pills and monospace font usage; replace pill CTAs with sharp `0px` rectangles or
`1px` hairline-underlined uppercase links (`min-h-11` transparent hit target);
unwrap shadow-boxed forms onto the open borderless stone/paper canvas with
`border-b bg-transparent` inputs; elevate display headings to light (`300–400`)
two-beat Roman + Italic serif phrasing; externalize narrative captions below
cinema plates and add at least one overlapping passe-partout photo diptych
(`data-overlap-owner`).
**Exit:** `0` monospace fonts, `0` rounded pill buttons/toggles, `0` shadow-boxed
form wrappers, `0` back-to-back duplicate photos, and `100%` unobstructed
mid-page cinema photography.

## quieter

**When:** the page is loud everywhere and nothing leads.
**Change:** remove one of the competing devices rather than turning all of them
down: drop the gradient, the second accent, the oversized display, or the
ambient animation. Step down secondary borders into tonal surface shifts and
increase quiet space instead of adding explanation.
**Exit:** exactly one element owns the first viewport, and the rest is legible
without effort.

## bolder

**When:** the composition is competent and forgettable; the brief allows
assertion.
**Change:** scale up the one domain artifact or hero plate that carries the
concept, sharpen tonal contrast between `--surface-sunken` and `--surface-raised`,
introduce an asymmetric passe-partout collage or high-contrast dark product stage,
and let adjacent regions go quiet so the focal point commands the frame.
**Exit:** the page has a visual owner that could not survive a business-noun
swap.

## typeset

**When:** hierarchy is flat, lines wrap awkwardly, or the face is wrong for the
subject.
**Change:** set a deliberate scale (`>= 1.25x` operating / `>= 1.333x` editorial),
apply `text-wrap: balance` to headings and `text-wrap: pretty` to prose (`60–72ch`),
tune Vietnamese leading (`1.08–1.20` tested free of tone-mark clash), add
`whitespace-nowrap` to short chapter tokens (`Chương I`), turn on `tabular-nums`,
and replace any mismatched display or mono face with a subject-fitted pairing.
**Exit:** every heading level reads at thumbnail scale, tone marks never collide,
short chapter markers never split awkwardly, and no headline leaves an orphan word.

## animate

**When:** interactions feel abrupt, muddy, or jittery when state changes.
**Change:** match motion tempo to the archetype (`600–950ms cubic-bezier(0.22, 1, 0.36, 1)`
single-scene dissolves and `layoutId` hairlines on `editorial-monograph`; crisp
`140–220ms` press & interruptible tabs on `modern-saas`/`operating-console`),
convert height jumps to `grid-template-rows: 0fr -> 1fr`, replace partial-opacity
double-exposure sliders with clean discrete scene crossfades, and preserve crisp
`prefers-reduced-motion` acknowledgment.
**Exit:** rapid clicking never jitters layout or locks controls, and state
transitions run smoothly at 60fps with zero `transition: all` / `transition-all`.

## distill

**When:** the page repeats itself to feel substantial.
**Change:** delete redundant sections and back-to-back duplicate images, merge
duplicate KPI cards into one coherent instrument, and cut every sentence that
explains the design instead of the product.
**Exit:** removing any remaining block loses real user capability, imagery, or proof.

## colorize

**When:** a neutral interface carries no hierarchy or an accent clashes with the
photography/material world.
**Change:** derive one semantic accent role from the subject's physical material
(mineral bronze, terracotta, forest pine, cobalt); tint `--surface` and
`--ink-muted` `2%–4%` toward the material hue; verify light and dark parity and
re-check contrast over bright image zones.
**Exit:** accent usage is intentional and harmonious with media, and
`render_audit.js` reports `contrastSuspects: 0` in all themes.

## harden

**When:** the happy path works and the edges have not been designed.
**Change:** opaque frosted scrolled sticky header (`>= 84%` alpha + `backdrop-blur-md`
+ `scroll-padding-top`), `min-w-0` + `overflow-x-auto` on code/JSON blocks,
empty/loading/error/validation states with focusable error summaries, `200%` zoom,
`320px`/`390px` width, `inert` on closed overlays, keyboard traversal, and
`prefers-reduced-motion`.
**Exit:** every state names what happened and what to do next, scrolled headers
never bleed, code never clips, and `viewport_probe.js` reports zero unresolved
overflows or collisions.

## clarify

**When:** labels describe the design instead of the task.
**Change:** rewrite controls as concrete verbs the user recognises, errors as
cause plus recovery next to the field, and headings as clear domain statements.
Delete meta-copy and filler buzzwords.
**Exit:** a first-time visitor can complete the core task without reading
explanatory paragraphs.

## adapt

**When:** mobile is merely a crushed vertical stack of desktop.
**Change:** recompose by mobile priority: preserve hero focal subjects cleanly
below `640px` (top media stage feathering into tonal bed or responsive
`object-position`), stack multi-word CTA buttons full-width below `480px`,
unstack desktop passe-partout collages with generous spacing, and convert wide
tables/matrices into priority views or contained horizontal scroll.
**Exit:** the concept, imagery, and full capability survive at `320px` and
`390px` with zero document overflow or cramped 2-line button stubs.

## onboard

**When:** the first run or empty state leaves the user staring at blank chrome.
**Change:** pre-load realistic domain presets or one-click sample scenarios so
the visitor experiences the live product immediately, and make empty states
actionable invitations.
**Exit:** a new visitor reaches a meaningful interactive result in one click.

## Using a move in a report

Say which move you ran, on what target, and what the exit criterion measured.
"editorialize + typeset on the hero and reservation sections: removed pill CTAs and IBM Plex Mono, applied 0px hairline links, light 300 Roman/Italic serif, borderless canvas form, 0 contrast suspects" is a result.
"Improved the design" is not.
