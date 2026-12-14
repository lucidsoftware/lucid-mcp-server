# Style profile format

Build one JSON object with the keys and nesting below. Use it as visual reference data when applying the style. For an extraction-only request, return the object to the user. The names follow `lucid_copy_document_style`; the external-source convention adds null for measurements that the source cannot establish. Translate the profile into the target API's documented inputs before applying it.

## Start with this template

Retain every section. Replace empty lists with evidenced entries using the shapes below; do not leave example entries in an unobserved category. Missing scalar values are null, ranked/treatment lists are [], and unmeasured gap distributions are {}. Zero and false mean observed zero and false, not unknown.

```json
{
    "source": {
        "product": "external",
        "page_count": null,
        "analyzed_page_index": null,
        "analyzed_page_count": null,
        "element_count": null,
        "block_count": null,
        "container_count": null,
        "connector_count": null,
        "text_area_count": null
    },
    "palette": {
        "fill_colors": [],
        "border_colors": [],
        "connector_colors": [],
        "text_colors": [],
        "highlight_colors": [],
        "transparent_fill_count": null,
        "confidence": "low"
    },
    "typography": {
        "document_defaults": null,
        "font_families": [],
        "font_sizes_points": [],
        "text_alignments": [],
        "text_vertical_alignments": [],
        "by_role": [],
        "bold_prevalence": null,
        "italic_prevalence": null,
        "underline_prevalence": null,
        "strike_prevalence": null,
        "superscript_prevalence": null,
        "subscript_prevalence": null,
        "confidence": "low"
    },
    "shapes": {
        "block_classes": [],
        "dominant_treatments": [],
        "dimensions": [],
        "confidence": "low"
    },
    "containers": {
        "dimensions": [],
        "padding": {},
        "padding_sample_count": null,
        "median_child_count": null,
        "max_nesting_depth": null,
        "confidence": "low"
    },
    "connectors": {
        "dominant_treatments": [],
        "confidence": "low"
    },
    "layout": {
        "horizontal_edge_gaps": {},
        "vertical_edge_gaps": {},
        "column_pitch": null,
        "row_pitch": null,
        "column_count": null,
        "row_count": null,
        "alignment_tolerance": null,
        "column_alignment_participation": null,
        "row_alignment_participation": null,
        "leaf_block_area_share": null,
        "container_area_share": null,
        "sampled_block_count": null,
        "sampled_container_count": null,
        "confidence": "low"
    },
    "unavailable": [],
    "warnings": []
}
```

Set `source.product` to the source format, such as `powerpoint`, `pdf`, `image`, `html`, or `transcript`. Counts are nonnegative integers when known; `analyzed_page_index` is one-based and null when no single page is selected. A brand token is not a counted diagram element.

## List entries and nested objects

These are entry examples, not defaults. Use JSON numbers and booleans, never numeric or boolean strings. Include the shown keys in each entry, using null for unknown members. Only put an entry in a list when it contains relevant evidence.

**Ranked lists:** `font_families`, alignments, and `block_classes` use a string `value`; `font_sizes_points` uses a numeric `value`. All include `count` (integer or null) and `share` (number from 0 to 1 or null):

```json
{"value": "Arial", "count": null, "share": null}
```

Counts and shares describe inspected instances, never brand priority or certainty. Leave them null for specified brand rules unless instance frequencies were actually counted. `*_prevalence`, `*_participation`, and `*_area_share` are also measured fractions from 0 to 1 or null.

**Palette lists** use six-digit uppercase RGB and a separate two-digit alpha string (or null when unknown). Treatment, role, and default text colors instead use eight-digit `#RRGGBBAA`. A transparent fill is not a white fill.

```json
{"value": "#17324D", "alpha": "FF", "count": null, "share": null}
```

**`typography.by_role`:** `role` is `block_label`, `container_title`, or `connector_label`. A slide/page title without one of these diagram roles belongs in guidance, not a fabricated role.

```json
{
    "role": "block_label",
    "block_class": null,
    "font_family": "Arial",
    "font_size_points": 12,
    "text_color": "#17324DFF",
    "highlight_color": null,
    "bold": false,
    "italic": null,
    "underline": null,
    "strike": null,
    "superscript": null,
    "subscript": null,
    "count": null,
    "share": null
}
```

`document_defaults` remains null unless a shared baseline was actually resolved. A resolved baseline object includes only evidenced properties, named `fontFamily`, `fontSizePoints`, `textColor`, `highlightColor`, `bold`, `italic`, `underline`, `strike`, `superscript`, and `subscript`. These camelCase names differ from the role-entry names. An omitted external property does not inherit a Lucid document default.

**`shapes.dominant_treatments`:** preserve each observed fill/border/text combination. Unknown native classes remain null, not external type names.

```json
{
    "block_class": null,
    "fill_color": "#FFFFFFFF",
    "line_color": "#17324DFF",
    "line_width": null,
    "stroke_style": "solid",
    "rotation_degrees": null,
    "text_color": "#17324DFF",
    "count": null,
    "share": null
}
```

**`connectors.dominant_treatments`:** colors and stroke styles alone do not identify native routing or arrowhead values. Keep unresolved identifiers null and describe the visual requirement in warnings, including semantic arrow direction.

```json
{
    "line_color": "#C4314BFF",
    "line_width": null,
    "stroke_style": "dashed",
    "rounding": null,
    "line_shape": null,
    "endpoint_1_style": null,
    "endpoint_2_style": null,
    "count": null,
    "share": null
}
```

**`shapes.dimensions` and `containers.dimensions`:** use measured medians, not preferred or invented sizes. A known aspect ratio can stand alone with null absolute dimensions.

```json
{
    "block_class": null,
    "sample_count": null,
    "median_width": null,
    "median_height": null,
    "median_aspect_ratio": 2
}
```

**`containers.padding`:** include only measured sides, named `left`, `top`, `right`, `bottom`, with numeric values. Padding excludes title-bar height. For measured horizontal/vertical edge-gap distributions, include numeric `sample_count`, `minimum`, `mean`, `median`, `maximum`, `p10`, and `p90`. `column_pitch` and `row_pitch` are center-to-center distances, not edge gaps.

## Evidence, units, and limitations

- Font sizes are points: CSS px × 0.75 = pt; PowerPoint text `sz` values are hundredths of a point (`sz` ÷ 100 = pt), while PowerPoint geometry and line widths use EMU (EMU ÷ 12,700 = pt). Convert only when the source unit is known. Screenshot pixels do not establish point size or Lucid coordinates. Before applying a point size, check the target API's units; for Standard Import use explicit `pt`, not a bare number or `px`.
- Absolute dimensions, border widths, padding, and layout measurements need a documented scale usable by Lucid. Until that mapping is known, leave those numeric fields empty/null and preserve the source measurement and unit in `warnings`. Do not put CSS pixels into coordinate fields merely because both are numbers.
- `warnings` is an array of strings recording source locations, specified versus observed usage, estimates, qualitative requirements, proposed substitutes, and unresolved role/class mappings. For example: `"Brand guide, Diagram rules: exception connectors are orange; no exact color was specified."` Do not turn adjectives into measured values.
- `unavailable` is an array of property-name strings for evidence gaps or unrepresentable properties; explain the reason in `warnings`. Background, corner radius, gradient, and shadow have no dedicated profile field. Keep any known value in guidance rather than inventing keys or treating the page background as a shape fill. The tool's own unavailable list does not establish what an external file can reveal.
- Confidence is `low`, `medium`, or `high` per section. Explain its evidence coverage and precision in `warnings`; it is not an instance frequency. Do not invent defaults, sample counts, native block classes, routing names, or endpoint identifiers to make a profile look complete.

Before applying or returning the profile, check JSON syntax, the complete template structure, entry keys/types, color encoding, and units. Keep application commentary outside the JSON; put source-dependent interpretation needed to reuse the profile in `warnings` so it travels with the data.
