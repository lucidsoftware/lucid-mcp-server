---
name: lucid-project-planning
description: 'Create or update Lucid project plans, roadmaps, sprint/backlog boards, and work trackers using native timelines, dynamic tables, and task cards. Use for scheduling or tracking work; workshop agendas and ideation boards use their own workflows.'
---

# Project planning

Read `lucid://skills/readme` and `lucid://skills/board-layout` with `get_mcp_resource`. Inspect any existing board and reuse its relevant cards and generator before considering a new one. Resolve the goal from the request and source; ask only for missing details that change the plan's meaning.

## Choose the native structure

- For date-driven work, milestones, and roadmaps, use a timeline. Discover and load `timelines` and `lucidcards`.
- For status, sprint, backlog, or assignment-driven work, use a dynamic table. Discover and load `dynamicmatrix` and `lucidcards`.
- When both matter, follow the team's stated working cadence or create complementary views if requested. Do not replace a requested native planning structure with static rectangles and loose sticky notes.

Load `basecanvasediting` for surrounding board content. Create or edit the generator through its specialized API; internal TextToBoard/EditBoard tools are not prerequisites. Use the returned generator ID and reread its settings and field mappings.

## Populate from real work

Reuse source cards where possible. Create native cards from supplied work items, mapping dates, status, owners, estimates, and tracks/categories through the documented APIs. Add cards as generator members rather than placing them visually over the structure. Inspect scheduled dates and cell membership after binding.

Keep unknown dates, ownership, and estimates explicit. Proposed schedules can use stated assumptions; do not present invented commitments as agreed. If the user requests a blank template, leave it ready to fill. If they request a starter example, label sample tasks and distribute them across the relevant periods/categories.

Integration-backed card fields may be readable without being writable. Respect the current API's limits and do not promise to import, edit, or synchronize Jira/ADO data through unavailable tools. Never substitute generic cards for existing real work silently. Do not delete blank existing cards merely because an internal generator sometimes creates placeholders.

## Verify and hand off

Confirm each work item appears in the intended period or category, date ordering is valid, and any displayed capacity uses actual available estimates and supported settings. Validate the generator and surrounding frames and inspect the layout when needed. Return the plan link, assumptions and missing scheduling data, and a concise explanation of how the team can update the native structure.
