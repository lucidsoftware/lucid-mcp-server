---
name: lucid-entity-relationship-diagram
description: 'Create, read, explain, and edit Lucid entity relationship diagrams from schemas or database descriptions, including fields, keys, cardinalities, and exact field-to-field relationships.'
---

# Entity relationship diagrams (ERDs)

Read `lucid://skills/readme` and `lucid://skills/diagram-layout-erd` with `get_mcp_resource`; the ERD resource also requires `lucid://skills/diagram-layout`. Check `lucid_get_script_catalog` and load the available `erds` and `basecanvasediting` APIs with the target document ID before scripting.

## Model and edit

- Read the supplied schema or domain description. Distinguish a conceptual model from a relational implementation; do not invent keys, types, or multiplicities absent from the source. Surface consequential uncertainty.
- Reuse the requested document. Inspect native entities, fields, keys, relationships, and their actual IDs before editing. Preserve existing styles and unrelated schema content.
- Use native entities and indexed fields through `erds`. Populate names and fields before layout because their contents determine table sizes.
- Record each relationship's source field, destination field, and cardinality. Use documented row-pinned connections and endpoint styles; whole-table arrows are not a substitute for exact foreign-key relationships.
- After adding, removing, or reordering fields, reread indices and relationships, then repair affected field connections and layout. Do not reuse stale row numbers.
- Follow the ERD layout resource for clustering, content-first sizing, high-degree entities, spacing, and routing.

## Verify and explain

Check field/key completeness and every relationship against the source. Validate affected entities and connectors, then inspect a PNG when needed to verify row alignment and readability. In understanding-only requests, explain the model without editing it. Return the document link and consequential assumptions or unresolved schema details.
