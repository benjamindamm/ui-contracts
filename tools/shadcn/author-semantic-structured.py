"""Structured feedback, tables, field composition and list items."""

from semantic_author import *


def part(declaration, slot, description, ownership="actual wrapper"):
    return {
        "kind": "element",
        "declaration": declaration,
        "selector": '[data-slot="' + slot + '"]',
        "description": description,
        "ownership": ownership,
    }


def fixture(id, html, inputs=None, state="default", steps=None):
    return {
        "id": id,
        "name": id.replace("-", " ").capitalize(),
        "inputs": inputs or {},
        "visualState": state,
        "fixture": {"html": html},
        "steps": steps or [],
        "expectation": "Actual source anatomy, source public props and explicit native caller composition; source-specific semantic styles retain meaningful measured values.",
    }


add_tokens(
    "alert",
    {
        "radius": dim(
            observed("alert", "1774:1993", "cornerRadius.0"), "Native alert corner."
        ),
        "paddingBlock": dim(
            observed("alert", "1774:1993", "layout.padding.0"), "Native block inset."
        ),
        "paddingInline": dim(
            observed("alert", "1774:1993", "layout.padding.1"), "Native inline inset."
        ),
        "gap": dim(
            observed("alert", "1774:1993", "layout.gap"), "Native icon/action spacing."
        ),
        "textGap": dim(
            observed("alert", "1774:1988", "layout.gap"),
            "Native title/description gap.",
        ),
        "iconSize": dim(
            observed("alert", "1774:2444", "width"), "Native supplementary icon."
        ),
    },
)


def alert(variant="default", icon=True, action=True, rtl=False):
    return (
        '<div role="alert" data-slot="alert" class="cn-alert cn-alert-variant-'
        + variant
        + (" ui-alert-with-icon" if icon else "")
        + '"'
        + (' dir="rtl"' if rtl else "")
        + ">"
        + (
            '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="m5 12 4 4L19 6" fill="none" stroke="currentColor"/></svg>'
            if icon
            else ""
        )
        + '<div data-slot="alert-title">Connection failed</div><div data-slot="alert-description">Check your network and try again.</div>'
        + (
            '<div data-slot="alert-action"><button type="button">Retry connection</button></div>'
            if action
            else ""
        )
        + "</div>"
    )


author(
    "alert",
    parts={
        "surface": part(
            "Alert",
            "alert",
            "Actual role=alert feedback surface; caller owns urgency and insertion timing.",
        ),
        "title": part(
            "AlertTitle", "alert-title", "Text title; no automatic heading semantics."
        ),
        "description": part(
            "AlertDescription",
            "alert-description",
            "Readable problem/recovery description.",
        ),
        "action": part("AlertAction", "alert-action", "Optional caller native action."),
        "icon": {
            "kind": "element",
            "declaration": "Alert",
            "selector": '[data-slot="alert"] > svg',
            "description": "Supplementary caller icon, hidden when redundant.",
            "ownership": "caller children",
        },
    },
    css="""
[data-slot="alert"] { box-sizing:border-box; display:grid; grid-template-columns:minmax(0,1fr) auto; column-gap:var(--ui-alert-gap); row-gap:var(--ui-alert-text-gap); align-items:start; min-inline-size:0; inline-size:100%; padding:var(--ui-alert-padding-block) var(--ui-alert-padding-inline); border:var(--ui-border-width) solid var(--ui-color-border); border-radius:var(--ui-alert-radius); background:var(--ui-color-background); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); overflow-wrap:anywhere; }
[data-slot="alert-title"] { grid-column:1; font-weight:var(--ui-font-weight-medium); }
[data-slot="alert-description"] { grid-column:1; color:var(--ui-color-muted-foreground); }
[data-slot="alert-action"] { grid-column:2; grid-row:1 / span 2; }
[data-slot="alert"].ui-alert-with-icon { grid-template-columns:var(--ui-alert-icon-size) minmax(0,1fr) auto; }
[data-slot="alert"] > svg { grid-column:1; grid-row:1; inline-size:var(--ui-alert-icon-size); block-size:var(--ui-alert-icon-size); }
.ui-alert-with-icon [data-slot="alert-title"],.ui-alert-with-icon [data-slot="alert-description"] { grid-column:2; }
.ui-alert-with-icon [data-slot="alert-action"] { grid-column:3; }
.cn-alert-variant-destructive { color:var(--ui-color-destructive); border-color:var(--ui-color-destructive); }
.cn-alert-variant-destructive [data-slot="alert-description"] { color:inherit; }
@media(max-width:28rem) { [data-slot="alert-action"],.ui-alert-with-icon [data-slot="alert-action"] { grid-column:1 / -1; grid-row:auto; } }
""",
    stories=[
        fixture("default", alert(), {"variant": "default"}),
        fixture("destructive", alert("destructive"), {"variant": "destructive"}),
        fixture("without-icon-action", alert(icon=False, action=False)),
        fixture("rtl", alert(rtl=True), {"dir": "rtl"}),
    ],
    default=alert("destructive"),
    layout="Alert retains its four actual source wrappers and optional caller SVG. Native 8/10px padding, 8px icon/action gap, 2px title/description gap, 10px corner and 16px icon become semantic metrics; native 464px width/78px height remain examples. The reference uses intrinsic grid rows, shared 14/20px text and an explicit caller class when an icon is supplied. Actions move below text at a chosen 28rem narrow-view boundary. Actual variant classes select default/destructive roles; color supplements text. The pinned root always renders role=alert: caller policy reserves dynamic insertion for urgent changes and avoids duplicate announcements or forced focus. Retry is a caller Button, not a fabricated Alert event.",
    variants={
        "variant": {
            "prop": "variant",
            "classes": ["cn-alert-variant-default", "cn-alert-variant-destructive"],
        },
        "iconComposition": {
            "callerClassName": "ui-alert-with-icon",
            "publicProp": False,
        },
    },
    measurements=[
        {
            "sourceNodeId": "1774:1993",
            "observationPath": "layout,cornerRadius",
            "semanticTokens": [
                "components.alert.paddingBlock",
                "components.alert.paddingInline",
                "components.alert.gap",
                "components.alert.radius",
            ],
        },
        {
            "sourceNodeId": "1774:1988",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.alert.textGap"],
        },
    ],
)

add_tokens(
    "table",
    {
        "headHeight": dim(
            observed("table", "1945:4069", "height"),
            "Native header cell minimum block extent.",
        ),
        "cellHeight": dim(
            observed("table", "1945:4086", "height"),
            "Native body cell minimum row extent.",
        ),
        "cellPadding": dim(
            observed("table", "1945:4086", "layout.padding.0"), "Native cell inset."
        ),
        "captionGap": dim(
            8,
            "Chosen reference caption separation; not a native table caption measurement.",
        ),
    },
)


def table(selected=False, rtl=False):
    return (
        '<div data-slot="table-container"'
        + (' dir="rtl"' if rtl else "")
        + '><table data-slot="table"><caption data-slot="table-caption">Quarterly report availability</caption><thead data-slot="table-header"><tr data-slot="table-row"><th data-slot="table-head" scope="col">Document</th><th data-slot="table-head" scope="col">Pages</th></tr></thead><tbody data-slot="table-body"><tr data-slot="table-row"'
        + (' data-state="selected"' if selected else "")
        + '><th data-slot="table-head" scope="row">Annual report</th><td data-slot="table-cell">24</td></tr></tbody><tfoot data-slot="table-footer"><tr data-slot="table-row"><th data-slot="table-head" scope="row">Total</th><td data-slot="table-cell">24</td></tr></tfoot></table></div>'
    )


author(
    "table",
    parts={
        k: part(d, s, t)
        for k, d, s, t in [
            (
                "container",
                "Table",
                "table-container",
                "Actual wrapper around the native table, allowing bounded overflow.",
            ),
            (
                "table",
                "Table",
                "table",
                "Native data table; caller supplies caption/header associations.",
            ),
            ("header", "TableHeader", "table-header", "Native thead."),
            ("body", "TableBody", "table-body", "Native tbody."),
            (
                "footer",
                "TableFooter",
                "table-footer",
                "Native tfoot for aggregate data.",
            ),
            (
                "row",
                "TableRow",
                "table-row",
                "Native tr; caller may indicate external selection state.",
            ),
            (
                "head",
                "TableHead",
                "table-head",
                "Native th; caller supplies correct scope.",
            ),
            ("cell", "TableCell", "table-cell", "Native td data."),
            (
                "caption",
                "TableCaption",
                "table-caption",
                "Native caption describing the dataset.",
            ),
        ]
    },
    css="""
[data-slot="table-container"] { inline-size:100%; max-inline-size:100%; overflow:auto; }
[data-slot="table"] { inline-size:100%; border-collapse:collapse; caption-side:bottom; font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); color:var(--ui-color-foreground); }
[data-slot="table-head"],[data-slot="table-cell"] { box-sizing:border-box; block-size:var(--ui-table-cell-height); padding:var(--ui-table-cell-padding); text-align:start; vertical-align:middle; border-block-end:var(--ui-border-width) solid var(--ui-color-border); overflow-wrap:anywhere; }
[data-slot="table-head"] { font-weight:var(--ui-font-weight-medium); }
[data-slot="table-header"] [data-slot="table-head"] { block-size:var(--ui-table-head-height); }
[data-slot="table-body"] { font-weight:var(--ui-font-weight-normal); }
[data-slot="table-row"]:hover,[data-slot="table-row"][data-state="selected"] { background:var(--ui-color-muted); }
[data-slot="table-footer"] { background:var(--ui-color-muted); font-weight:var(--ui-font-weight-medium); }
[data-slot="table-caption"] { padding-block-start:var(--ui-table-caption-gap); color:var(--ui-color-muted-foreground); text-align:start; }
""",
    stories=[
        fixture("native-data-table", table()),
        fixture("caller-selected-row", table(True), {"rowState": "selected"}),
        fixture(
            "row-hover", table(), {}, "hovered", [{"action": "hover", "part": "row"}]
        ),
        fixture("rtl", table(rtl=True), {"dir": "rtl"}),
    ],
    default=table(),
    layout="Table has nine semantic parts, including both actual DOM elements emitted by Table itself. Header cells retain 40px minimum extent; body cells retain 37px minimum extent and 8px insets, with 14/20px native typography mapped to shared roles. Native sample cell widths are content examples, not fixed columns. Text may wrap rather than being clipped to native single-line specimens; the actual wrapper provides overflow when content still needs it. Caption is deliberately placed below data with an explicit 8px separation. Native th/td/thead/tbody/tfoot and caller scope/caption carry semantics; no ARIA grid or sorting API is invented. Optional data-state=selected is an explicit caller presentation convention, not Table-owned selection behavior. Source TableRow emits no stored selection state.",
    variants={
        "rowSelection": {
            "callerAttribute": "data-state",
            "values": ["selected"],
            "publicProp": False,
        }
    },
    measurements=[
        {
            "sourceNodeId": "1945:4069",
            "observationPath": "height",
            "semanticTokens": ["components.table.headHeight"],
        },
        {
            "sourceNodeId": "1945:4086",
            "observationPath": "height,layout.padding",
            "semanticTokens": [
                "components.table.cellHeight",
                "components.table.cellPadding",
            ],
        },
    ],
)

add_tokens(
    "field",
    {
        "gap": dim(
            observed("field", "2079:732", "layout.gap"),
            "Native control/label/description gap.",
        ),
        "groupGap": dim(
            observed("field", "2079:867", "layout.gap"),
            "Native normal field-group gap.",
        ),
        "setGap": dim(
            observed("field", "2080:1054", "layout.gap"), "Native fieldset gap."
        ),
        "legendSize": dim(
            16,
            "Chosen shared legend typography; static instance subset does not expand its native text.",
        ),
        "legendLine": dim(24, "Chosen reference legend line height."),
        "errorInset": dim(20, "Chosen readable error-list inset."),
        "errorGap": dim(4, "Explicit reference for source gap-1 error list utility."),
    },
)


def field(orientation="vertical", legend="legend", multiple=False, disabled=False):
    error = (
        "<ul><li>Enter a valid email address.</li><li>Use your work address.</li></ul>"
        if multiple
        else "Enter a valid email address."
    )
    return (
        '<fieldset data-slot="field-set"><legend data-slot="field-legend" data-variant="'
        + legend
        + '">Contact details</legend><div data-slot="field-group"><div role="group" data-slot="field" data-orientation="'
        + orientation
        + '" class="cn-field cn-field-orientation-'
        + orientation
        + '"><label data-slot="field-label" class="cn-label cn-field-label" for="field-email">Email</label><div data-slot="field-content"><input id="field-email" data-slot="input" type="email" aria-invalid="true" aria-describedby="field-help field-error"'
        + (" disabled" if disabled else "")
        + '><p id="field-help" data-slot="field-description">Use your work address.</p><div id="field-error" role="alert" data-slot="field-error">'
        + error
        + '</div></div></div><div data-slot="field-separator" data-content="true"><div data-slot="separator" data-orientation="horizontal" role="separator"></div><span data-slot="field-separator-content">Preferences</span></div><div role="group" data-slot="field" data-orientation="horizontal" class="cn-field cn-field-orientation-horizontal"><div data-slot="field-label" class="cn-field-title" id="updates-title">Receive updates</div><input type="checkbox" aria-labelledby="updates-title"></div></div></fieldset>'
    )


field_parts = {
    k: part(d, s, t)
    for k, d, s, t in [
        ("set", "FieldSet", "field-set", "Native fieldset grouping."),
        (
            "legend",
            "FieldLegend",
            "field-legend",
            "Native legend; source legend/label visual variants keep native semantics.",
        ),
        (
            "group",
            "FieldGroup",
            "field-group",
            "Actual named container-query layout scope.",
        ),
        (
            "field",
            "Field",
            "field",
            "Actual role=group and orientation-controlled layout.",
        ),
        (
            "content",
            "FieldContent",
            "field-content",
            "Flexible control/help/error stack.",
        ),
        (
            "description",
            "FieldDescription",
            "field-description",
            "Native supporting paragraph.",
        ),
        (
            "separator",
            "FieldSeparator",
            "field-separator",
            "Relative separator/text composition.",
        ),
        (
            "separator-text",
            "FieldSeparator",
            "field-separator-content",
            "Actual conditional explanatory separator span.",
        ),
        (
            "error",
            "FieldError",
            "field-error",
            "Actual conditional role=alert; caller supplies readable content/IDs.",
        ),
    ]
}
field_parts.update(
    {
        "label": {
            "kind": "element",
            "declaration": "FieldLabel",
            "selector": '[data-slot="field-label"].cn-field-label',
            "description": "Actual native Label composition; htmlFor belongs to caller.",
        },
        "title": {
            "kind": "element",
            "declaration": "FieldTitle",
            "selector": '[data-slot="field-label"].cn-field-title',
            "description": "Actual div shares field-label slot; stable source class distinguishes it from the real Label.",
        },
        "divider": {
            "kind": "element",
            "declaration": "FieldSeparator",
            "selector": '[data-slot="field-separator"] > [data-slot="separator"]',
            "description": "Actual composed Separator child with selected runtime data-orientation.",
            "ownership": "composed Separator dependency",
        },
    }
)
author(
    "field",
    parts=field_parts,
    css="""
[data-slot="field-set"] { display:flex; flex-direction:column; min-inline-size:0; margin:0; padding:0; border:0; gap:var(--ui-field-set-gap); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); }
[data-slot="field-legend"] { margin-block-end:var(--ui-field-set-gap); padding:0; font-size:var(--ui-field-legend-size); line-height:var(--ui-field-legend-line); font-weight:var(--ui-font-weight-medium); }
[data-slot="field-legend"][data-variant="label"] { font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); }
[data-slot="field-group"] { display:flex; flex-direction:column; gap:var(--ui-field-group-gap); min-inline-size:0; container-type:inline-size; container-name:field-group; }
[data-slot="field"] { display:flex; inline-size:100%; min-inline-size:0; gap:var(--ui-field-gap); }
.cn-field-orientation-vertical,.cn-field-orientation-responsive { flex-direction:column; }
.cn-field-orientation-vertical > *,.cn-field-orientation-responsive > * { inline-size:100%; }
.cn-field-orientation-horizontal { flex-direction:row; align-items:flex-start; }
.cn-field-label,.cn-field-title { display:flex; align-items:center; gap:var(--ui-field-gap); font-family:inherit; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); font-weight:var(--ui-font-weight-medium); }
.cn-field-orientation-horizontal > .cn-field-label,.cn-field-orientation-horizontal > .cn-field-title { flex:none; max-inline-size:40%; }
[data-slot="field-content"] { display:flex; flex:1; flex-direction:column; min-inline-size:0; gap:var(--ui-field-gap); }
[data-slot="field-description"] { margin:0; color:var(--ui-color-muted-foreground); font-weight:var(--ui-font-weight-normal); }
[data-slot="field-separator"] { position:relative; text-align:center; min-block-size:var(--ui-line-height-body); }
[data-slot="field-separator"] > [data-slot="separator"] { position:absolute; inset-inline:0; inset-block-start:50%; }
[data-slot="field-separator-content"] { position:relative; display:inline-block; padding-inline:var(--ui-field-gap); background:var(--ui-color-background); color:var(--ui-color-muted-foreground); }
[data-slot="field-error"] { color:var(--ui-color-destructive); font-weight:var(--ui-font-weight-normal); }
[data-slot="field-error"] > ul { display:flex; flex-direction:column; gap:var(--ui-field-error-gap); margin:0; padding-inline-start:var(--ui-field-error-inset); }
@container field-group (min-width:28rem) { .cn-field-orientation-responsive { flex-direction:row; align-items:flex-start; } .cn-field-orientation-responsive > * { inline-size:auto; } .cn-field-orientation-responsive > .cn-field-label { flex:none; max-inline-size:40%; } }
""",
    stories=[
        fixture("vertical-invalid-field", field(), {"orientation": "vertical"}),
        fixture("horizontal", field("horizontal"), {"orientation": "horizontal"}),
        fixture("responsive", field("responsive"), {"orientation": "responsive"}),
        fixture("label-legend", field(legend="label"), {"legendVariant": "label"}),
        fixture(
            "error-list",
            field(multiple=True),
            {
                "errors": [
                    {"message": "Enter a valid email address."},
                    {"message": "Use your work address."},
                ]
            },
        ),
        fixture("disabled-control", field(disabled=True), {"controlDisabled": True}),
    ],
    default=field(),
    layout="Field maps the actual twelve semantic parts without conflating FieldTitle with FieldLabel: both emit data-slot=field-label, but only FieldLabel is a native label and their actual cn-field-title/cn-field-label classes distinguish identity. FieldSet/Legend retain native grouping. Browser evidence shows the native legend sits outside the fieldset anonymous flex content, so its native16px separation is applied explicitly as margin rather than relying on an ineffective container gap. Native field gap 8px, normal group gap 20px and set gap 16px remain independent semantic roles. Responsive layout follows source orientation classes and named container scope; 28rem is an explicit reference container threshold, not a static Figma measurement. Legend 16/24px, label 14/20px and readable error-list spacing are explicit reference typography/layout decisions where native instances are not expanded. FieldSeparator composes the actual Separator runtime data-orientation attribute. The caller owns native label/description/error IDs, input invalid/disabled state and validation. Source FieldError renders only meaningful children/errors, gives children precedence and deduplicates error messages; it does not create validation or IDs.",
    variants={
        "orientation": {
            "prop": "orientation",
            "attribute": "data-orientation",
            "values": ["vertical", "horizontal", "responsive"],
        },
        "legend": {
            "declaration": "FieldLegend",
            "prop": "variant",
            "attribute": "data-variant",
            "values": ["legend", "label"],
        },
    },
    measurements=[
        {
            "sourceNodeId": "2079:732",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.field.gap"],
        },
        {
            "sourceNodeId": "2079:867",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.field.groupGap"],
        },
        {
            "sourceNodeId": "2080:1054",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.field.setGap"],
        },
    ],
)
# Explicit dependencies describe actual source imports and example descendants.
f = LIB / "components/field"
c = read(f / "component.json")
c.setdefault("composition", {}).update(
    {
        s: {"component": "../" + s + "/component.json"}
        for s in ["label", "separator", "input"]
    }
)
write(f / "component.json", c)
r = read(f / "validation/completeness.json")
r["componentSha256"] = sha(f / "component.json")
write(f / "validation/completeness.json", r)

add_tokens(
    "item",
    {
        "radius": dim(
            observed("item", "2118:8880", "cornerRadius.0"), "Native item corner."
        ),
        "paddingBlock": dim(
            observed("item", "2118:8880", "layout.padding.0"),
            "Native normal block inset.",
        ),
        "paddingInline": dim(
            observed("item", "2118:8880", "layout.padding.1"),
            "Native normal inline inset.",
        ),
        "gap": dim(observed("item", "2118:8880", "layout.gap"), "Native item gap."),
        "contentGap": dim(
            observed("item", "2085:3801", "layout.gap"),
            "Native title/description spacing.",
        ),
        "xsPaddingBlock": dim(
            observed("item", "2118:9767", "layout.padding.0"),
            "Native extra-small block inset.",
        ),
        "xsPaddingInline": dim(
            observed("item", "2118:9767", "layout.padding.1"),
            "Native extra-small inline inset.",
        ),
        "smPaddingBlock": dim(
            8,
            "Chosen intermediate sm inset: source API supports sm but no separate measured sm master is identified.",
        ),
        "imageSize": dim(
            observed("item", "2089:4597", "width"), "Native optional media image40px."
        ),
        "imageRadius": dim(
            observed("item", "2089:4597", "cornerRadius.0"),
            "Native media image corner.",
        ),
        "iconSize": dim(
            observed("item", "2118:8881", "width"),
            "Native optional supplementary icon20px.",
        ),
    },
)
icon = '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6 3h9l3 3v15H6z" fill="none" stroke="currentColor"/></svg>'
image = "data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 40 40%22%3E%3Cpath fill=%22%23c9e8f4%22 d=%22M0 0h40v40H0z%22/%3E%3Cpath stroke=%22%235d6b7a%22 d=%22M8 12h24M8 20h24M8 28h16%22/%3E%3C/svg%3E"


def item(variant="outline", size="default", media="icon", link=False, full=True):
    start = (
        ('<a href="#annual-report"' if link else '<div role="listitem"')
        + ' data-slot="item" class="cn-item cn-item-variant-'
        + variant
        + " cn-item-size-"
        + size
        + '">'
    )
    media_html = (
        '<img src="' + image + '" alt="Annual report cover">'
        if media == "image"
        else icon
    )
    return (
        start
        + ('<div data-slot="item-header">Reports</div>' if full else "")
        + '<div data-slot="item-media" data-variant="'
        + media
        + '">'
        + media_html
        + '</div><div data-slot="item-content"><div data-slot="item-title"><h3>Annual report</h3></div><p data-slot="item-description">Current financial year</p></div>'
        + (
            ""
            if link
            else '<div data-slot="item-actions"><button type="button">Open report</button></div>'
        )
        + ('<div data-slot="item-footer">24 pages</div>' if full else "")
        + ("</a>" if link else "</div>")
    )


item_default = (
    '<div role="list" data-slot="item-group">'
    + item()
    + '<div data-slot="item-separator" data-orientation="horizontal" role="separator" aria-hidden="true"></div>'
    + item("muted", "xs", full=False)
    + "</div>"
)
item_stories = [
    fixture(
        v + "-" + s,
        '<div role="list" data-slot="item-group">' + item(v, s) + "</div>",
        {"variant": v, "size": s},
    )
    for v in ["default", "outline", "muted"]
    for s in ["default", "sm", "xs"]
]
item_stories += [
    fixture("native-list-with-separator", item_default),
    fixture(
        "image-media",
        '<div role="list" data-slot="item-group">' + item(media="image") + "</div>",
        {"mediaVariant": "image"},
    ),
    fixture(
        "default-media",
        '<div role="list" data-slot="item-group">' + item(media="default") + "</div>",
        {"mediaVariant": "default"},
    ),
    fixture(
        "native-row-link",
        item(link=True) + '<p id="annual-report">Report destination</p>',
        {"render": "a"},
        "focused",
        [{"action": "focus", "part": "item", "keyboard": True}],
    ),
    fixture(
        "hover",
        item(link=True) + '<p id="annual-report">Report destination</p>',
        {"render": "a"},
        "hovered",
        [{"action": "hover", "part": "item"}],
    ),
]
author(
    "item",
    parts={
        k: part(d, s, t)
        for k, d, s, t in [
            (
                "group",
                "ItemGroup",
                "item-group",
                "Actual role=list; caller supplies listitem roles on noninteractive rows.",
            ),
            (
                "separator",
                "ItemSeparator",
                "item-separator",
                "Actual composed horizontal Separator; decorative in this list usage.",
            ),
            (
                "item",
                "Item",
                "item",
                "Actual default div or explicit native render override.",
            ),
            (
                "media",
                "ItemMedia",
                "item-media",
                "Actual default/icon/image media variant wrapper.",
            ),
            (
                "content",
                "ItemContent",
                "item-content",
                "Flexible title/description stack.",
            ),
            (
                "title",
                "ItemTitle",
                "item-title",
                "Title wrapper with explicit caller heading.",
            ),
            (
                "description",
                "ItemDescription",
                "item-description",
                "Native description paragraph.",
            ),
            (
                "actions",
                "ItemActions",
                "item-actions",
                "Independent caller actions; omitted from a whole-row anchor.",
            ),
            (
                "header",
                "ItemHeader",
                "item-header",
                "Full-row optional header content.",
            ),
            (
                "footer",
                "ItemFooter",
                "item-footer",
                "Full-row optional footer content.",
            ),
        ]
    },
    css="""
[data-slot="item-group"] { display:flex; flex-direction:column; min-inline-size:0; inline-size:100%; }
[data-slot="item-separator"] { flex:none; block-size:var(--ui-border-width); inline-size:100%; background:var(--ui-color-border); }
[data-slot="item"] { box-sizing:border-box; display:flex; flex-wrap:wrap; align-items:center; min-inline-size:0; inline-size:100%; gap:var(--ui-item-gap); padding:var(--ui-item-padding-block) var(--ui-item-padding-inline); border:var(--ui-border-width) solid transparent; border-radius:var(--ui-item-radius); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); text-decoration:none; }
.cn-item-variant-default { background:transparent; }
.cn-item-variant-outline { border-color:var(--ui-color-border); background:transparent; }
.cn-item-variant-muted { background:var(--ui-color-muted); }
.cn-item-size-sm { padding-block:var(--ui-item-sm-padding-block); }
.cn-item-size-xs { padding:var(--ui-item-xs-padding-block) var(--ui-item-xs-padding-inline); }
[data-slot="item"]:hover { background:var(--ui-color-muted); }
[data-slot="item"]:focus-visible { outline:var(--ui-focus-width) solid var(--ui-color-ring); outline-offset:var(--ui-focus-width); box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow); }
[data-slot="item-media"] { display:flex; flex:none; align-items:center; justify-content:center; }
[data-slot="item-media"] > svg { inline-size:var(--ui-item-icon-size); block-size:var(--ui-item-icon-size); }
[data-slot="item-media"][data-variant="image"] { inline-size:var(--ui-item-image-size); block-size:var(--ui-item-image-size); overflow:hidden; border-radius:var(--ui-item-image-radius); }
[data-slot="item-media"] > img { inline-size:100%; block-size:100%; object-fit:cover; }
[data-slot="item-content"] { display:flex; flex:1; flex-direction:column; min-inline-size:0; gap:var(--ui-item-content-gap); }
[data-slot="item-title"] { font-weight:var(--ui-font-weight-medium); overflow-wrap:anywhere; }
[data-slot="item-title"] > h3 { margin:0; font:inherit; }
[data-slot="item-description"] { margin:0; color:var(--ui-color-muted-foreground); overflow-wrap:anywhere; }
[data-slot="item-actions"] { display:flex; flex-wrap:wrap; align-items:center; gap:var(--ui-item-content-gap); }
[data-slot="item-header"],[data-slot="item-footer"] { display:flex; flex-basis:100%; align-items:center; justify-content:space-between; gap:var(--ui-item-content-gap); }
""",
    stories=item_stories,
    default=item_default,
    layout="Item maps all ten actual exports, with native 10/12px normal padding, 8/10px extra-small padding, 10px outer gap, 4px content gap, 10px corners, 40px/6px image geometry and 20px optional glyph. The source API additionally supports sm; an explicit 8px block/12px inline reference choice fills that size without claiming an unobserved native master. Three actual variant classes and three size classes bind presentation. Native sample width and fractional height are not hardcoded; text can wrap rather than clipping necessary information. ItemGroup supplies role=list but Item itself does not automatically supply listitem semantics: the caller does so for these default div rows. A whole-row native anchor fixture remains outside the list, has a real destination and omits nested actions. Default row actions are separate Buttons. ItemSeparator remains the composed nonfocusable horizontal separator and is hidden when merely decorative.",
    variants={
        "variant": {
            "prop": "variant",
            "classes": [
                "cn-item-variant-default",
                "cn-item-variant-outline",
                "cn-item-variant-muted",
            ],
        },
        "size": {
            "prop": "size",
            "classes": ["cn-item-size-default", "cn-item-size-sm", "cn-item-size-xs"],
        },
        "media": {
            "declaration": "ItemMedia",
            "prop": "variant",
            "attribute": "data-variant",
            "values": ["default", "icon", "image"],
        },
    },
    measurements=[
        {
            "sourceNodeId": "2118:8880",
            "observationPath": "layout,cornerRadius",
            "semanticTokens": [
                "components.item.paddingBlock",
                "components.item.paddingInline",
                "components.item.gap",
                "components.item.radius",
            ],
        },
        {
            "sourceNodeId": "2118:9767",
            "observationPath": "layout.padding",
            "semanticTokens": [
                "components.item.xsPaddingBlock",
                "components.item.xsPaddingInline",
            ],
        },
        {
            "sourceNodeId": "2089:4597",
            "observationPath": "width,cornerRadius",
            "semanticTokens": [
                "components.item.imageSize",
                "components.item.imageRadius",
            ],
        },
    ],
)
