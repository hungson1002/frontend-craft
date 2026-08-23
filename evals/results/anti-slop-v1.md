# Anti-slop tournament v1

This tournament measures whether frontend guidance produces authored, brief-specific interfaces instead of a polished template repeated across unrelated subjects. It is a specialized diagnostic, not a replacement for the broader execution and quality tournament.

## Result

| Rank | Condition | Anti-slop | Page | Portfolio | Execution | Page pairwise | Portfolio pairwise | Median total tokens | Failures |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | baseline | **91.76** | **93.50** | 84.80 | **90.05** | **90.00%** | 58.33% | **123,024** | 0 |
| 2 | ui-ux-pro-max | 90.06 | 91.07 | 86.03 | 89.08 | 48.33% | 58.33% | 142,860 | 0 |
| 3 | frontend-design | 89.87 | 89.79 | **90.20** | 87.48 | 43.33% | **83.33%** | 183,589 | 0 |
| 4 | frontend-craft 0.3.0 | 89.43 | 90.98 | 83.27 | 89.40 | 55.00% | 50.00% | 154,984 | 0 |
| 5 | design-taste-frontend | 63.56 | 67.68 | 47.07 | 80.25 | 13.33% | 0.00% | 503,994 | 0 |

Primary anti-slop score = `80% mean anonymous page score + 20% anonymous cross-case portfolio score`. Execution and token use are reported separately and do not alter the specialized score.

The unskilled baseline won this test. Frontend Craft 0.3.0 did not demonstrate an anti-slop advantage over the model used here.

## Setup

- Model: `gpt-5.6-sol`
- Reasoning: `medium`
- Generation samples: 25, one fresh sample for each of five conditions across five cases
- Page reviews: 15, three independent blinded model reviews per case
- Portfolio reviews: 3 independent blinded model reviews
- Required viewports: 320, 390, 768, 1024, and 1440 CSS pixels
- Human reviewers: none
- Generation failures: 0
- Total generation tokens: 6,000,509
- Frontend Craft snapshot: `47dc9c79935da1d401688f0a3956df2a9f48e5f43b71c77de91838ba60bdb84a`

The five prompts were deliberately style-light: a risograph workshop, coastal instrument maker, documentary film week, seed library, and choir rehearsal product. The generator never saw the anti-slop rubric or competitor outputs.

## Page scores by case

| Case | 1st | Score | Frontend Craft | Frontend Craft rank |
|---|---|---:|---:|---:|
| risograph-workshop | baseline | 93.04 | 88.12 | 4 |
| coastal-instruments | baseline | 92.76 | 90.69 | 3 |
| documentary-week | baseline | 96.03 | 91.77 | 4 |
| seed-library | frontend-craft | **94.19** | **94.19** | **1** |
| choir-practice | baseline | 93.03 | 90.11 | 3 |

## What the review found

Frontend Craft remained strong at brief identity, content specificity, and usable implementation. Its largest weakness appeared only when all five pages were viewed together:

- pale or cream editorial canvases recurred across unrelated domains;
- oversized serif display type and small uppercase kickers appeared repeatedly;
- orange-red and dark-green accents became a recognizable generator signature;
- boxed process rows, catalogs, and forms reused similar construction;
- the portfolio therefore scored 73.33 for repetition control and 83.27 overall, behind `frontend-design` at 90.20.

The baseline also repeated split heroes, large editorial headlines, and cream/dark-green or navy palettes. It nevertheless won four cases on page-level identity, hierarchy, and content specificity. This model was already capable of avoiding obvious startup-template slop without an added skill.

`design-taste-frontend` suffered a different failure: broken reveal behavior and large blank regions materially damaged two rendered pages, while a dark industrial language repeated across unrelated briefs. Its long context also produced a median of 503,994 total tokens.

## Interpretation

This result does not contradict the broader held-out tournament, where Frontend Craft 0.3.0 ranked first at 91.10 for combined quality, execution, and efficiency. It shows that the broader rubric and this specialized rubric measure different things.

The actionable failure is cross-brief convergence. Adding a longer list of banned motifs would risk replacing one house style with another. A future revision should instead test a small direction-selection change on new prompts that were not used in this tournament.

## Limitations

- One generation sample per condition and case is insufficient for a strong statistical claim.
- Reviewers were independent model sessions, not professional human designers.
- Generator and reviewers used the same model family, although with separate contexts and hidden identities.
- The five cases are now tuning data. They must not be presented as held-out evidence for a future revision.
- Differences among `ui-ux-pro-max`, `frontend-design`, and `frontend-craft` are small enough that their exact order may change with repetition.
- The result applies only to the recorded model, prompts, skill snapshots, and runtime.

## Reproduce

```bash
python evals/run_tournament.py \
  --run-dir benchmark-runs/anti-slop-v1 \
  --cases-file evals/anti-slop-cases.yaml

python evals/evaluate_tournament.py \
  --run-dir benchmark-runs/anti-slop-v1

python evals/run_anti_slop_review.py \
  --run-dir benchmark-runs/anti-slop-v1 \
  --reviewers 3

python evals/aggregate_anti_slop.py \
  --run-dir benchmark-runs/anti-slop-v1
```

Raw run artifacts are intentionally excluded from the repository. The prompts, rubric, schemas, runners, hashes, and durable report remain versionable.
