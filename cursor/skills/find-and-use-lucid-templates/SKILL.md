---
name: find-and-use-lucid-templates
description: >-
    A guide for creating new documents. How and when to use template documents to ensure new documents
    align with company standards, user preferences, best practices, and stable formatting.
    Load this skill before creating any documentation in Lucid.
---

# Find and use my Lucid templates

Templates hold the layout steady and preserve the team's standards, so the board looks finished even when the request is short.

## 1. Decide if a document should use a template

- For a diagram whose structure comes from its content (architecture, infrastructure, code, process steps, an ERD, etc), check **company** and **user** templates for keywords matching the diagram type. Choose among matches using Step 3. If none fits, design the document from scratch.
- If the user explicitly specifies the output layout or sections, follow that structure unless they also ask to use a template. "Three columns: what we know, what we don't, next steps" defines the output. Headings in supplied source material alone do not necessarily define the output; handle those in Step 3.
- If the user has declined templates for this work, build without one and do not suggest them again.
- If the user points at an ordinary document to copy, or has their own format in memory, a skill or a file, follow that source instead of substituting a library template. To copy an ordinary document from the user's own account, pass its ID as `template_id` to `lucid_create_document_from_template`.
- Otherwise, search through all template types.

## 2. Search once

Call `lucid_search_templates` with the named template or board/diagram type as the keyword, for example "PRD", "retrospective", "sprint planning" or "account architecture". If no relevant result comes back, try one synonym, then stop.

Normally omit `template_types` to search all three types. For content-driven diagrams, use `["corporate", "user"]`, unless the user explicitly requests a system template. Honor explicit restrictions to a particular type. `limit` is per type; start with the default.

Judge relevance using returned titles, descriptions and metadata. Use `fetch` to inspect candidate sections when needed, sizing the document first and fetching only relevant pages or regions. Do not invent sections, product or approval status from a title. A failed search is not evidence that no templates exist; report the limitation.

## 3. Choose template with user

For discovery-only requests, report relevant names, types, brief descriptions and returned links when available, then stop.

For creation, exclude templates that do not fit the content, product or explicit constraints. Among suitable matches, prefer:

1. Company (`corporate`) templates.
2. Templates the user created or that were shared with them (`user`).
3. Lucid's own (`system`) templates.

Then if:

- Several fit equally after these preferences: ask once. Show relevant options, each with its name and a few words on its structure, plus "or no template".
- One company or user template clearly matches: use it without further confirmation.
- Only a system template matches and the request is short or its content maps naturally to the template's sections: use it.
- A result template might be useful, but isn't an exact match to the user's request: ask once.
- Nothing matches: build without a template. If the user requires a particular template that cannot be found or accessed, explain and ask how they want to proceed.

Do not ask for routine confirmation of a clear match. Resolve missing source content, ambiguous identity or unknown product before creating. Wait when a choice is needed; do not build both alternatives or create a speculative document while waiting.

## 4. Create and fill

- Call `lucid_create_document_from_template` with the selected result's `documentId` as `template_id`, a descriptive `title`, and its `product` (`lucidchart` or `lucidspark`). If product metadata is missing, try `lucid_get_document_metadata`; use the user's explicit product direction if available, otherwise ask.
- Fetch the new document's pages, sections and current item IDs. Edit only the new document, not the source template.
- Use `lucid_get_script_catalog`, then `lucid_load_script_documentation` for available editing APIs with the new document ID. Apply edits through `lucid_run_script` using the same ID. Creating from a template copies it; filling it requires these edits.
- Put the user's content into matching sections. With little content, add short editable prompts or labeled suggestions, not invented project facts, owners, dates, metrics or lorem ipsum. If they requested an unfilled template copy, leave it unfilled.
- For a filled document, replace or delete sample answers, example names and example sticky notes. Preserve useful headings, instructions, legends and required company sections. Remove sections only when they clearly do not apply; leave prompts for missing information in required sections.
- Keep the template's layout, colors and shapes, adjusting space for the user's content. Do not force source relationships into the template's example topology.
- Re-fetch to check content and leftover examples. Run `skills.basecanvasediting.validateCanvas(...)` through `lucid_run_script`, scoped to changed items, and fix unintended issues. Fix and recheck in the same document. Report unavailable editing or verification and any unfinished work.

## 5. Tell the user

In one or two lines, name the template and its main sections, include the new document's edit link, and mention missing input or unfinished work. Offer to switch templates or use a fresh layout; create another document only if requested.
