---
name: lucid-create-flowchart
description: 'Create or edit Lucid flowcharts and process maps, including ownership swimlanes, inserting steps, and reorganizing branches. Use when the requested view shows process steps and decisions; use editable Grid Layout for suitable new containers and preserve existing layout ownership.'
user-invocable: true
metadata:
    version: 1.0
    author: 'Lucid Software'
---

# Create Flowchart

Create an editable Lucid flowchart faithful to the user's source process.

## Load MCP guidance

Use `get_mcp_resource` to read `lucid://skills/readme`, then `lucid://skills/diagram-layout-flowchart` and its linked `lucid://skills/diagram-layout` resource before building. Follow those resources for flow planning, shape semantics, placement, decision labels, routing, and verification. Load current Script API documentation as directed there.

## Existing flows and ownership lanes

Read the target document, resolve the page, and inspect the affected items and connectors before editing. Record the step/decision graph and actor ownership. Insert a step by creating and verifying the replacement path before removing the old direct connection; preserve unrelated branches and annotations.

For ownership lanes, read `lucid://skills/diagram-layout-swimlane` and load `swimlanes`. Lanes represent actors; stages represent process order. Default new supported flowchart containers and swimlanes to Grid Layout; users do not need to request it by name. For these and existing grids, read `lucid://skills/assisted-layout` and load `assistedlayout`. Keep the grid enabled, place items by cells and returned subsection IDs, and reread after insertions. Use measured freeform placement for source-faithful spatial layouts or unsupported containers. Preserve an existing freeform layout during a local edit; when reorganizing the whole flow, prefer a grid where it fits. For Standard Import, follow the specification: container-level `assistedLayout: true` with page-level `use_assisted_layout: false`, or page-level `use_assisted_layout: true` for a flowchart without containers.

## Creation conventions

- Draw only steps, decisions, and outcomes supported by the source. State inferred steps as assumptions. If a branch's destination is unknown, end it at a terminator labeled with what is known.
- Use the Flowchart shape library. Use specialized shapes only when the process calls for them, such as data input/output, manual operations, predefined subprocesses, documents, databases, or delays.
- Show parallel work as branches that rejoin at an explicit join step; these are not decision exits and need no branch labels.
- Prefer one page. Use off-page links only when the flow is too large to read on one page or multiple pages are requested.
- Avoid emoji in labels; Lucid can render them as black boxes.
- Name the document after the process, for example, "Flowchart: Employee Onboarding".

Unless the user specifies colors, use these fills consistently:

| Meaning                   | Fill      |
| ------------------------- | --------- |
| Start / end               | `#D1E7DD` |
| Process step              | `#DCE8F7` |
| Decision                  | `#FFF3CD` |
| Exception or failure path | `#F8D7DA` |

Explain colors and non-obvious shapes with small matching samples in a container titled "Legend", clear of the flow. Use consistent font sizes and centered labels. Include labeled line samples when line styles carry meaning.

## Build and deliver

Follow the loaded MCP guidance to validate and repair the created diagram. Report unresolved issues; if document classification blocks access, stop and share the link.

Return a brief summary of the flow, assumptions or unresolved source gaps, and the edit link.
