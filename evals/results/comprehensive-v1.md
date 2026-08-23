# Comprehensive v1 screening

## Scope

- Model: `gpt-5.6-sol`, reasoning `medium`, Codex CLI `0.146.0`.
- Seven stratified cases: developer-tool landing, cultural portfolio, analytics dashboard, checkout, documentation, public-service form, and legacy redesign.
- Five isolated conditions: Frontend Craft, design-taste-frontend, frontend-design, ui-ux-pro-max, and no-skill baseline.
- 35 fresh generation sessions, five required browser widths, deterministic static/task gates, and 21 independent blinded model reviews.
- All prompts, skill snapshots, hashes, raw outputs, screenshots, answer keys, review JSON, usage, and failures are retained under the ignored `benchmark-runs/comprehensive-v1/` directory.

The rubric and metric weights were locked before generation. See [METHODOLOGY.md](../METHODOLOGY.md) and [tournament-rubric.yaml](../tournament-rubric.yaml).

## Primary leaderboard

The primary efficiency rank uses total context tokens because cache hits depend on run order and environment.

| Rank | Condition | Headline | Blind quality | Execution | Efficiency | Pairwise | Median total tokens | Failures |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | frontend-craft | 89.46 | 90.69 | 89.57 | 81.17 | 63.10% | 156,821 | 0 |
| 2 | baseline | 87.61 | 86.79 | 92.09 | 81.71 | 42.86% | 138,424 | 0 |
| 3 | frontend-design | 87.59 | 89.73 | 86.26 | 76.99 | 52.38% | 141,092 | 1 |
| 4 | ui-ux-pro-max | 85.94 | 90.74 | 90.92 | 42.26 | 76.19% | 171,388 | 1 |
| 5 | design-taste-frontend | 58.10 | 58.15 | 74.10 | 17.81 | 15.48% | 343,909 | 1 |

Headline = 25% execution + 65% blind quality + 10% efficiency.

## Cache-adjusted sensitivity

Using uncached input plus output tokens changed absolute scores but not the screening order: Frontend Craft remained first at 87.59, followed by baseline 87.41 and frontend-design 86.79. Cache-adjusted values remain useful as a runtime-cost observation, but they are not stable enough to define skill efficiency by themselves.

## Findings used for tuning

Frontend Craft led the broad headline but repeated several defects: decision data hidden or pushed offscreen on mobile, undersized metadata, wide tables without a complete narrow-screen representation, fixed feedback covering controls, non-focusable programmatic focus targets, duplicated validation relationships, and lost options during redesign. The common reference route also consumed more context than necessary.

These findings produced the smaller reference router and the first invariant set. The five remaining cases were held out from this diagnosis and used for the later `0.2` and `0.3` checks.

## Limitations

This is one generation repetition per condition and three blinded model-review repetitions per case, all on one model family. Three conditions timed out on the redesign case. It supports comparison within the recorded suite, not a universal market claim.
