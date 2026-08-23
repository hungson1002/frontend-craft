# Tournament methodology

This benchmark measures frontend-agent guidance under controlled generation conditions. It does not treat screenshot similarity, a single reviewer, or a single prompt as sufficient evidence.

## Why this shape

- [Design2Code](https://arxiv.org/abs/2403.03163) combines automatic visual measurements, human judgment, and fine-grained layout and element analysis. This suite similarly keeps rendered review and deterministic checks separate.
- [WebGen-Bench](https://arxiv.org/abs/2505.03733) evaluates diverse website instructions with human-filtered functional cases and execution-based checking. Each case here therefore declares task evidence and is exercised in a browser.
- [DesignBench](https://arxiv.org/abs/2506.06251) spans topics, frameworks, and generation, editing, and repair. This smaller local suite spans brand, product, data, commerce, documentation, accessibility-critical, and redesign surfaces.
- [Web2Code](https://arxiv.org/abs/2406.20098) reinforces that frontend evaluation needs both structural understanding and generated implementation quality; neither source-only linting nor visual taste alone is enough.

## Locked evaluation layers

1. **Execution and task evidence (25%)**: artifact creation, load success, requested content and controls, static semantics, console health, external-resource policy, and responsive overflow.
2. **Blind rendered quality (65%)**: three independent reviewers score context fit, task clarity, visual system, responsive composition, accessibility and states, interaction, and implementation. Reviewers see randomized labels, rendered mobile and desktop captures, and the case brief; they do not see skill names, logs, tokens, or the answer key.
3. **Efficiency (10%)**: total context token use, elapsed time, abnormal exits, and unrequested QA infrastructure. Efficiency is rank-normalized within each case so one naturally larger surface does not dominate the result. Cached-adjusted tokens are reported as a secondary runtime-cost measure, not used for the primary rank because cache hits depend on run order and environment.

The public headline score is `0.25 * execution + 0.65 * blind_quality + 0.10 * efficiency`. Raw dimensions, pairwise win rate, Elo, failure rate, median, dispersion, and tokens are reported beside it. The weights are fixed before generation.

## Tournament schedule

Use successive halving instead of paying for three repetitions of every weak condition:

1. Run one fresh-context sample for every condition across the full suite.
2. Keep all raw samples. Eliminate only conditions clearly behind on both quality and task success.
3. Add two repetitions for finalists on the most discriminative cases and report confidence intervals.
4. Change Frontend Craft only from repeated failure patterns, version it, then rerun the affected held-out cases. Never replace the original artifact.

This schedule preserves broad coverage and spends repeat tokens where rank uncertainty is highest.

## Claim boundary

“Top” means top among the named skill versions, model, prompts, and runtime tested here. A market-wide claim needs multiple model families, a larger independently maintained prompt set, independent human judges, and periodic reruns as competitors change.
