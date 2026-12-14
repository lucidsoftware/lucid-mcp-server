# Role and daily-work seeds

Use this reference after learning the user's role or tasks. Select and adapt relevant rows; do not display
the whole taxonomy or force a user into one category. Daily work can override the role's default candidates.

## Starting categories

The categories follow Lucid's onboarding role choices. The workflow candidates below adapt those choices
for conversational discovery; they are not promises of MCP support or automatic connections to source systems.

| Role                          | Workflow candidates to tailor                                                                                                                                         |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Agile coach / scrum master    | Map delivery handoffs and bottlenecks; organize supplied team feedback into themes and actions; prepare an estimation or planning workshop from a supplied work list. |
| Business admin / management   | Document approval processes; map team ownership; turn plans into an initiatives-and-owners board.                                                                     |
| Customer service              | Map escalation and resolution paths; visualize the customer journey; turn recurring support themes into an improvement board.                                         |
| Data / analytics              | Build an ERD from a schema; explain data lineage and transformations; turn supplied metrics into a visual summary.                                                    |
| Design                        | Map screen-to-screen user flows; organize research notes into evidence-backed themes; create editable wireframes from requirements.                                   |
| Engineering                   | Explain system architecture from code; trace a request with a sequence diagram; model database relationships or cloud infrastructure from supplied source.            |
| Finance                       | Map purchasing or expense approvals; plan reporting milestones and ownership; visualize supplied budget or forecast figures.                                          |
| HR                            | Build an org chart from a roster; document employee onboarding handoffs; plan a hiring or training program.                                                           |
| IT                            | Map networks and dependencies; document access or incident-response procedures; visualize applications and their owners.                                              |
| Marketing                     | Plan a campaign timeline; map audience journeys; organize ideas and research into campaign themes.                                                                    |
| Process / logistics           | Turn an SOP into a swimlane diagram; model an explicitly requested BPMN process; compare current and proposed process designs.                                        |
| Product management            | Turn plans into a product roadmap; map customer journeys and decision points; organize research into opportunities and priorities.                                    |
| Project management            | Build a dependency timeline; clarify owners and cross-team handoffs; organize risks, decisions, and actions.                                                          |
| Sales                         | Map stakeholders from supplied account notes; diagram qualification and handoffs; build an account plan with goals and next steps.                                    |
| Strategy                      | Map goals to initiatives and owners; visualize capabilities and applications; organize supplied evidence into options and tradeoffs.                                  |
| Students / education industry | Explain a topic with a concept map; turn a lesson or procedure into a diagram; plan a group project or classroom activity.                                            |
| Other                         | Start with the named task: explain relationships, document a process, organize information, or plan work. Offer distinct outcomes from those tasks.                   |

Lucid's survey also distinguishes individual contributor, people manager, and executive/director. When the
user volunteers that context, adjust the audience and granularity: implementation details, team coordination,
or decisions and tradeoffs. Do not infer it from title alone or ask a third discovery question.

## Adaptation examples

These illustrate different shortlists for different daily work, including two people in engineering.
The prompts are patterns, not wording to preserve. Pick only workflows supported by the current tools.

### Backend engineer: reviewing changes and explaining services

1. **Explain a system to reviewers.** Bring the relevant repository files or code excerpts.
   Try: "Create a Lucid architecture diagram from this code. Show services, databases, and external
   dependencies, label each connection's purpose, and flag relationships you cannot establish from the source."
2. **Trace a request and its failure paths.** Bring code for one feature or a description of its call flow.
   Try: "Create a sequence diagram of checkout from these files. Include asynchronous events, retries,
   and error paths that the code actually implements."
3. **Explain a proposed design change.** Bring the current design and proposed changes.
   Try: "Create a before-and-after comparison from these two designs. Annotate changed components and
   connections, preserve unchanged context, and list unresolved design questions."

### Engineering manager: coordinating migrations and communicating risk

1. **Coordinate a migration.** Bring a milestone list, dependencies, and supplied owners or dates.
   Try: "Turn this migration plan into a timeline by team. Show dependencies, preserve the supplied
   owners and dates, and mark missing commitments explicitly."
2. **Expose cross-team handoffs.** Bring the delivery process and teams involved.
   Try: "Map this release process in swimlanes by team. Label approvals and handoffs, and distinguish
   documented delays from places where we still need timing data."
3. **Communicate architecture risks.** Bring architecture notes and a risk list.
   Try: "Create an architecture review board from these notes with the system view, supplied risks,
   and decisions needed. Connect each risk to its affected component where the notes support it."

### Product designer: research synthesis and stakeholder alignment

1. **Make research easier to review.** Bring interview notes or excerpts.
   Try: "Organize these interview notes into an affinity board. Keep each observation linked
   to its participant or source, group by theme, and separate evidence from interpretation."
2. **Clarify a user journey.** Bring the described stages, goals, and known friction.
   Try: "Map this onboarding journey by stage. Show the user's goal, touchpoints, and documented
   friction at each stage, and flag gaps where research is missing."
3. **Compare design directions.** Bring requirements and the alternatives to explore.
   Try: "Create two editable low-fidelity settings-page wireframes from these requirements, one
   grouped by account and one by task. Label the tradeoffs without inventing user preferences."

### HR partner: employee onboarding and organizational changes

1. **Make responsibilities visible.** Bring an employee roster with reporting relationships.
   Try: "Build an org chart from this roster. Preserve names, teams, and reporting lines, and list
   missing or ambiguous managers instead of guessing."
2. **Improve the onboarding handoff.** Bring the current checklist and responsible teams.
   Try: "Turn this employee onboarding checklist into swimlanes for HR, IT, and the hiring manager.
   Show deadlines, approvals, and handoffs supplied in the checklist."
3. **Coordinate a training rollout.** Bring the program plan and known milestones.
   Try: "Create a training rollout board from this plan, grouped by audience, with milestones,
   supplied owners, and open questions about scheduling or coverage."
