---
name: brainstorming
description: >-
    Set up a collaborative board for a team brainstorming session, with editable prompts,
    room for ideas, and optional grouping or prioritization tools. Use when preparing
    a collaborative brainstorm or adding a brainstorming exercise to an existing board.
    Not for ideation in chat alone, standalone organization of existing notes, or retrospectives.
---

# Prepare a team brainstorming board

Prepare space for the team to contribute. The AI client handles ideation; this skill
covers board structure and collaboration tools. Leave contribution areas open unless
asked to seed ideas, and distinguish any AI suggestions from participant input.

## Shape the session

Use the supplied topic, outcome, participants, and time budget. Ask for the topic or
outcome if neither is clear; otherwise use editable prompts for missing details.
For an existing board, read the relevant page first, preserve its contributions and
structure, and add the exercise in an open area rather than a new document.
For new documents, default to Lucidchart. Choose a different product only when the user requests it.

Honor a requested method or layout. Otherwise, choose the stages the session needs:

1. **Orient:** topic or challenge, relevant context, and short instructions.
2. **Contribute:** editable stickies or prompts, one idea per note, with room to grow.
3. **Group:** space to cluster ideas and label themes. Leave themes open unless the
   user supplied categories.
4. **Choose and follow through:** when prioritization is requested, state the criterion
   and leave space for selected ideas and next steps.

Use frames or containers to distinguish stages. A contribution-only exercise need
not include grouping, voting, or an action log. Label suggested timeboxes and leave
unknown owners, dates, and outcomes as prompts.

## Choose tools for the exercise

Load only the APIs needed for the chosen interaction, following their documentation.

| Need                      | Tool choice                                                                                                                               |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Author new ideas          | Editable stickies and frames; `shapebanks` for reusable sticky or sticker palettes.                                                       |
| Branch ideas              | `mindmaps` when the method calls for a mind map.                                                                                          |
| Group themes              | Frames for simple clusters; `dynamicmatrix` for managed grouping. Preserve original notes when moving supplied ideas.                     |
| Sort or score known items | `visualactivities` for predefined cards and categories or axes. This supplements open ideation; it does not collect newly authored ideas. |
| Dot voting                | `voting`, distinct from Visual Activities. `startSession` starts live voting immediately; there is no draft state.                        |
| Prepare a timebox         | A configured timer control through `quicktools`. Placing the control does not start a live timer.                                         |
| Sketch                    | `freehand` when requested.                                                                                                                |

Board preparation does not mean running the session. Leave voting unstarted and new
Visual Activities unpublished unless asked to launch them; provide facilitator
instructions instead. Preserve ongoing sessions and responses. Participants cast
their own votes; AI rankings or shared card positions are not participant results.

## Check readiness and hand off

- Keep prompts distinct from answers, remove template sample answers, and leave
  contribution areas editable and spacious.
- Verify native tool state as well as canvas layout. For Visual Activities, check
  member roles and containment after resizing; canvas validation alone does not
  establish activity membership. For live voting, verify the actual eligible items.
- Return the board link and a short session flow, identifying anything the facilitator
  still needs to supply or start. Distinguish prepared tools from live sessions.
