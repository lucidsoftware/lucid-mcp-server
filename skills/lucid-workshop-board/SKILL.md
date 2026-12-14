---
name: lucid-workshop-board
description: 'Create or adapt structured Lucid workshop boards, retrospectives, SWOT analyses, agendas, and collaborative exercises with editable sections. Use for facilitating a session or preparing a board to fill in, rather than tracking project work or generating a flat set of ideas.'
---

# Workshop and structured boards

Read `lucid://skills/readme` and `lucid://skills/board-layout` with `get_mcp_resource`. Consider matching corporate/user templates before building, as the README directs. Inspect an existing board before adapting it; preserve participant contributions and unrelated sections.

## Map the session to sections

Use the stated goal, topic, audience, duration, and requested method. Choose a coherent structure when enough is known; ask only if the board type or topic is indeterminate. For example, a retrospective can separate observations, discussion themes, and actions; a SWOT uses its four named categories. Follow a requested method rather than adding every possible activity.

Use a short title and instructions for each real frame. Distinguish facilitation prompts, illustrative examples, and actual participant input. For a board intended to be filled in, provide clear places to contribute without inventing completed responses or decisions.

## Choose supported tools

Discover and load `basecanvasediting`, `shapelibrary`, and any required specialized APIs. Build or adapt native content through RunScript; do not depend on internal TextToBoard or EditBoard calls. Use the board-layout resource for measured frame sizing, floating-title clearance, containment, and editing existing items.

If the requested exercise needs native interactive sorting or positioning of predefined cards, check `visualactivities`. For requested dot voting, check `voting`; preparing a board alone is not an instruction to start a voting session. For ongoing task tracking or dated plans, use the project-planning workflow and its native generators for that part of the board.

## Verify and deliver

Check section order, instructions, item membership, and space for the intended activity. Validate changed items and visually inspect a substantial layout. Return the board link and a brief description of the session structure, identifying any samples or unresolved facilitation details. Do not claim a live session was run when only its canvas was prepared.
