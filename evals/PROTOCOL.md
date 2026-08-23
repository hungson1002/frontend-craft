# Benchmark protocol

Use this protocol to compare Frontend Craft with another skill or with an unskilled model baseline.

## Isolation

For every condition:

1. Use the same model, reasoning level, tool availability, and exact prompt.
2. Start a fresh ephemeral context.
3. Give the context a separate workspace containing only the common starter files.
4. Enable only the skill being tested. For baseline, remove all frontend-design skills from the model-visible catalog.
5. Prevent access to sibling workspaces and previous outputs.
6. Do not add corrective feedback to only one condition.

Record the model, reasoning level, skill version or commit, prompt hash, starter hash, timestamps, and generated file hashes.

Verify model-visible isolation before generation. A config override can disable a discovered skill but does not necessarily discover an arbitrary external folder. Prefer a condition-local `.agents/skills/<name>` copy or a documented extra skill root, then inspect the rendered prompt or skill list. Record which unrelated capabilities remained visible.

## Repetition

Run each case at least three times per condition because generation is stochastic. Randomize condition order. Do not select a favorite sample; score every completed sample and report mean, median, dispersion, and failure rate.

## Immutable outputs

Copy completed artifacts to a read-only evaluation area. Do not repair outputs before scoring. If a task fails to run, preserve the failure and apply the rubric cap.

## Automated gates

Run the same checks for every sample:

- requested build, lint, typecheck, and tests;
- `scripts/audit_frontend.py` on standalone or rendered HTML;
- browser viewport probe at 320, 390, 768, 1024, and 1440 CSS pixels;
- primary interaction, invalid input, loading, error, success, keyboard, and reduced-motion paths;
- output size, generation tokens, elapsed time, dependencies added, and external asset calls.
- whether the generation session exited normally, failed, or was interrupted after repeated non-product QA work.

Store raw findings. Automated checks inform scoring but do not replace human review.

Generation conditions should use existing validation paths rather than build benchmark infrastructure inside their delivery workspace. Repeated screenshot, profile, or browser-plumbing retries count against execution efficiency even when the artifact itself is valid. The neutral evaluator owns cross-condition browser automation.

## Blind review

Assign random identifiers unrelated to condition or run order. Reviewers must not see skill names, generation logs, token usage, or source directory names until scoring is locked.

Use at least three reviewers for claims of superiority. Score independently with `rubric.yaml`, then discuss only large disagreements. Keep both original and reconciled scores.

Review rendered behavior before source code. Test the primary task, stress content, and all required viewports. Judge fit to the prompt rather than personal preference.

## Reporting

Report:

- per-case and overall mean score;
- median, standard deviation, and hard-failure rate;
- automated error counts;
- human category scores;
- generation and context cost;
- known test limitations;
- exact competitor versions.

Call Frontend Craft better only for the tested suite, model, and versions. A market-level claim requires repeated wins across multiple models, surface types, and independent reviewers.
