---
name: map-user-flow
description: >-
    Create or update an editable Lucid user flow from product descriptions,
    requirements, research, or screenshots. Use for onboarding journeys,
    screen-to-screen navigation, and paths through a product, including decisions,
    errors, and recovery. Not for designing a standalone screen or tracing code execution.
---

# Map a user flow

Show how a person reaches a goal, including the choices and system responses
that change their path. Use Lucidchart for a new flow unless the user chooses otherwise.

## Ground and model the journey

- Establish the goal, entries, end states, and scope from the supplied sources.
  Preserve screen names and important UI labels; distinguish documented behavior,
  proposals, and unknowns with compact notes.
- Model the main path, alternative entries, decisions, and outcomes. Distinguish
  screens or states from actions. Label decision exits and include requested or
  source-supported errors, drop-offs, and recovery without inventing exceptions.
- Merge routes only at equivalent states, preserving role, access, or platform
  differences that affect later steps. Give recovery an explicit return target;
  mark unspecified behavior as unknown.

Use connected steps or screens for task flows, stages and touchpoints for broader
journeys, and swimlanes when handoffs are central. Split large journeys into a
linked overview and detailed subflows.

## Compose and build

Follow `lucid://skills/diagram-layout-flowchart` and its linked layout guidance.

Make the main path visually dominant, with short node labels and subordinate
explanatory notes. Keep peer shapes and spacing consistent; shorten or relocate
detail before reducing font sizes. Use screenshots or screen mockups where UI
details clarify the path, keeping the flow editable.

## Verify and deliver

Trace the supplied scenarios from entry to outcome, checking decision exits,
recovery targets, and meaningful route differences.

Inspect the rendered page and its details: can a reader follow the main journey,
trace branches, and read essential labels at the same scale? Revise cramped or
sprawling layouts even when canvas validators pass.

Return the edit link and remaining assumptions or evidence gaps.
