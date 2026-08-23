# Foundations

Use when establishing or correcting typography, color, spacing, hierarchy, and reusable visual tokens.

## Build roles, not a bag of values

Define a small set of roles that explain why a value exists. Extend only when a real component cannot fit.

```text
Typography: display, heading, body, label, annotation, numeric
Color: canvas, surface, text, muted, border, accent, status, focus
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

Set line height from purpose: tight for short display text, moderate for controls, generous for prose. Constrain prose measure by reading comfort rather than container convenience. Test Vietnamese and other diacritic-heavy content before tightening line boxes.

Do not rely on font weight alone for hierarchy. Combine size, spacing, placement, color, and measure. Avoid ultra-light text where rasterization or contrast weakens it.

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

Radii express material character and grouping. Avoid giving every object the same large radius. Controls, cards, media, and overlays may need distinct roles, but the family should remain coherent.

Use borders when boundaries matter, shadows when elevation matters, and background shifts when grouping matters. Combining all three on every container creates visual noise. Nested cards often indicate that spacing and headings should carry the hierarchy instead.

## Foundation acceptance check

- Can each token be explained by a role?
- Does the hierarchy survive grayscale and motion removal?
- Are text measures and line breaks stable at intermediate widths?
- Does accent scarcity preserve meaning?
- Do repeated relationships feel consistent without becoming monotonous?
- Are component states part of the same visual system?

