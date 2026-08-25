# Interaction and motion

Use for feedback, transitions, animation, gestures, and state changes.

## Give motion a job

Motion should provide at least one of these:

- **Feedback:** confirm input, success, failure, or selection.
- **Continuity:** show where an element came from or went.
- **Hierarchy:** stage attention in a deliberate order.
- **Spatial explanation:** reveal layers, navigation depth, or relationship.
- **Character:** express brand temperament without obstructing the task.

If an animation has no job, remove it.

## Choreograph before animating

When motion is part of a landing page, campaign, or portfolio's perceived quality, describe one short sequence before implementation: what the visitor first sees, what changes with scroll or interaction, what remains anchored, and where the sequence settles. Distinguish entrance, continuous progress, and state transition; do not reduce the plan to every section fading upward.

Reuse the project's motion library when it can express the sequence cleanly. Otherwise prefer native CSS and browser APIs for simple motion. Add a new dependency only when the requested choreography cannot be implemented clearly with the existing stack and the added cost is justified.

## Timing and easing

Keep direct manipulation and control feedback fast. Use longer timing only when distance, narrative, or spatial change justifies it. Elements that move together should share timing logic; related sequences may stagger subtly by hierarchy rather than by DOM order.

Use easing that fits the material:

- quick deceleration for elements entering or responding;
- acceleration for elements leaving;
- balanced easing for state interpolation;
- springs only when physical character helps and settling does not delay use.

Avoid elastic or bouncing motion on routine product controls. Avoid `transition: all`; declare properties so layout and color changes are predictable.

## Performance

Prefer `transform` and `opacity` for frequent animation. Animate layout properties only when the effect requires them and the affected scope is controlled. Pause loops and observers when offscreen. Clean up timers, listeners, animation frames, and scroll triggers.

Do not hide useful content until JavaScript executes. Entrance animation should enhance an already meaningful static state.

## Interaction states

Interactive elements need visible default, hover where applicable, focus-visible, active, disabled, loading, and selected states. These states should communicate the same component identity rather than becoming unrelated color swaps.

Hover cannot carry essential information on touch devices. Tooltips must be reachable by focus, dismissible, and nonessential to task completion.

## Scroll behavior

Use scroll animation when progression through content is part of the idea. Drive a continuous sequence from scroll progress rather than stacking many unrelated observers when the scene needs continuity. Keep reading and navigation possible when the user scrolls quickly, reverses direction, jumps to anchors, resizes, or disables motion. Avoid trapping the page in long pinned sequences unless the user explicitly requested an immersive experience and the content warrants it.

## Reduced motion

Honor `prefers-reduced-motion: reduce` by removing large translation, parallax, zoom, rotation, auto-playing spatial motion, and rapid loops. Preserve feedback with immediate state changes, opacity, color, or short nonspatial transitions when appropriate.

Reduced motion is not merely setting duration to nearly zero when that causes every delayed animation to fire or leaves elements hidden. Define a stable end state.

## Interaction acceptance check

- Does every motion communicate something?
- Can the task complete before and after animation?
- Are keyboard and touch behaviors equivalent to pointer behavior?
- Are focus and loading states visible?
- Does resize or interrupted interaction leave a valid state?
- Is reduced motion a designed alternative rather than a blanket patch?
