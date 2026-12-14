---
name: lucid-diagram-fishbone
description: 'Create or edit editable Lucid fishbone, Ishikawa, and cause-and-effect diagrams for exploring contributing factors and sub-causes of a problem.'
---

# Fishbone diagrams

Read `lucid://skills/readme` and `lucid://skills/diagram-layout` with `get_mcp_resource`. Discover and load `basecanvasediting`, `shapelibrary`, and `lines` as needed. This workflow uses ordinary editable shapes and lines; no fishbone-specific API is required.

Identify the effect and cause categories from the user's material. When asked to brainstorm causes, label them as hypotheses rather than established root causes. Keep each category's factor label, sub-causes, side, rib endpoints, and color together in one working record.

## Construct the skeleton

- Default to the effect/head on the right and one uninterrupted horizontal spine extending left. Adapt all geometry consistently if another orientation is requested.
- Use text-bearing shapes for the head, factors, and sub-causes. Add text and measure before final placement; use consistent sub-cause widths that fit the longest phrase.
- Split factors above and below the spine. Align top/bottom pairs at the same horizontal center, with their ribs meeting the spine at the same X coordinate. Space paired columns from the width of the sub-causes, not just the smaller factor labels.
- Connect each factor to the spine, not directly to the head. All ribs slope toward the head at the same angle, about 20–40 degrees from vertical. Top ribs leave the bottom of the factor; bottom ribs leave its top. Set both endpoint styles to `None` on ribs and spine.
- Raw coordinate endpoints are appropriate for this skeleton. Do not distort the ribs merely to attach them to blocks, and do not run automatic elbow routing over the finished skeleton.

## Place sub-causes beside their own rib

Use one concise text-bearing block per sub-cause and distribute those blocks along their category's rib. For a head-right diagram, place each block entirely left of its rib with at least 16 pixels of clearance. Interpolate the rib's X at the block's top and bottom; subtract the block width and gap from the smaller X. This keeps the entire block clear of a sloping rib.

Leave at least 24 pixels between sub-causes vertically. If a label needs more width, widen the peer set and recalculate column spacing and rib-relative placement. Do not fix overflow by shifting isolated labels into another category's space. Use restrained matching accents for a factor and its sub-causes.

## Verify

Check the category-to-rib-to-sub-cause mapping, uniform tilt, aligned pairs, uninterrupted spine, readable labels, and absence of arrowheads. Validate changed items for overlap, text fit, and contrast, then inspect a PNG. Intentional coordinate endpoints may be reported as disconnected; preserve their geometry rather than treating those warnings as process-flow defects. Return the link and distinguish supplied causes from proposed hypotheses.
