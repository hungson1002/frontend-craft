# Frontend Craft

Context-aware frontend design, implementation, and visual QA for AI coding agents.

Frontend Craft helps an agent turn a real product brief into a responsive, accessible interface without imposing one fashionable house style. It supports brand pages, product surfaces, commerce, dashboards, forms, portfolios, and redesigns while keeping instruction loading and validation proportional to the task.

> Fit the product. Finish the task. Verify the result.

[Why Frontend Craft](#why-frontend-craft) · [Install](#install) · [Usage](#usage) · [How it works](#how-it-works) · [Benchmarks](#benchmarks) · [Development](#development) · [License](#license)

## Status

Current release: `0.4.0`

The release passes all seven locked acceptance checks in the unseen `anti-slop-forward-v5` suite: 93.18 anti-slop, 97.13 portfolio diversity, 91.38 execution, and zero generation failures. The earlier 0.3.0 snapshot ranked first in the five-case `heldout-v3` comprehensive tournament at 91.10; 0.4.0 has not been rerun on that now-public suite.

This project treats benchmark failures as product data, not marketing copy.

## Why Frontend Craft

Many frontend prompts fail in one of two ways: the result is visually generic, or it looks polished while losing task clarity, states, responsive behavior, or existing workflows. Frontend Craft keeps those concerns in one workflow.

| Capability | What it changes |
|---|---|
| Brief-derived direction | Connects audience, outcome, trust, density, and content shape to visual decisions |
| Brand and product modes | Applies different quality bars to expressive marketing surfaces and task-heavy interfaces |
| Anti-convergence seed | Breaks the model's recurring house style when a greenfield brief has no brand evidence |
| Progressive references | Loads only the guidance relevant to the current risk instead of one monolithic manual |
| Responsive composition | Reorders, transforms, discloses, or contains content instead of merely shrinking desktop |
| State and accessibility floor | Preserves keyboard flow, focus, errors, recovery, loading, empty, success, and destructive states |
| Deterministic audit | Finds structural HTML, accessibility, motion, overflow, and inline JavaScript risks |
| Rendered verification | Prevents source-only claims about visual or responsive quality |
| Reproducible evals | Records prompts, hashes, tokens, screenshots, anonymous mappings, and reviewer outputs |

## Install

Copy the complete `frontend-craft` folder into the skills directory used by your agent. For Codex on Windows, a typical global location is:

```text
C:\Users\<you>\.codex\skills\frontend-craft
```

Keep `SKILL.md`, `references/`, and `scripts/` together because the entrypoint routes to those relative resources. Automatic invocation remains enabled; explicit invocation also works.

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

## How it works

1. **Inspect** the existing stack, assets, content, components, and constraints.
2. **Seed** only greenfield work without brand evidence, using a deterministic six-axis tie-breaker.
3. **Frame** the user, outcome, register, density, and visual direction.
4. **Shape** hierarchy, actions, responsive priority, and required states.
5. **Systemize** type, color, spacing, containers, borders, elevation, and motion.
6. **Build** with semantic HTML and native project patterns.
7. **Verify** once with the deterministic audit and an existing browser path when available.
8. **Stop** when the requested task and quality floor pass.

The normal context budget is two focused references, or three for a mixed, dense, or redesign task. The core avoids loading the complete design manual for every request.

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

## Benchmarks

Frontend Craft includes two complementary evaluation tracks.

### Comprehensive frontend quality

The recorded 0.3.0 `heldout-v3` tournament combines 65% blind rendered quality, 25% execution, and 10% efficiency across five held-out cases.

| Rank | Condition | Score | Blind quality | Execution | Efficiency |
|---:|---|---:|---:|---:|---:|
| 1 | frontend-craft | **91.10** | **92.01** | 89.71 | **88.65** |
| 2 | baseline | 87.86 | 89.99 | 88.75 | 71.75 |
| 3 | frontend-design | 87.78 | 87.95 | 90.93 | 78.79 |
| 4 | ui-ux-pro-max | 82.85 | 90.28 | **91.99** | 11.68 |

Read [the held-out report](evals/results/heldout-v3.md) and [the tournament methodology](evals/METHODOLOGY.md).

### Anti-slop specialization

The competitive `anti-slop-v1` tournament exposed the 0.3.0 release's cross-brief convergence. It used five style-light briefs, 25 fresh generations, 15 anonymous page reviews, and three anonymous cross-case portfolio reviews.

| Rank | Condition | Anti-slop | Page | Portfolio | Median tokens |
|---:|---|---:|---:|---:|---:|
| 1 | baseline | **91.76** | **93.50** | 84.80 | **123,024** |
| 2 | ui-ux-pro-max | 90.06 | 91.07 | 86.03 | 142,860 |
| 3 | frontend-design | 89.87 | 89.79 | **90.20** | 183,589 |
| 4 | frontend-craft | 89.43 | 90.98 | 83.27 | 154,984 |
| 5 | design-taste-frontend | 63.56 | 67.68 | 47.07 | 503,994 |

Frontend Craft 0.3.0 remained strong on individual pages but repeated a pale editorial canvas, serif display type, warm accents, and boxed content grammar across unrelated briefs. Read [the competitive report](evals/results/anti-slop-v1.md).

Release 0.4.0 was then evaluated only against locked absolute thresholds, as requested, on five unseen briefs. Each case received three independent page reviews and the complete set received three independent portfolio reviews.

| Metric | Required | 0.4.0 result |
|---|---:|---:|
| Anti-slop | 91.00 | **93.18** |
| Page authorship | 91.00 | **92.19** |
| Portfolio diversity | 90.00 | **97.13** |
| Cliche resistance | 88.00 | **90.00** |
| Repetition control | 88.00 | **91.33** |
| Execution | 88.00 | **91.38** |
| Generation failures | 0 | **0** |

Median total tokens fell to **126,015**, down 18.7% from Frontend Craft 0.3.0 in the competitive anti-slop run. Read [the forward-validation report](evals/results/anti-slop-forward-v5.md) for the complete development trail, hashes, category scores, and limitations.

“Top” always means top among the recorded model, prompt suite, skill snapshots, and runtime. A market-wide claim would require more models, repeated samples, independently maintained prompts, and professional human reviewers.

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

Contributions should preserve three properties:

- instructions change decisions instead of restating what capable models already know;
- optional detail stays behind progressive reference routing;
- benchmark claims remain reproducible, scoped, and honest.

## License

MIT © 2026 Huxon. See [LICENSE](LICENSE).
