# Foundations

Use when establishing or correcting typography, color, spacing, hierarchy, and reusable visual tokens.

## Build roles, not a bag of values

Define only the roles the surface uses, and make each value explain why it exists. Extend only when a real component cannot fit.

```text
Typography: display, heading, body, label, annotation, numeric
Color: canvas, surface, text, muted, accent, status, focus; boundary only when needed
Space: inline, control, group, section, frame
Shape: control, container, overlay, pill
Depth: flat, raised, overlay
Motion: feedback, transition, entrance
```

Avoid dozens of near-identical tokens created before components reveal a need.

## Typography

Choose type by role and product character:

- **Display:** identity and major editorial moments; may be expressive.
- **Heading:** navigation through information; prioritize hierarchy and wrapping.
- **Body:** sustained reading and explanation; prioritize rhythm and language coverage.
- **Label:** controls and compact UI; prioritize clarity at small sizes.
- **Numeric:** tables, metrics, prices, and time; consider tabular figures.

Use family contrast only when roles benefit from it. One excellent family with width, weight, and optical-size variation can outperform an arbitrary serif/sans pairing.

When typography carries brand identity, choose and ship it deliberately. Reuse an existing project face first; otherwise use a suitable local or web font when the environment and scope permit, with a tested fallback. A default system stack is a usability choice, not evidence of a distinctive art direction.

Set line height from purpose: tight for short display text, moderate for controls, generous for prose. Constrain prose measure by reading comfort rather than container convenience. Test Vietnamese and other diacritic-heavy content before tightening line boxes.

Do not rely on font weight alone for hierarchy. Combine size, spacing, placement, color, and measure. Avoid ultra-light text where rasterization or contrast weakens it.

### Functional type floor

Do not style navigation or controls like annotations. Persistent header brands, navigation links, and primary actions must remain readable during ordinary scanning, not only when the viewer leans in or zooms. Start near `1rem` for the brand and `0.875rem` for navigation and header actions; on narrow screens, keep the optical size and collapse or disclose the navigation rather than shrinking it. Treat these as starting floors, not a substitute for rendered judgment.

Monospace faces, uppercase text, wide tracking, low contrast, and thin weights appear smaller than their CSS value. Compensate with size, weight, contrast, or less tracking. Reserve sub-`0.75rem` text for nonessential annotations, never for routes, actions, form labels, prices, status needed for a decision, or the only explanation of an icon. Check header hierarchy at 100% and 200% zoom before release.

## Color

Start from semantic relationships:

- canvas and surface separation;
- strong and quiet text;
- default, hover, active, disabled, and focus states;
- informational, positive, caution, and destructive status;
- accent use for action versus decoration.

Tint neutrals toward the brand or material environment when appropriate, but preserve readable contrast. Saturated backgrounds usually require purpose-built foreground colors; gray text that works on white may fail badly on color.

Do not use accent color everywhere. Its scarcity creates meaning. Status colors must not become the brand palette, and meaning must not rely on color alone.

Support dark mode as its own material system. Rebalance surface contrast, borders, shadows, imagery, and saturation rather than inverting light tokens mechanically.

## Spacing and rhythm

Use a base rhythm flexible enough for optical adjustment. The goal is repeated relationships, not mathematical purity.

- Tight spacing binds icon and label, label and field, or title and metadata.
- Group spacing separates related controls or content units.
- Section spacing marks a change in topic or task.
- Frame spacing establishes the relationship between content and viewport.

When everything uses the same gap, hierarchy disappears. Large blank space is useful only when it creates focus or pace; it should not push necessary actions beyond reach without reason.

## Containers and alignment

Choose container behavior from content:

- prose needs controlled measure;
- forms need comfortable scanning and error placement;
- dashboards need flexible regions and minimum usable widths;
- immersive brand work may use full-bleed media with aligned content rails.

Maintain a small number of alignment anchors across the page. Intentional overlap or asymmetry still needs underlying relationships.

## Shape, borders, and elevation

A visible corner-radius role is required on every delivered frontend. Apply it to at least one major container and to recurring controls where the chosen material permits. Establish a small family such as control, container, overlay, and pill: it should be obvious that corners were designed, without rounding every object identically. A sharp edge is still allowed when it expresses a specific material, data grid, or editorial rule, but it must not become the unexamined default for the whole surface.

Outline borders are optional. Use them when boundaries or states matter, shadows when elevation matters, and background shifts when grouping matters. Let spacing, alignment, shape, and typography carry most of the hierarchy. Combining border, shadow, and background contrast on every container creates visual noise, while nested framed cards often indicate that the structure should be simplified.

## Foundation acceptance check

- Can each token be explained by a role?
- Does the hierarchy survive grayscale and motion removal?
- Are header navigation and actions readable without relying on hover, zoom, or unusually close viewing?
- Are text measures and line breaks stable at intermediate widths?
- Does accent scarcity preserve meaning?
- Is the required radius family visible, coherent, and appropriate to the material rather than uniformly sharp or uniformly pill-shaped?
- Do repeated relationships feel consistent without becoming monotonous?
- Are component states part of the same visual system?
