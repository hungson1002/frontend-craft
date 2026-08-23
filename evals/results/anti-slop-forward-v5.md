# Anti-slop forward validation v5

This report validates Frontend Craft 0.4.0 against absolute anti-slop thresholds after the competitive v1 tournament found cross-brief convergence. It tests only `frontend-craft`; it is an acceptance test, not a competitor ranking.

## Verdict

**PASS — 7 of 7 locked checks passed.**

| Check | Minimum or maximum | Result |
|---|---:|---:|
| Anti-slop score | >= 91.00 | **93.18** |
| Mean page score | >= 91.00 | **92.19** |
| Portfolio score | >= 90.00 | **97.13** |
| Cliche resistance | >= 88.00 | **90.00** |
| Repetition control | >= 88.00 | **91.33** |
| Execution | >= 88.00 | **91.38** |
| Generation failures | <= 0 | **0** |

Primary score = `80% mean anonymous page score + 20% anonymous cross-case portfolio score`. Execution and token use remain separate diagnostics.

## Setup

- Model: `gpt-5.6-sol`
- Reasoning: `medium`
- Cases: five unseen greenfield briefs
- Generations: five, one per case
- Page reviews: 15, three independent reviews per case
- Portfolio reviews: three independent cross-case reviews
- Mean reviewer confidence: 0.975
- Human reviewers: none
- Skill SHA-256: `1259f1739f6fe5923a4659055d9b988fedde776dcfe028a5bf86b741558632fb`
- Cases SHA-256: `0ec2f89d50f97cd0914b0851bb9208de988d53df4dcf578f13a9e7d368ff3cf3`
- Rubric SHA-256: `398792fb1a1177e2b921cf2057ce766b902abdb9154c8c7e7fb979edda49c4f`

The briefs covered cooperative bulk ordering, wildfire mutual aid, a type-foundry catalog, dog-adoption matching, and a district-heating operations console. The generator did not receive the rubric or prior outputs.

## Category results

| Page category | Score |
|---|---:|
| Brief identity | 95.33 |
| Layout authorship | 91.47 |
| Hierarchy and rhythm | 89.33 |
| Cliche resistance | 90.00 |
| Content specificity | 99.47 |
| Responsive finish | 85.87 |

| Portfolio category | Score |
|---|---:|
| Structural range | 98.67 |
| Visual range | 95.33 |
| Domain differentiation | 100.00 |
| Repetition control | 91.33 |

The weakest remaining category is responsive finish. Reviewers identified clipped mobile category navigation and a sticky basket summary overlapping content in the bulk-order case. Passing the aggregate gate does not make those defects acceptable product work; they are the next focused improvement target.

## Execution and efficiency

| Case | Execution | Total tokens | Effective tokens | Seconds |
|---|---:|---:|---:|---:|
| bulk-food-order | 86.88 | 115,162 | 35,546 | 198.3 |
| wildfire-mutual-aid | 89.50 | 126,015 | 43,327 | 255.0 |
| type-foundry-catalog | 87.50 | 118,247 | 31,463 | 198.1 |
| adoption-matching | 93.50 | 147,975 | 40,967 | 292.4 |
| district-heating-console | 99.50 | 127,494 | 37,638 | 270.1 |

Median total tokens were **126,015** and median effective tokens were **37,638**. Median total use fell 18.7% from Frontend Craft 0.3.0's 154,984 tokens in the competitive anti-slop run.

## Development trail

All thresholds were fixed before these forward suites ran. Every suite used new prompts, so scores show forward behavior rather than repeated tuning on the same pages. Because the cases differ, the rows are diagnostics rather than a controlled causal comparison.

| Suite | Main change under test | Anti-slop | Page | Portfolio | Repetition | Execution | Median tokens | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| forward-v1 | Noun-swap direction check | 88.94 | 89.17 | 88.00 | 76.67 | 91.10 | 129,077 | Fail |
| forward-v2 | Content-derived page skeleton | 91.08 | 91.53 | 89.27 | 78.67 | 94.85 | 128,939 | Fail |
| forward-v3 | Mandatory default-cluster gate | 92.84 | 92.54 | 94.03 | 86.67 | 88.61 | 127,400 | Fail |
| forward-v4 | Prevent neo-brutalist substitution | 91.31 | 91.91 | 88.90 | 76.67 | 93.71 | 153,350 | Fail |
| forward-v5 | Deterministic direction tie-breaker | **93.18** | **92.19** | **97.13** | **91.33** | **91.38** | **126,015** | **Pass** |

The final mechanism is deliberately small. When a greenfield brief provides no brand evidence, `scripts/direction_seed.py` hashes the brand and primary task into six vetted tie-breaker axes. Product evidence, accessibility, and task architecture still take precedence. This gives independent runs controlled variation without loading a larger design manual.

## Limitations

- One generation per case is not enough to estimate variance.
- Reviewers were separate model sessions, not professional human designers.
- Generator and reviewers used the same model family.
- No competitor condition ran in this forward suite, so it proves threshold acceptance, not market leadership.
- These five cases are now evaluation data and must not be reused as unseen evidence for the next release.
- A score above the gate means materially reduced slop under this harness, not a guarantee that every future interface is slop-free.

## Reproduce

```bash
python evals/run_tournament.py \
  --run-dir benchmark-runs/anti-slop-forward-v5 \
  --cases-file evals/anti-slop-forward-v5-cases.yaml \
  --conditions frontend-craft

python evals/evaluate_tournament.py \
  --run-dir benchmark-runs/anti-slop-forward-v5

python evals/run_anti_slop_review.py \
  --run-dir benchmark-runs/anti-slop-forward-v5 \
  --reviewers 3

python evals/aggregate_anti_slop.py \
  --run-dir benchmark-runs/anti-slop-forward-v5
```

Raw run artifacts are excluded from the repository. The cases, rubric, schemas, runners, source hashes, and this durable report remain versionable.
