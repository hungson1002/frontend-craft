# Design-tool cooperation

Load this reference only when another design-agent system is already installed or the user explicitly asks Frontend Craft to work with one. Frontend Craft remains usable without an external design skill.

## Shared context

- Read repository-owned product and design artifacts before framing a direction. This includes `PRODUCT.md`, `DESIGN.md`, and `.impeccable/design.json` when present.
- Resolve conflicts in this order: the current user request, existing product behavior and content, committed project guidance, then tool-generated suggestions.
- Preserve these files unless the user asks to initialize or revise design context. Never replace a detailed project contract with a generic generated one.
- Treat local caches, screenshots, sessions, and previews as tool state rather than product requirements.

## One owner per pass

Avoid stacking two broad workflows over the same surface. Choose the smallest owner that matches the request:

| Pass | Default owner | Cooperation rule |
|---|---|---|
| Product framing and implementation | Frontend Craft | Consume existing design context; keep stack, behavior, states, and rendered delivery in one loop. |
| Early visual exploration | External design tool, when explicitly requested | Return one accepted direction or compact design contract; Frontend Craft translates it into the project. |
| UX/design critique | Whichever tool the user invoked | Convert findings into one prioritized correction list; do not immediately repeat a second full critique. |
| Deterministic source audit | Frontend Craft auditor | Run once for supported files. Use another detector only for checks it uniquely covers. |
| Browser annotation or live visual variants | External live tool, when available | Keep the current preview session; do not create a competing preview harness. |
| Final implementation and responsive verification | Frontend Craft | Verify behavior, geometry, keyboard flow, required viewports, and honest action outcomes. |

When both tools report the same issue, keep the finding with the clearer evidence. When they disagree, inspect the rendered behavior and the committed product contract instead of voting between tools.

## Command handoff

Map intent, not command names:

- An external `shape`, `critique`, or visual exploration result becomes evidence for Frontend Craft's `Frame` and `Shape` stages.
- An external `audit` supplements, but does not prove, Frontend Craft's accessibility, responsive, behavior, or rendered gates.
- An external `polish` should happen before Frontend Craft's final `Verify`, or Frontend Craft should own the polish pass itself. Do not alternate open-ended polish rounds.
- A request to install, initialize, or modify another tool is separate from using Frontend Craft and requires the user's explicit intent.

## Integration boundary

Do not vendor another skill's prompts, command tree, detector implementation, hooks, or runtime into Frontend Craft. Link to its public installation documentation when needed. This keeps dependencies optional, avoids duplicated instructions, and lets each project update or remove the external tool independently.

This cooperation model adapts the general idea of shared design context and staged design commands from Impeccable into Frontend Craft's existing inspect-to-verify workflow. Its wording, routing, and ownership model are project-native; no Impeccable code or prompt content is included.
