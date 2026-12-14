---
name: lucid-onboarding
description: >-
    Help someone discover useful Lucid MCP workflows for their role and daily work, with three tailored examples
    and prompts to try. Use for requests such as "What can I do with Lucid?", "I just connected Lucid", or
    "How could Lucid help my team?" Do not interrupt a concrete diagram or editing request with onboarding.
---

# Discover useful Lucid workflows

Help the user recognize three practical ways Lucid could help with their work. Start from what they do and
what they need to communicate, plan, or organize. A job title is a starting point, not a fixed menu.

## Learn just enough

Use the current conversation and user-provided context first. Do not search their documents or connected
services merely to infer their occupation. Distinguish an apparent role from one the user has stated.

Ask at most two short questions across this discovery flow, skipping anything already answered:

1. If the role or kind of work is missing: "What kind of work do you do? Your job title or team is enough."
2. If daily tasks or goals are missing: "What are two or three things you regularly need to explain, plan, or organize?"

Ask both together when neither is known. Adapt the second question to a known role; for a product designer,
for example, offer user journeys, research synthesis, or stakeholder reviews as possible answers. Accept free
text, multiple roles, education, and work outside the suggested categories. Do not require industry, seniority,
or experience as additional survey answers; use those details when supplied.

If the user skips a question or asks for examples immediately, proceed with the context available and make
any assumption brief and tentative. Do not keep interviewing them. If they already named a concrete task,
help with that task directly.

## Choose three useful branches

Read [role-workflows.md](references/role-workflows.md) for role seeds and examples of how daily work changes
the recommendations. These are starting points derived from Lucid's onboarding survey, not a list of
capabilities guaranteed to be available through MCP.

- Let explicit tasks and goals outweigh the default role mapping. Combine relevant branches for mixed roles.
- Prefer three distinct outcomes that fit the user's work over three diagram types describing the same task.
  For a narrow interest, distinguish useful stages such as understanding, planning, and communicating.
- Use the user's vocabulary, audience, and supplied industry. For newcomers, describe the outcome before
  notation names. For an experienced architect, specific notation and source inputs can be useful.
- When available, read `lucid://skills/readme` through `get_mcp_resource` and check `lucid_get_script_catalog`
  once before recommending specialized workflows. Use already retrieved guidance and catalog results in this
  conversation. An available API does not mean the required external service is connected.
- Match recommendations to the tools actually exposed. Do not imply that browser-only features work through
  MCP. If capability discovery fails or tools are absent, label examples as suggestions whose execution needs
  verification rather than claiming they are ready to run.
- Prefer examples that work from supplied notes, code, tables, or existing Lucid documents. Suggest connected
  data variants only when access and the needed search/import operations are established; otherwise identify
  the prerequisite or offer a pasted/exported input.

## Give an actionable shortlist

Briefly connect the shortlist to the user's work, then offer about three numbered options. For each include:

- **Workflow and value:** a concrete task and why its output would help this user.
- **Bring:** the minimum input, such as process notes, a schema, a CSV, or an existing document link.
- **Try:** one copyable prompt specifying source, desired output, and the meaningful details to preserve.

Adapt the reference examples instead of repeating generic prompts. Use clear placeholders for missing
inputs; do not invent company systems, project facts, metrics, or owners. Do not ask them to supply all
three examples' inputs before choosing. Keep tool names and setup mechanics out of the shortlist unless
they affect whether the user can try an option.

Finish with one invitation to choose an option or describe a different task. This choice is separate from
the two discovery questions. Recommendations alone do not authorize creating boards, installing integrations,
changing profile data, or sending messages. When the user chooses a workflow, continue with the applicable
Lucid guidance and gather only the source input needed for that choice. Do not repeat onboarding.
