# Music login pilot

Date: 2026-08-22

## Purpose

This pilot checked whether the benchmark can isolate Frontend Craft from three installed frontend skills and an unskilled baseline. It is one run of one prompt with one reviewer, so it cannot establish broad or market-level superiority.

## Fixed setup

- Prompt: self-contained responsive login page for the Vietnamese music service SÓNG.
- Model: `gpt-5.6-sol`, medium reasoning.
- Runtime: Codex CLI `0.146.0`, fresh ephemeral context per condition.
- Conditions: Frontend Craft, design-taste-frontend, frontend-design, ui-ux-pro-max, and no-design-skill baseline.
- Isolation: one condition-local `.agents/skills/<name>` copy, competing global frontend skills disabled, separate workspaces, identical prompt and starter instructions.
- Output: one frozen `index.html` per condition with no external asset requests.
- Automated QA: static audit; browser widths 320, 390, 768, 1024, and 1440; invalid and valid submission; password toggle; forgot-password path; reduced motion; desktop and mobile captures.
- Review: random A–E identifiers; the 95-point quality score was locked before opening the answer key. The 5-point efficiency rule was also fixed before unblinding.

## Results

| Rank | Condition | Blind quality /95 | Efficiency /5 | Total /100 |
|---:|---|---:|---:|---:|
| 1 | frontend-design | 89.0 | 4.0 | 93.0 |
| 2 | frontend-craft | 90.2 | 2.0 | 92.2 |
| 3 | baseline | 86.0 | 5.0 | 91.0 |
| 4 | design-taste-frontend | 89.0 | 1.0 | 90.0 |
| 5 | ui-ux-pro-max | 84.0 | 3.0 | 87.0 |

Frontend Craft produced the highest locked blind quality score. It did not win the total because its generation session spent 63,851 tokens while repeatedly constructing and troubleshooting browser QA. Frontend-design delivered nearly the same reviewed quality with 42,895 tokens.

## Automated findings

- All five outputs had zero static errors and zero static warnings.
- All five avoided document-level horizontal overflow at every required width.
- All five exposed email, password, remember, forgot-password, and submit controls at every width.
- Invalid submission and password visibility toggle worked in all five.
- The baseline did not disable its submit control during simulated loading and retained five running animations in the reduced-motion probe.
- The design-taste-frontend generation session was interrupted only after the artifact was complete because its screenshot check repeatedly raced the output file; the frozen artifact remained valid.

## Change prompted by the pilot

Frontend Craft `0.1.1` adds a compact execution contract:

- batch discovery and validation;
- use existing preview/browser paths;
- do not build ad hoc browser or CDP infrastructure during ordinary page delivery;
- retry an environmental QA mechanism once, then switch once or report the limitation;
- default to a bounded post-write validation pass and rerun only affected checks.

This directly targets the measured efficiency loss while preserving the craft floor and neutral external benchmark QA.

## Same-prompt verification of 0.1.1

Frontend Craft was rerun once with the same model, reasoning level, prompt, and isolation after the compact execution contract was added. This was a targeted verification, not a new blind tournament entry.

- Token use fell from 63,851 to 45,665: 18,186 fewer tokens, a 28.5% reduction.
- The session exited normally after one implementation, one browser-driven correction for a real mobile overflow, and a bounded screenshot retry.
- The neutral harness found zero static errors or warnings, zero horizontal overflow at all five required widths, all core controls reachable, valid inline errors, a working password toggle, loading and success feedback, a working forgot-password path, and zero active animations under reduced motion.
- Desktop and mobile visual inspection retained the record-led art direction and clear task hierarchy.

The verification supports the efficiency change but does not retroactively alter the locked pilot score or prove the same gain on other surface types.

## Limitations and next step

This pilot has no repetition, dispersion estimate, independent human panel, multiple models, or non-auth surface types. The next credible step is three repetitions across at least landing, dashboard, checkout, editorial, dense-data, and localization-stress cases with three blind reviewers. Report mean, median, standard deviation, failure rate, and token cost before making comparative claims.
