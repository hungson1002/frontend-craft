# Held-out v3 result

## What was held out

Five cases were not used to derive the screening fixes: music login, permission administration table, repairable product detail, account settings, and onboarding with distinct empty states. Four conditions were rerun from fresh contexts: Frontend Craft, frontend-design, ui-ux-pro-max, and baseline. Each of the five cases received three independent blinded model reviews after neutral browser/static evaluation.

## Optimization effect

Between the first held-out attempt and `0.3.0`, Frontend Craft changed from a shorter-reference-only strategy to an execution-aware contract:

- all selected references must be read in one batch;
- a standalone artifact crossing 40 KB triggers removal of duplication, sample excess, and ornamental scope;
- the bundled audit checks inline JavaScript and runs once with warnings as failures;
- ad hoc validators and repeated required-ID scans are prohibited;
- tables, offscreen controls, credential confirmation, skip/resume, document overflow, minimum functional type, and unsafe user-data rendering have explicit invariants.

Across the exact five prompts, Frontend Craft changed as follows:

| Measure | v2 | v3 | Change |
|---|---:|---:|---:|
| Total generation tokens | 857,313 | 602,423 | −29.7% |
| Generation tool commands | 25 | 18 | −28.0% |
| Artifact bytes | 188,999 | 152,746 | −19.2% |
| Median total tokens | 182,506 | 118,387 | −35.1% |
| Hard generation failures | 0 | 0 | unchanged |

The `0.3.0` `SKILL.md` snapshot used for generation was SHA-256 `47dc9c79935da1d401688f0a3956df2a9f48e5f43b71c77de91838ba60bdb84a` and 8,184 bytes.

## Primary leaderboard

Total context tokens define the primary within-case efficiency rank; cached-adjusted cost is reported separately because cache hits varied with run order.

| Rank | Condition | Headline | Blind quality | Execution | Efficiency | Pairwise | Median total tokens | Failures |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | frontend-craft | 91.10 | 92.01 | 89.71 | 88.65 | 62.22% | 118,387 | 0 |
| 2 | baseline | 87.86 | 89.99 | 88.75 | 71.75 | 62.22% | 99,944 | 0 |
| 3 | frontend-design | 87.78 | 87.95 | 90.93 | 78.79 | 28.89% | 116,636 | 0 |
| 4 | ui-ux-pro-max | 82.85 | 90.28 | 91.99 | 11.68 | 46.67% | 257,521 | 0 |

Frontend Craft had the highest blind quality and primary headline. It did not use the fewest raw tokens; its advantage is quality per total context cost.

## Sensitivity and remaining risks

When efficiency uses uncached input plus output instead, frontend-design ranks first at 88.36 and Frontend Craft second at 88.15. This 0.21-point reversal is reported because cache-adjusted input was visibly order-dependent. Both leaderboards, per-case samples, screenshots, and raw reviews are retained.

Remaining Frontend Craft defects include a 12px document overflow at the 768px login layout in this stochastic sample, overly dense long-form mobile product copy, and conventional treatment in account settings. The result establishes top placement only for the primary metric, this model, these versions, and this local suite. More generation repetitions and independent human reviewers are still required for a strong market-wide claim.
