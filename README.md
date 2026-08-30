<p align="center">
  <img src="./assets/frontend-craft-mark.svg" alt="Frontend Craft logo" width="88" height="88" />
</p>

# Frontend Craft

Context-aware frontend design, implementation, and visual QA for AI coding agents.

Frontend Craft helps an agent turn a real product brief into a responsive, accessible interface without imposing one fashionable house style. It supports brand pages, product surfaces, commerce, dashboards, forms, portfolios, and redesigns while keeping instruction loading and validation proportional to the task.

> Fit the product. Finish the task. Verify the result.

[Why Frontend Craft](#why-frontend-craft) · [Install](#install) · [Usage](#usage) · [How it works](#how-it-works) · [Validation](#validation) · [Development](#development) · [License](#license)

## Status

Current release: `0.4.0`

The release passes all seven locked acceptance checks in the unseen `anti-slop-forward-v5` suite: 93.18 anti-slop, 97.13 portfolio diversity, 91.38 execution, and zero generation failures.

This project treats benchmark failures as product data, not marketing copy.

## Why Frontend Craft

Many frontend prompts fail in one of two ways: the result is visually generic, or it looks polished while losing task clarity, states, responsive behavior, or existing workflows. Frontend Craft keeps those concerns in one workflow.

| Capability | What it changes |
|---|---|
| Brief-fidelity contract | Separates requirements, prohibitions, safe creative freedom, evidence, and high-impact unknowns before visual exploration |
| Behavior-truth contract | Requires controls to mutate every dependent state they claim to govern and keeps prototype action labels honest |
| Brief-derived direction | Connects audience, outcome, trust, density, and content shape to visual decisions |
| Visual-source workflow | Uses supplied, generated, or production references before code when visual quality is the primary outcome |
| Reference acceptance gate | Rejects polished references that lack focus, product evidence, narrative continuity, or a credible mobile translation |
| Two-pass design lead planning | Commits to one subject-specific direction, critiques it once, and spends boldness on one signature element |
| Complexity and subtraction pass | Budgets novelty across the whole page and removes the strongest unsupported move before adding polish |
| Risk-calibrated signature craft | Requires authored detail while moving novelty into clarity and recovery for high-risk product flows |
| Middle-of-pack gate | Forces one focused correction when a result is correct and clean but still interchangeable or behaviorally generic |
| Brand and product modes | Applies different quality bars to expressive marketing surfaces and task-heavy interfaces |
| Senior visual judgment | Anchors composition in product evidence, relevant references, and a rendered release gate |
| Optional direction seed | Breaks a tie between evidence-backed directions without inventing the visual concept |
| Progressive references | Loads only the guidance relevant to the current risk instead of one monolithic manual |
| Responsive composition | Reorders, transforms, discloses, or contains content instead of merely shrinking desktop |
| State and accessibility floor | Preserves keyboard flow, focus, errors, recovery, loading, empty, success, and destructive states |
| Deterministic audit | Finds structural HTML, accessibility, motion, overflow, and inline JavaScript risks |
| Rendered verification | Prevents source-only claims about visual or responsive quality |
| Reproducible evals | Records prompts, hashes, tokens, screenshots, anonymous mappings, and reviewer outputs |

## Install

Install with the Skills CLI:

```bash
npx skills add hungson1002/frontend-craft
```

## Usage

Ask naturally:

```text
Build a responsive landing page for a repairable desk lamp.
```

Or invoke the skill explicitly:

```text
Use $frontend-craft to redesign this checkout without changing its information architecture.
```

Useful task shapes:

| Mode | Example |
|---|---|
| Create | `Create an analytics dashboard with comparison, filtering, and empty states.` |
| Redesign | `Modernize this inventory app while preserving every route and workflow.` |
| Review | `Review this settings page for hierarchy, responsive behavior, and accessibility.` |
| Polish | `Polish the existing page without changing its scope or component architecture.` |

Frontend Craft does not target backend-only work or native interfaces with no frontend surface.

### Working with Impeccable

Frontend Craft can cooperate with [Impeccable](https://github.com/pbakaus/impeccable) without requiring it. When a project already contains `PRODUCT.md`, `DESIGN.md`, or `.impeccable/design.json`, Frontend Craft uses those files as design evidence and preserves them unless you ask for changes.

Use Impeccable for an explicitly requested visual exploration, critique, or live browser-annotation pass; use Frontend Craft to carry the accepted direction through native implementation, behavior, responsive composition, accessibility, and final rendered verification. Assign one tool to each pass so audits and polish loops are not duplicated. The detailed handoff policy lives in [`references/ecosystem-cooperation.md`](references/ecosystem-cooperation.md).

## How it works

1. **Inspect** the existing stack, assets, content, components, and constraints.
2. **Frame** the brief-fidelity contract, user, outcome, register, density, and visual direction.
3. **Source** and accept or reject a supplied, generated, or production visual reference when beauty is the primary outcome.
4. **Seed** only when two evidence-backed directions remain tied.
5. **Shape** hierarchy, actions, responsive priority, and required states.
6. **Systemize** type, color, spacing, containers, a required visible radius family, optional borders, elevation, and motion.
7. **Build** with semantic HTML and native project patterns.
8. **Verify** with the deterministic audit, rendered comparison, and a subtraction-first correction when visual quality is in scope.
9. **Stop** when the requested task and quality floor pass.

The normal context budget is two focused references, or three for a mixed, dense, or redesign task. The core avoids loading the complete design manual for every request.

### Senior-practice basis

The project treats senior frontend craft as outcome ownership rather than decorative polish. Its quality model draws on public engineering practice: [Vercel Design Engineer Principles](https://vercel.com/design/engineer) and [Design Engineering at Vercel](https://vercel.com/blog/design-engineering-at-vercel) for whole-experience ownership, code prototyping, cross-input support, performance, and accessibility; [Linear's UI redesign](https://linear.app/now/how-we-redesigned-the-linear-ui) for environment, appearance, and hierarchy stress tests plus dogfooding; [GOV.UK progressive enhancement](https://www.gov.uk/service-manual/technology/using-progressive-enhancement) for resilient HTML-first delivery; [WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) for interaction access; and [web.dev responsive design](https://web.dev/learn/design/) for layout, typography, input, and device adaptation. These sources inform project-native rules and rubrics; they are not copied style presets.

## Tools

### Direction seed

For greenfield work without a brand kit, the skill runs one compact deterministic tie-breaker. It varies foundation, type voice, edge language, section rhythm, opening bias, and dominant device while leaving product evidence and usability in control.

```bash
python scripts/direction_seed.py "Brand name primary task"
```

### Static audit

The auditor uses the Python standard library and optionally an existing Node.js binary to check inline JavaScript syntax.

```bash
python scripts/audit_frontend.py path/to/index.html
python scripts/audit_frontend.py path/to/project --format json
python scripts/audit_frontend.py path/to/project --fail-on warning
```

It checks deterministic risks such as duplicate IDs, broken labels, unnamed controls, missing metadata, unsafe blank targets, animation without reduced-motion handling, risky viewport sizing, hidden overflow, and invalid inline JavaScript. It does not prove rendered contrast, accessibility, or visual quality.

### Viewport probe

Run `scripts/viewport_probe.js` through browser evaluation on a rendered page. It reports document overflow and elements crossing the viewport boundary, including layout failures that source inspection cannot prove.

## Validation

Release 0.4.0 was evaluated against locked absolute thresholds on five unseen briefs. The run generated five complete interfaces, used three independent page reviews per case, and received three independent cross-case portfolio reviews.

| Metric | Required | 0.4.0 result |
|---|---:|---:|
| Anti-slop | 91.00 | **93.18** |
| Page authorship | 91.00 | **92.19** |
| Portfolio diversity | 90.00 | **97.13** |
| Cliche resistance | 88.00 | **90.00** |
| Repetition control | 88.00 | **91.33** |
| Execution | 88.00 | **91.38** |
| Generation failures | 0 | **0** |

Median total usage was **126,015 tokens**. The locked cases, evaluation scripts, scoring schema, and aggregation tests remain in `evals/`; generated result artifacts are intentionally excluded from the repository.

## Project structure

```text
frontend-craft/
|-- SKILL.md
|-- agents/
|   `-- openai.yaml
|-- references/
|   |-- brief-and-direction.md
|   |-- brand-surfaces.md
|   |-- product-surfaces.md
|   |-- foundations.md
|   |-- responsive.md
|   |-- interaction-and-motion.md
|   |-- accessibility-and-states.md
|   |-- stack-integration.md
|   |-- anti-patterns.md
|   |-- visual-judgment.md
|   `-- visual-qa.md
|-- scripts/
|   |-- audit_frontend.py
|   |-- direction_seed.py
|   `-- viewport_probe.js
|-- tests/
|   |-- test_audit_frontend.py
|   `-- test_direction_seed.py
|-- evals/
|   |-- cases.yaml
|   |-- anti-slop-cases.yaml
|   |-- anti-slop-forward-v5-cases.yaml
|   |-- tournament-rubric.yaml
|   |-- anti-slop-rubric.yaml
|   |-- visual-editor-rubric.yaml
|   |-- run_tournament.py
|   |-- evaluate_tournament.py
|   |-- run_blind_review.py
|   |-- run_anti_slop_review.py
|   |-- aggregate_tournament.py
|   |-- aggregate_anti_slop.py
|   `-- results/
|-- LICENSE
`-- README.md
```

## Development

Run the focused checks:

```bash
python -m unittest discover -s tests -v
python path/to/skill-creator/scripts/quick_validate.py .
```

Behavioral changes should be driven by repeated failure classes, not one favorite landing page. Once a prompt has informed a change, treat it as tuning data and use new prompts for forward validation.

For inexpensive iteration, `evals/visual-editor-rubric.yaml` reviews four rendered views with a compact JSON response. It is a correction tool, not a replacement for independent forward validation, and the published `0.4.0` scores predate this rubric.

Contributions should preserve three properties:

- instructions change decisions instead of restating what capable models already know;
- optional detail stays behind progressive reference routing;
- benchmark claims remain reproducible, scoped, and honest.

## License

MIT © 2026 Huxon. See [LICENSE](LICENSE).
