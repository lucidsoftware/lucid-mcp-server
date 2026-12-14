---
name: lucid-living-documents
description: Keep Lucid diagrams synchronized with associated source resources such as code files, small repositories, or Confluence pages. Use when asked to refresh a diagram from its source, reconcile source changes since its last update, track source versions on the canvas, or set up recurring synchronization.
---

# Lucid Living Documents

Maintain an editable diagram as a versioned view of an external resource. Read the source, compare its previous and current versions, update the existing diagram with `lucid_run_script`, and record the successfully synchronized version visibly on the canvas.

## Establish the association and baseline

Read the target diagram's canvas content, including sticky notes, text, links, and relevant pages. Look for its source resource, covered scope, recorded source version, and last synchronization time. Reuse an existing provenance note rather than adding a duplicate each run. For multiple resources, track each source and its covered portion separately.

Resolve the source to a durable identity: repository URL plus branch and file/directory paths, or a Confluence page URL/ID, for example. A whole repository is suitable only when it is small enough to inspect reliably; preserve the diagram's established scope for larger repositories. If no association exists, use a source explicitly identified by the user or the current conversation. Otherwise ask which resource the diagram represents before editing it. Resolve conflicting associations or ambiguous scope before choosing a source.

Prefer an explicit source revision in the canvas: a Git commit SHA, Confluence version number, or dated snapshot. A source revision and the time the diagram was synchronized are separate facts.

If no revision is recorded, use a recorded synchronization date to locate the historical source version. When that is missing, call `lucid_get_document_metadata` and use `created` and `lastModified` as clues to when the diagram may have represented the source. These are diagram timestamps, not proof of source synchronization: an unrelated canvas edit can change `lastModified`. Check source history and whether the candidate version matches the diagram; label the resulting baseline as inferred and explain the evidence. Do not silently treat the newest commit before a diagram timestamp as a known baseline.

If a historical version cannot be recovered reliably, state that a historical diff is unavailable. Compare the current diagram directly with the current source to establish a fresh baseline when the scope and correspondence are clear. Ask for the missing version or clarification when uncertainty would change what gets edited or removed. Never invent a historical diff.

## Compare source versions

Use available repository tools or source connectors to read both the baseline and current source, including enough surrounding context to understand the changes. Resolve the current revision at the start of the comparison and keep edits tied to that snapshot.

- For Git, compare the recorded commit with the resolved current commit within the associated paths, accounting for renames and deletions. If using a dirty working tree, identify it as an uncommitted snapshot with an observation time; do not claim that its contents equal HEAD.
- For Confluence, retrieve the recorded page version and the current version through available history APIs. A page's update timestamp alone does not reveal its changes.
- For unversioned resources, use accessible dated snapshots or saved history. If only current content is available, use the explicit fresh-baseline fallback above.

Map relevant additions, removals, renames, and behavior or relationship changes to diagram items. Check the existing diagram as well as the source diff: it may contain manual edits or already reflect some changes. Preserve unrelated annotations and layout choices. An element without an obvious source counterpart is not automatically obsolete. If the source cannot be read, report the missing access and leave the synchronization record unchanged.

## Update and verify

Read `lucid://skills/readme`, discover scripting APIs with `lucid_get_script_catalog`, and load their documentation before invoking `lucid_run_script`. Use the documented APIs and current item IDs to edit the existing document in place. Apply source-backed changes to shapes, labels, connectors, and groups while preserving unaffected content, styling, and layout. Use available diagram-specific skills when their notation guidance is needed.

Read back the affected canvas and verify the intended changes, relationships, and preserved annotations. Inspect an exported PNG when layout changed. If the source advanced during the update, retain the actual processed revision and report that a newer revision remains; never label the diagram with an unread revision.

Only after successful verification, update or create a readable canvas provenance note with the source link/identity, scope, processed source revision (or snapshot date), and actual synchronization datetime with timezone. For example:

> This diagram was created by referencing <resource URL>, scope <paths or section>. Synchronized to <source revision or dated snapshot>. Last synchronized: <ISO 8601 datetime>. Baseline: <explicit revision, inferred revision and evidence, or fresh comparison>.

Adapt the wording to the existing note. For an unchanged source, avoid rewriting diagram elements; optionally record a separate last-checked time. If a newer revision has no diagram-relevant changes, advance the provenance after verifying that conclusion. Read back the note too. On partial failure, keep the last successfully synchronized revision and report completed and pending changes; do not mark an incomplete diagram current.

Deliver the diagram link, compared revisions, concise changes, and any unresolved or inferred details.

## Offer recurring updates

After the immediate work, optionally offer periodic polling if it is not already configured and the user has not declined it. Check available scheduling state for this diagram/source pair before proposing another job. An inability to inspect schedules is not evidence that none exists.

Prefer an available harness-native scheduler, such as Claude or Codex scheduled tasks. Otherwise offer the platform's scheduler, such as cron, launchd, or Windows Task Scheduler, only where a runnable agent workflow with the needed source and Lucid access is available. Discover the actual supported mechanism; do not invent scheduling APIs or assume that a timer alone can run an authenticated agent.

Before creating a recurring job, obtain the user's choice of cadence/timezone and authorization for recurring diagram edits, unless already provided. Configure only the agreed scope. Each run should read the current canvas provenance, resolve the source's current revision, apply this comparison/update workflow, and advance the record only after verification. Include the diagram ID, source identity and scope, and how failures or ambiguities reach the user; avoid overlapping runs. Do not embed credentials in task text or scheduler commands.

Report a schedule as configured only after the scheduler confirms it, including its identifier and cadence. If scheduling is unavailable, explain the missing capability and offer a manual rerun; the completed diagram update does not depend on scheduling.
