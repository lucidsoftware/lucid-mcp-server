---
name: lucid-personalize-presentation
description: Use for audience walkthroughs, visual presentations, or playful, illustrated, hand-drawn, or custom visual treatments in Lucid. Exclude ordinary diagram creation, factual edits, readability fixes, and color-only restyling unless broader presentation or personalization is requested.
---

# Personalize a Lucid presentation or board

Match the audience, tone, and deliverable; leave working boards space for contributions. Create slides only when the user wants a deck or presentation sequence. Preserve source facts and uncertainty.

## Choose tools by purpose

Read `lucid://skills/readme` and check `lucid_get_script_catalog`. Load `basecanvasediting` and only relevant APIs with `lucid_load_script_documentation` and the target `document_id`. Follow current method references through `lucid_run_script`; this table does not guarantee availability.

| User outcome                         | API or tool to consider                                                                                                                                                                                |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Guide an audience through a story    | `presentations`: frame and order canvas content. Titles are metadata; put visible headings and explanations on canvas. MCP supports authoring, not playback.                                           |
| Reveal information progressively     | `layers` with slide visibility, or presentation framing of separate regions.                                                                                                                           |
| Handmade emphasis or illustrations   | `freehand` for sketches, scribbles and flourishes; `text.readTextPosition` for aligned annotations.                                                                                                    |
| Reusable tokens people can place     | `shapebanks`: discover sticker, emoji, sticky-note or custom palettes and entries, distinct from `shapelibrary`. Reuse banks; remove unneeded temporary ones.                                          |
| Photos or logos                      | `images`: URL-backed images, fills, crops and effects. Await source writes with reachable image URLs; this API cannot search, generate or upload images.                                               |
| Establish or match visual identity   | `themes`; `lucid_copy_document_style` for a reference document. Color-only requests can use themes directly.                                                                                           |
| Scannable state or feedback          | `blockannotations`: status icons, tags, emoji reactions. Never fabricate status or participant feedback.                                                                                               |
| Measured progress or proportions     | `infographics`: progress bars, donuts, pies, gauges using supplied values.                                                                                                                             |
| Depth, irregularity or softness      | `secondarycanvasediting`: shadows, rotation, opacity, rounding.                                                                                                                                        |
| Editable supplied vector artwork     | `lucid_convert_svg_to_diagram`: creates a new document, not an insertion. Follow source requirements; do not silently split a board across documents.                                                  |
| Structured writing alongside visuals | `textpad`; keep essential decisions and actions visible in the presentation.                                                                                                                           |
| Time-box participation               | `quicktools`: discover types and configuration for timer buttons. Board preparation does not start a session.                                                                                          |
| Sort or prioritize ideas             | `visualactivities` for sorting/positioning; `voting` for dot votes. `voting.startSession` starts participation, not draft setup. Prepare candidates and instructions; leave participation for kickoff. |

## Compose and verify

Read current content before editing. Choose tools for requested outcomes, not to exhaust the table: playfulness alone does not require slides, timers, voting or imagery. Keep a consistent visual treatment at the requested intensity, with clear text and working space. Use native features for requested interactions; visual placeholders do not provide their behavior.

For long presentations, split rather than shrink. Retain supporting details in labeled reference slides or notes in the same document, separate from the main walkthrough's pacing. Check source facts against the result. For reveals, inspect every earlier view for premature disclosure, including repeated text and annotations; deck order and layer settings alone are insufficient.

Preserve connector meaning. Remeasure after text styling or generated content changes bounds before placing adjacent items.

Run `basecanvasediting.validateCanvas`, repair unintended issues, and revalidate. Inspect the exported PNG (`lucid_export_document_as_PNG`); for decks, pass each slide frame’s x/y/w/h as `bounding_box`. The editing canvas can show all slides, and frames intentionally overlap their contents: inspect actual slide crops after final layout for readability, containment and intrusion from neighboring content, especially on dense slides. Stop when content is faithful, readable and fits the requested tone; continue only for a concrete defect or unmet request. Return the document link and relevant capability limitations.
