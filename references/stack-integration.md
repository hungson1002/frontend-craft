# Stack integration

Use when implementation must fit an existing framework, component system, or repository.

## Inspect first

Identify:

- framework and rendering model;
- routing and data-loading conventions;
- styling system and token source;
- existing primitives and component library;
- icon, font, animation, form, and validation dependencies;
- test, lint, build, and visual-preview commands;
- client/server boundaries and accessibility helpers.

Prefer the established path unless it prevents the requested behavior or has a demonstrated defect. Do not add a second styling system, state library, icon family, or animation package for convenience.

## Component boundaries

Extract a component when it has a stable responsibility, repeats meaningfully, owns state or behavior, or improves testing. Do not fragment one-off markup into wrapper components merely to appear modular.

Keep data, interaction, and presentation boundaries legible. Pass semantic values and states rather than long lists of incidental styling flags. Reuse primitives for behavior and accessibility; allow composition for content and layout.

## CSS and utility systems

- Reuse tokens before adding local magic numbers.
- Keep responsive and state variants near the rule they affect.
- Avoid large utility strings duplicated across siblings; extract only when the shared concept is real.
- Use cascade layers, modules, scoped styles, or project conventions rather than escalating specificity.
- Do not solve layout defects with global overflow suppression.

## React and similar component frameworks

- Keep state local until sharing is required.
- Derive values instead of synchronizing redundant state.
- Isolate client-only animation and browser APIs at narrow boundaries.
- Clean up effects, observers, timers, and subscriptions.
- Preserve server rendering and progressive enhancement where the project relies on them.
- Avoid memoization without measured or structurally obvious benefit.

## Plain HTML, CSS, and JavaScript

Use semantic HTML as the component model. Organize CSS by tokens, layout, components, states, and responsive changes. Keep JavaScript focused on behavior and state; do not use it to repair layout that CSS can express. Ensure the static document remains understandable before enhancement.

## Dependency decision

Add a dependency only when all are true:

1. The requested experience genuinely needs the capability.
2. The repository does not already provide it.
3. A small native implementation would be less reliable or maintainable.
4. Bundle, licensing, security, and framework costs are acceptable.
5. The user has authorized the scope when the addition is material.

## Stack acceptance check

- Does the change look native to the repository?
- Does it reuse accessible primitives and tokens?
- Are client boundaries, state, and effects no broader than necessary?
- Does the existing lint, test, typecheck, and build path still pass?
- Did the implementation avoid a parallel design or dependency system?

