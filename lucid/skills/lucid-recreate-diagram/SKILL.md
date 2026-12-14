---
name: lucid-recreate-diagram
description: 'Recreate a diagram, sketch, screenshot, or structured-board image as editable Lucid shapes and connectors. Use for image-to-diagram reconstruction, not simply embedding an image or creating a new design from a topic.'
---

# Recreate a diagram from an image

Read `lucid://skills/readme` with `get_mcp_resource`. Inspect the actual source image using the host's image-viewing capability or the available Lucid image tools. An image attached to the conversation is a valid source even if scripts cannot access it. If the source is unavailable or unreadable, ask for it; do not infer its contents from its filename.

## Inventory before construction

Record every visible shape, label, section, table, and connector. Distinguish connected diagrams from boards organized only by cards and frames; do not invent edges for a board. Capture relative positions, proportions, alignments, gaps, line routes, endpoints, colors, and text wrapping. Identify illegible labels as unresolved rather than guessing.

Discover APIs with `lucid_get_script_catalog`; load `basecanvasediting`, `shapelibrary`, and relevant native APIs with the target document ID. Prefer native ERD, UML, BPMN, or swimlane structures when they match the source. Search specialty libraries before approximating a shape. Read `lucid://skills/diagram-layout` for measurement and canvas mechanics; source geometry takes precedence over generic spacing defaults.

## Build editable content

- Reproduce the source's structure and appearance unless the user requests redesign. Preserve intentional asymmetry and unequal spacing. Do not substitute an embedded raster for editable content.
- If the source image is already on the canvas, preserve it and build alongside it in clear space unless the user explicitly asks to replace it.
- Place an initial anchor, then build source-relative groups with measured placement. Include text before measuring; icon labels may sit outside the icon, while source boxes may need internal text areas.
- Validate each meaningful group before extending it. If text changes the footprint, reflow dependent items while preserving source-relative gaps.
- Create connectors only after their shapes stabilize. Match direction, endpoint face, arrowheads, slope, curvature, and labels. Do not replace a diagonal source line with an automatic elbow for convenience.

## Fidelity audit

Read back the complete item inventory and compare it to the source. For connected diagrams, audit each edge separately: exact source and destination, direction, branch label, endpoint style, route, and any intended junction. For boards, check section order and membership without imposing connector requirements.

Run scoped canvas validation and inspect a PNG against the source. Geometry validation alone does not establish fidelity. Repair unintended omissions, label changes, overlaps, and route differences. Return the editable document link and any unresolved text or unsupported visual details.
