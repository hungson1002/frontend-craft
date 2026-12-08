<p align="center">
  <img src="./assets/frontend-craft-mark.svg" alt="Frontend Craft logo" width="88" height="88" />
</p>

# Frontend Craft

A neutral frontend design, implementation, and rendered-QA skill for Codex.

Frontend Craft does not ship a house style. It starts from the current brief, supplied references, brand evidence, product tasks, and repository constraints. When those inputs leave room for invention, the skill explores different structural concepts and derives visual character from the subject rather than from preset motifs.

## What it does

- Reads the page kind, audience, task, content, constraints, references, and existing system before styling.
- Structures hierarchy and responsive priority before choosing typography, color, imagery, shape, or motion.
- Preserves routes, workflows, terms, states, and analytics-sensitive labels during redesigns.
- Requires controls to perform the state changes their labels promise.
- Uses the repository's stack and design primitives before adding dependencies.
- Verifies semantic HTML, accessibility, responsive geometry, interactions, and rendered behavior.
- Refuses to claim visual quality when no browser render was inspected.

It does not prescribe heroes, cards, font pairings, palettes, corner treatments, animation recipes, creative signatures, or style families.

## Install

```bash
npx skills add hungson1002/frontend-craft
```

## Use

Ask naturally:

```text
Use $frontend-craft to build this page from the supplied brand guide and product requirements.
```

```text
Use $frontend-craft to redesign this checkout without changing its routes, fields, labels, or workflow.
```

```text
Use $frontend-craft to review this dashboard for task hierarchy, responsive behavior, accessibility, and truthful controls.
```

Supported modes are Create, Redesign, Review, and Polish. Backend-only work and native interfaces without a web surface are outside scope.

## Decision order

1. User requirements, prohibitions, references, and feedback.
2. Existing brand assets, tokens, product content, workflows, and repository conventions.
3. Audience task, environment, risk, and expected familiarity.
4. Relevant production references or established design systems.
5. General frontend judgment.

The skill never reverses this order to satisfy a trend.

## Verification & Blueprint CLI

Before authoring a new surface or redesign, resolve visual morphology, dials, stack guardrails, and detected local photography:

```bash
python scripts/design_blueprint.py "brief summary and domain keywords" --project-dir path/to/project
```

For standalone HTML or component source auditing:

```bash
python scripts/audit_frontend.py path/to/page --fail-on warning
python scripts/audit_frontend.py path/to/src --check-source --fail-on warning
```

For rendered work, evaluate `scripts/viewport_probe.js` and `scripts/render_audit.js` at the required widths across light and dark presentations. Unresolved overflow, unowned collisions, contrast failures, or clipped text are release failures. Intentional overlap must share a `data-overlap-owner` ancestor and still pass visual inspection.

Browser inspection covers relevant widths among 320, 390, 768, 1024, and 1440 pixels, keyboard flow, touch/pointer behavior, 200% zoom, reduced motion, wrapping, and real state transitions. Without browser evidence the result remains an incomplete draft.

## Structure

```text
frontend-craft/
|-- SKILL.md
|-- references/
|   |-- design-data.md
|   |-- micro-craft.md
|   |-- moves.md
|   |-- slop-rules.md
|   `-- stack-patterns.md
|-- agents/
|   `-- openai.yaml
|-- scripts/
|   |-- audit_frontend.py
|   |-- design_blueprint.py
|   |-- render_audit.js
|   `-- viewport_probe.js
|-- tests/
|-- evals/
|-- LICENSE
`-- README.md
```

## Development

```bash
python -m unittest discover -s tests -v
```

Core method lives in `SKILL.md` with selectively loaded companion tables in `references/`. Tests and evals measure observable behavior, preservation, accessibility, responsive geometry, tactile visual craft, and task completion without rewarding a fixed house style.

## License

MIT © 2026 Huxon. See [LICENSE](LICENSE).
