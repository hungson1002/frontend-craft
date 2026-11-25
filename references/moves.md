# Named moves

A build decision and a steering decision are different jobs. Each move below is
one pass, one target, one exit criterion. Name the move before editing; a pass
that changes type, palette, and layout together cannot be judged or reverted.

State the target as an element or a region, not a page. "The pricing cards",
not "the site".

## polish

**When:** structure and hierarchy are already right; only the finish is off.
**Change:** optical alignment onto shared rails, concentric nested border radii
(`R_inner = max(0, R_outer - padding)`), hairline alpha borders, `tabular-nums`
on figures, focus ring offset, hover and `:active` press states. No new
elements, no colour family changes.
**Exit:** at 100% zoom nothing sits half a pixel off a shared edge, nested
corners never pinch, and every interactive element has visible hover,
`:focus-visible`, and `:active` states.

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
**Change:** scale up the one domain artifact that carries the concept (the
interactive specimen, the live instrument, the hero typography), sharpen tonal
contrast between `--surface-sunken` and `--surface-raised`, crop tighter, and
let adjacent regions go quiet so the focal point commands the frame.
**Exit:** the page has a visual owner that could not survive a business-noun
swap.

## typeset

**When:** hierarchy is flat, lines wrap awkwardly, or the face is wrong for the
subject.
**Change:** set a deliberate scale (`>= 1.25x` steps), apply `text-wrap: balance`
to headings and `text-wrap: pretty` to prose (`60-72ch`), adjust leading for
script (`1.16-1.24` for Vietnamese diacritics), turn on `tabular-nums` for data,
and replace any default LLM display face with a subject-fitted pairing.
**Exit:** every heading level is distinguishable at thumbnail scale, tone marks
never collide, and no headline leaves a stray orphan word.

## animate

**When:** interactions feel abrupt, dead, or jittery when state changes.
**Change:** add immediate `:active` tactile press feedback (`scale(0.985)`),
smooth `180-240ms cubic-bezier(0.16, 1, 0.3, 1)` transitions on tabs/filters/SVG
charts, convert height jumps to `grid-template-rows: 0fr -> 1fr`, and design a
crisp non-travelling `prefers-reduced-motion` state.
**Exit:** rapid clicking never jitters layout or locks controls, and state
transitions feel fluid at 60fps with zero `transition: all`.

## distill

**When:** the page repeats itself to feel substantial.
**Change:** delete sections that restate the previous one, merge redundant KPI
cards into one coherent instrument, and cut every sentence that explains the
design instead of the product.
**Exit:** removing any remaining block loses real user capability or proof.

## colorize

**When:** a neutral interface carries no hierarchy and the brief wants warmth,
materiality, or identity.
**Change:** introduce one semantic accent role used for primary action, selected
state, and one focal highlight; tint `--surface` and `--ink-muted` `2%-4%`
toward the material hue; verify light and dark parity.
**Exit:** accent usage is intentional and sparse, and `render_audit.js` reports
`contrastSuspects: 0` in both themes.

## harden

**When:** the happy path works and the edges have not been designed.
**Change:** empty, filtered-empty, loading, error, validation, and boundary
states; `200%` zoom; `320 px` width; keyboard-only traversal with `inert` on
closed overlays; `prefers-reduced-motion`; rapid interrupted clicks.
**Exit:** every state names what happened and what to do next, and
`viewport_probe.js` reports zero unresolved overflows or collisions.

## clarify

**When:** labels describe the design instead of the task.
**Change:** rewrite controls as concrete verbs the user recognises, errors as
cause plus recovery next to the field, and headings as clear domain statements.
Delete meta-copy and filler buzzwords.
**Exit:** a first-time visitor can complete the core task without reading
explanatory paragraphs.

## adapt

**When:** mobile is merely a crushed vertical stack of desktop.
**Change:** recompose by mobile task priority: keep the interactive centerpiece
usable with thumbs (`>= 44px` targets where practical, never `< 24px`), convert
hover-only disclosures into explicit toggles, and give wide tables or matrices a
deliberate card/detail or contained-scroll pattern.
**Exit:** the concept and full capability survive at `320 px` and `390 px` with
zero document overflow.

## onboard

**When:** the first run or empty state leaves the user staring at blank chrome.
**Change:** pre-load realistic domain presets or one-click sample scenarios so
the visitor experiences the live product immediately, and make empty states
actionable invitations.
**Exit:** a new visitor reaches a meaningful interactive result in one click.

## Using a move in a report

Say which move you ran, on what target, and what the exit criterion measured.
"polish + animate on the roast configurator: concentric 16/10px radii, tabular
readouts, 180ms SVG curve interpolation, 0 contrast suspects" is a result.
"Improved the design" is not.
