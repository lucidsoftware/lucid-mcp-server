---
name: lucid-style-audit
description: Audit Lucid diagrams or folders against a reference document or user-described style. Report violations in chat or a new audit document without changing sources. Use for style or theme compliance audits, not appearance lookups or restyling requests.
---

# Lucid Style Audit

Require an explicit target scope and a reference document or written style rules; ask for either if missing. Never default to all documents. Inspect sources read-only; write only to a new audit document created for this run.

## Inspect

Read `lucid://skills/readme`, discover script APIs with `lucid_get_script_catalog`, and load their documentation before using `lucid_run_script`.

Derive the standard from the reference, respecting user-limited checks. For a document reference, use `lucid_copy_document_style` to establish its visual profile, then verify compliance through theme and item-level inspection; profile summaries alone cannot prove compliance. Inspect every scoped page and relevant shape, connector, and text area. Use documented collection schemas and discovered IDs with `basecanvasediting.read()` / `inspect()`; expand groups and generated content. Compare fills, borders, connector styles, page backgrounds, and text fonts/colors, including mixed-text ranges.

For themed references, read `themes.getCurrentTheme()` on the reference and every target. Compare active theme identity, the entire live palette (including unused roles), and `themes.getBlockStyles(ids)` assignments plus actual item styling. Distinguish a different theme, palette customization, and local overrides: identical visible colors or theme IDs alone cannot prove compliance. Resolve inherited values from live roles/defaults; explicit overrides take precedence. Fill-only rules do not require theme membership.

Check font family on every relevant text area: inspect `text.getItemTextStyle()` ranges and available item-level defaults/presets before using page/document defaults. An omitted `fontFamily` does not rule out a local font override. Record expected/observed families with item IDs; unresolved inheritance is font unknown, never a typography pass. Record affected substrings and surrounding styles for partial-text defects. When an explicit item font differs from the reference’s published fallback, report both evidence sources. If the reference’s effective font is unresolved, label this a suspected mismatch and explain why; keep confirmed, suspected, and unknown font results separate in totals.

Check backgrounds separately on every scoped page, including later pages: navigate to it, then read `themes.getCanvasColor()` or its explicit page background. Compare against the applicable reference page; do not infer background from shape fills, the first page, or report-table fills.

Keep compact evidence: source edit URL, page/item IDs, expected/observed properties, completed checks, findings, and unknowns. Deduplicate findings by document/page/item-or-range/property; count distinct property violations separately from affected items. Never mark unresolved checks passing.

## Report

Use concise linked chat for small audits. Always create a new Lucid audit document for a folder audit, even with few documents. Also create one when requested, for ten or more targets, or when findings become too large for chat. Include passing results even when there are no violations.

For large audits, create the report before inspecting target canvases. Inspect up to three modest documents or one dense document, save findings and completed/pending coverage, then read back before continuing. Do not hold all findings until the end.

Use a native `dynamicmatrix` with custom rows and columns: Document, Result, Style findings; one row per target. Cells contain canvas blocks, not cell text: create one value block per cell (linked title, status badge, findings text) and place it with `moveItemToCell(generatorId, blockId, {rowId, columnId})` using returned IDs. Use `reorderRows()` for failures, unknowns, then passes. Verify `read(generatorId).cells[].blockIds` membership; blocks merely aligned over a table are insufficient. Native text tables are a fallback if dynamic matrices are unavailable; use native hyperlinks in Document cells and red/green/amber fills in Result cells with the same labels and ordering. Table grid borders are allowed; do not add outlined title blocks.

Fit value blocks to their column widths; adjust columns/rows with `setColumnWidth()` / `setRowHeight()` and use `resetLayout()` to arrange cell contents. Above the table, use one concise summary sticky per issue type present (such as fonts, colors, or themes), showing violation and affected-document counts. Keep detailed page/item evidence in the table. For a clean audit, use one positive summary sticky.

Document titles must be native hyperlinks to returned source edit URLs: blue, underlined, regular text with transparent fill and no border. Use `text.setLinkOnText()`. Use editable red Fail, green Pass, or amber Unknown/Partial badges. Findings identify affected pages/items and expected versus observed values. Optional examples must accurately illustrate recorded findings.

Calculate per-document totals from the deduplicated findings, then sum them for the audit; never estimate from row counts or memory. Reconcile each target’s status and totals against its source evidence and findings, retaining unknowns separately. Save scope, reference/rules, coverage, and these totals in the report. Read back saved content, links, table membership, and summary counts. Validate with layout-relevant checks such as `blockOverlap` and `textOverflow`; unconnected report blocks are intentional. Export a PNG and inspect readability. Correct report errors without touching sources.

Deliver the saved report link or the small audit's source links, with totals and limitations. Confirm sources were unchanged. A proposed report is not a saved deliverable. When defects are found, end by offering to fix them in a separate follow-up; do not perform those fixes during this skill invocation.
