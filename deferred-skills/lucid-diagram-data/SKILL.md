---
name: lucid-diagram-data
description: >-
    Create and maintain data-driven Lucid diagrams. Use when the user asks to show status, ownership,
    progress, or other facts on a diagram, even without naming a source or asking for dynamic behavior.
    Sources may include local files, prose reports, tables, or existing document data. Also use for
    conditional highlights, badges, progress graphics, live totals, and diagrams whose grouping or
    appearance should follow data, containment, or relationships. Covers collections, shape-data links,
    conditional formatting, and formulas. Excludes cloud or enterprise-architecture resource data,
    Jira or other synced card integrations, and org charts built from people data;
    these have their own features.
license: MIT
metadata:
    author: Lucid Software
    version: 1.0
---

# Data-driven Lucid diagrams

## Start with the available sources

Before asking the user for data, inspect the conversation, the target document's data, and the current workspace. An empty diagram data panel or a prompt without an attachment is not enough to conclude that the data is missing.

When file tools are available, list or glob the current workspace, then read likely sources. Use content search to narrow a large workspace to the entities or subject of the request. Reports and notes can supply facts just as spreadsheets can; a source need not be named in the prompt. Keep discovery within the task workspace. Ask for data only after these checks find no usable source, or ask a targeted question when sources conflict.

## Goal

Turn the user's data into a Lucid document collection, then make the diagram read from it. Record shapes link to their rows; smart tables render rows from a collection binding. Styling comes from conditional formatting rules, and derived numbers come from formulas. The work is done when changing an existing row updates its displayed values and data-dependent styling without hand edits.

## Why this skill exists

The obvious approach reads the data, types the values into shape text, and colors each shape by hand. The result looks right once and goes stale with the first update. Nothing ties a shape to its data, so updates mean redrawing or restyling, and typed totals stop adding up. Lucid can keep data, links, rules, and formulas live.

This skill covers which Lucid features fit a request and how they work together. The Script API documentation covers how to call them; follow it for methods, parameters, IDs, and valid values.

## Hard constraints

- **Store the data in a collection.** Values that exist only as shape text can't drive rules, formulas, or refreshes.
- **Link every shape that represents a record to its row.** An unlinked shape can't be styled from data and won't follow updates.
- **Style data-dependent appearance with conditional formatting rules, not hand-set fills, borders, or icons.** Hand styling isn't re-evaluated when values change, so it silently becomes wrong.
- **Compute totals, counts, and other derived values with formulas, not typed numbers.** A typed total is out of date as soon as one row changes.
- **Edit the user's document in place when they give one.** Don't create a new document unless they ask. A replacement loses their layout, styling, comments, and links.
- **Use only values from the source.** Don't invent rows, fill gaps with plausible values, or "fix" spellings. If a source label doesn't match a shape label exactly, match them carefully and report the mismatch.

## Inputs

| Input               | Required? | Notes                                                                                                                                                                                                                                  |
| ------------------- | --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Source data         | Yes       | A file, report, pasted table, existing document data, or facts described in the prompt. Look for relevant sources already available before asking the user to supply them. Don't make up a sample.                                     |
| Target document     | No        | If an ID or URL is given, enrich that document. If not, create a document only when the user asked for a new diagram.                                                                                                                  |
| Display intent      | No        | Which values to emphasize, which thresholds matter, how to group. Infer these from column names and the user's wording, and state the inference. Ask only when a threshold or grouping can't be inferred and would change the meaning. |
| Refresh expectation | No        | If the user says the data will change, design for updates to existing rows and explain the update path when you deliver.                                                                                                               |

## Workflow

### Step 1: Read all of the source data and the target document

Complete the source-discovery checks above, then inspect the target document's current shapes and data collections.

Read the relevant source in full before building anything. For tabular data, note the column that uniquely identifies a row and which columns hold numbers or dates. For prose reports or notes, extract only supported facts into records, preserving names and distinguishing current facts from plans, targets, and uncertain statements. Fetch the target document and list the shapes that represent those records. When multiple shapes could match a record, leave those shapes unlinked and ask a targeted clarification before assigning data to them. Preserve clear existing matches while resolving ambiguity; do not rename shapes to make an assumed mapping look certain.

### Step 2: Map the request onto Lucid features

Choose features from what the user needs to see. The table names the Script API and the methods to look up in its docs.

| The user wants…                                                     | Lucid feature                                               | Where to look                                                                             |
| ------------------------------------------------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| The rows available to the document                                  | Data collection                                             | `data.createInMemoryDataSource`, `data.listCollections`, `data.getCollection`             |
| One card per row, grouped by one field (stage, status, owner)       | Smart container bound to the collection                     | `smartcontainers.createFromData`, `setItemDisplayFields`, `sortItems`, `setFilterFormula` |
| Cards grouped across two fields                                     | Dynamic table/matrix                                        | `dynamicmatrix.create`                                                                    |
| Rows shown as a grid of cells                                       | Smart table                                                 | `smarttables.create`, `smarttables.createFromData`                                        |
| Existing shapes that each stand for a record                        | Data links from shapes to rows                              | `data.linkBlock`, `data.getLinkedBlocks`                                                  |
| Color, border, or preset style by a field value                     | Conditional formatting rule on a shape-data field           | `conditionalformatting.createRule`, `addElseIf`, `addElse`, `listShapeStyles`             |
| A comparison between two fields of the same row (actual vs. target) | Rule with a `formula` condition                             | `conditionalformatting.createRule`, `formulas.getSyntaxReference`                         |
| A percentage or progress shown on the shape                         | Rule with a `dynamicShape` style (progress bar, pie, gauge) | `conditionalformatting.listDynamicShapeTypes`                                             |
| A field's value on the shape                                        | Rule with a `textBadge` style, or a card display field      | `conditionalformatting.listBadgePositions`, `smartcontainers.setItemDisplayFields`        |
| A status icon or hover note                                         | Rule with an `icon` style or `tooltip`                      | `conditionalformatting.listIcons`                                                         |
| Totals, counts, or averages                                         | Formulas in shape data or live text tokens                  | `formulas.searchFunctions`, `formulas.addShapeDataField`, `specialtext.insertToken`       |
| A value stored on a shape, page, or group for formulas to reference | Shape-data field                                            | `formulas.addShapeDataField`, `formulas.listShapeDataFields`                              |

State your assumptions about thresholds and groupings in a sentence or two, then go on.

### Step 3: Plan how the features fit together

The features build on each other, so plan them in this order:

1. **Collection first.** Everything else reads from it. Choose a stable unique key so later updates land on the same rows, and give numeric and date columns real types so rules and formulas compare them as numbers and dates.
2. **Then the view.** Use a data-bound generator, link existing record shapes to rows, or bind a smart table to the collection. Record shapes carry their row's fields as shape data; smart tables resolve records through their cells instead of creating a separately linked shape for every row. Leave non-record shapes (start/end, decisions, titles) unlinked.
3. **Then rules.** Conditional formatting conditions read those shape-data fields, so rules only work after the shapes are linked; `conditionalformatting.listShapeDataFields` shows which fields rules can use. Use one rule per concern (status color, threshold flag, progress graphic), and scope rules to the record shapes when other shapes share the page.
4. **Then formulas.** Totals and labels aggregate over the linked shapes or the generator's contents, so they come last.

Choose an aggregation's membership from the interaction the user expects. Smart-container groups expose their members through `CONTENTS()`; geometric containment uses `CONTAINED()`; `CHILDREN()` follows structural parent-child relationships. Read the relevant function documentation before choosing. Dereference a field on those members before aggregating it:

| Membership in the formula's context | Example numeric total     |
| ----------------------------------- | ------------------------- |
| Smart-container group members       | `SUM(CONTENTS()."Cost")`  |
| Geometrically contained shapes      | `SUM(CONTAINED()."Cost")` |
| Structural children                 | `SUM(CHILDREN()."Cost")`  |

Replace `Cost` with the actual numeric field name. A formula on a separate summary shape needs an explicit reference to the container it summarizes, passed as the membership function's argument. Evaluate it in that shape's context before saving it, and compare the result with the source total; a valid expression returning zero can still be reading the wrong set of items.

Updates to existing rows flow through to the view's supported grouping, styling, and totals. Data-bound generators and tables also reflect membership changes according to their filters and limits. Ordinary linked shapes need explicit reconciliation when records are added or removed: create and link the intended new record shapes, and unlink or remove obsolete representations as appropriate for the user's diagram. Removing a data row alone does not remove its linked shapes.

### Step 4: Load the API documentation and build

Call `lucid_get_script_catalog`. Then call `lucid_load_script_documentation` for every API you planned in Step 3, passing the target `document_id`. Use the docs and their discovery methods for signatures, field names, operators, styles, and icons. Don't guess them; a wrong field name or operator either throws or creates a rule that never matches.

Build the layers in the Step 3 order with `lucid_run_script`. Keep each call small, and return IDs and counts that later calls need.

For formulas, call `formulas.getSyntaxReference()` and `formulas.getFunction(name)` for the functions you intend to use. A current-item field uses `@"Field Name"`; qualified references use `THIS."Field Name"` or `PARENT."Field Name"`. After a dot, write the quoted field name directly, without `@`. The syntax reference may still show outdated forms such as `THIS.@"Field Name"` or `CHILDREN.@"Cost"`; use the qualified syntax above and the aggregation examples in Step 3. Check syntax with `formulas.validate(formula)`, then check the result with `formulas.evaluate(formula, contextItemId)` before applying it across the diagram.

For ordinary field comparisons, prefer the conditional-formatting API's field conditions and discovered operators; use formula conditions when the logic needs expressions. Batch independent discovery or verification reads and return only the fields needed for the next decision.

### Step 5: Verify

Use the APIs' read methods to check the result. Fix every failure and check again before you deliver.

- **Record shapes:** use `data.getLinkedBlocks` and `data.getBlockLinks` to verify that each intended record representation links to the correct row and that non-record shapes have no unintended links. Allow intentional representations of the same record in multiple views; flag missing or accidental duplicates.
- **Smart tables:** use `smarttables.read` and `smarttables.getRows` to verify the collection binding, visible fields, and displayed records against the source, accounting for filters, sorting, and row limits. Do not require a separately linked shape for each table row.
- **Rules:** pick at least one row that should match each rule and one that shouldn't. Confirm with `conditionalformatting.getRulesForItem` and `getEffectiveFormattingForItem` that the formatting applies only where it should. A rule that matches everything or nothing usually means the wrong field name, a text-versus-number mismatch, or the wrong operator.
- **Formulas:** with `formulas.evaluate` or `evaluateForItems`, each total or count equals the same figure computed from the source rows.
- **No hand styling:** no record shape shows a data state through formatting set directly on it.
- **Layout:** export with `lucid_export_document_as_PNG` and look at the image. Check that badges, icons, and progress graphics don't cover labels or neighboring shapes, that no shapes or lines overlap, that no text is clipped, and that spacing and alignment are consistent. Generated containers and tables should fit their contents. In an existing diagram, the original layout should be intact. Fix any problems with `lucid_run_script`, then export again.

### Step 6: Deliver

Include:

1. **Summary:** what was built, how many rows were linked, and each rule in plain words (for example, "red when Status = Down").
2. **Assumptions:** inferred thresholds, groupings, types, or label matches.
3. **Link:** the document edit URL.
4. **Update path:** identify the collection and explain updates by key with `data.updateItems`, `addItems`, and `removeItems`. Existing-row edits update linked values, rules, and formulas. Data-bound generators and tables manage displayed membership within their configured filters and limits. For ordinary linked shapes, added records also need shapes created and linked, and removed records need their old representations explicitly unlinked or removed. Preserve the existing architecture when a missing row only means missing data.
5. **Gaps:** source rows with no matching shape, shapes with no row, or anything you couldn't represent.

## Example

**Input:** "Here's `tickets.csv` (id, title, priority, status, age_days, target_days). Make a board grouped by status. Highlight anything older than its target, and show priority on each card."

**Output:** A "Tickets" collection keyed by `id`, with the day columns typed as numbers. A smart container bound to the collection, grouped by `status`, with `priority` shown on each card. A rule with a formula condition comparing `age_days` to `target_days` that highlights late cards. A title with a live count of open tickets.

**What changed and why:** The threshold is a per-row comparison, so it's a formula condition, not a fixed number. Priority was already a field, so it's shown as a card field, not typed into the title. When an updated CSV moves a ticket to Done, updating that one row regroups the card and updates the count. Its highlight remains while `age_days` exceeds `target_days`.

## Common pitfalls

- **Text-only data:** values typed into shape labels with no collection behind them. Create the collection, then link the shapes or bind a generator to it.
- **Hand-painted status:** setting a red fill because a row says "Down." Create a rule on the status field instead.
- **Untyped numbers:** a "greater than" rule on a column stored as text, which compares strings or never matches. Give numeric columns a numeric type in the collection.
- **Rules before links:** creating rules on fields the shapes don't carry yet. Link first, then discover the field names the rules can use.
- **Redrawing on update:** deleting and recreating shapes or the generator when new data arrives. Update rows by key with `data.updateItems` so links, rules, and positions survive.
- **Replacing the user's diagram:** building a new data-driven copy instead of linking the existing shapes. Enrich the existing document in place.
- **Emoji in badges or labels:** emoji can render as boxes. Use the icons conditional formatting provides.

## Limitations

- A collection created through scripts lives in the document. It isn't a live connection to the user's file, spreadsheet, or database, so each refresh has to push the new rows.
- Integration-backed sources (Jira, Salesforce, Smartsheet, extension-synced data) have their own write rules; follow the data API's guidance for them.
- Matching source rows to existing shapes depends on how closely the labels match. Ambiguous or missing matches are reported, not guessed.
- API availability depends on the user and the document. If a needed API is unavailable in the catalog, say so and suggest `lucid_submit_feedback`. Don't fall back to hand styling without telling the user.
- Cloud and enterprise-architecture resource data and integration-synced cards use separate features this skill doesn't cover.
