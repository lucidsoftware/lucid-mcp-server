---
name: lucid-organize-items
description: 'Group, cluster, categorize, sort, theme, or affinity-map existing Lucid notes, feedback, and canvas items into labeled sections. Use when the source items already exist, rather than when the user wants new ideas.'
---

# Organize existing items

Read `lucid://skills/readme` and `lucid://skills/board-layout` with `get_mcp_resource`. Discover and load the current canvas and native structure APIs before editing.

## Resolve the source and grouping

Use supplied item IDs or an explicitly identified page/region. If "these" cannot be resolved by inspecting the document, ask for the intended scope. Use the whole page only when that is clearly requested.

Inspect every source item's text, appearance, footprint, containment, and locks. Use semantic themes for requests such as "organize this feedback"; use the requested property for color, owner, or status sorts. Ask only when competing criteria would materially change the result. Decide clusters and their source ID lists before moving content. Keep ambiguous items in a clearly named unresolved group rather than forcing a false theme.

## Preserve the source

- Honor an explicit move, copy, or in-place instruction. Otherwise copy items into new labeled frames and leave originals available; say that copies were created.
- Preserve substantive text and appearance. Grouping is not permission to summarize away qualifications, delete duplicates, or invent contributions.
- Keep a source-to-result ID map and verify every intended source is represented. Default to one group per item; deliberate multi-group copies should be explained.
- Keep connected structures together when moving them. For grid-owned items, use `assistedlayout` and its resource; for dynamic tables, use `dynamicmatrix`. Generic copying or coordinate movement may lose the intended native behavior.

Size frames from the measured cluster contents before laying out the frame region, following the board-layout resource. Use short, meaningful group titles and avoid extra nested frames unless requested or useful. Validate containment and text fit, inspect the resulting membership and counts, and return the link with the grouping rationale and any ambiguous classifications.
