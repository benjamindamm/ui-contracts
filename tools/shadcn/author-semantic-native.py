"""Native form and navigation components with actual source slot/class adapters."""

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
        "expectation": "Native element semantics, actual source part bindings and semantic layout/state values remain coherent; caller data and relationships stay explicit.",
    }


add_tokens(
    "textarea",
    {
        "minHeight": dim(
            observed("textarea", "1984:1853", "height"),
            "Native textarea minimum block size, not fixed content height.",
        ),
        "paddingBlock": dim(
            observed("textarea", "1984:1853", "layout.padding.0"),
            "Native textarea block padding.",
        ),
        "paddingInline": dim(
            observed("textarea", "1984:1853", "layout.padding.1"),
            "Native textarea inline padding.",
        ),
        "radius": dim(
            observed("textarea", "1984:1853", "cornerRadius.0"),
            "Native textarea corner.",
        ),
        "disabledOpacity": token(
            "number",
            0.5,
            "Source disabled:opacity-50 utility, matching native disabled presentation.",
        ),
    },
)


def textarea(value="", disabled=False, readonly=False, error=False, rtl=False):
    return (
        '<div data-part="textarea-field"><label for="notes" data-part="textarea-label">Project notes</label><textarea id="notes" name="notes" data-slot="textarea" placeholder="Add project notes" aria-describedby="notes-help'
        + (" notes-error" if error else "")
        + '"'
        + (" disabled" if disabled else "")
        + (" readonly" if readonly else "")
        + (' aria-invalid="true"' if error else "")
        + (' dir="rtl"' if rtl else "")
        + ">"
        + value
        + '</textarea><p id="notes-help">Include any follow-up actions.</p>'
        + ('<p id="notes-error">Describe the required next step.</p>' if error else "")
        + "</div>"
    )


author(
    "textarea",
    parts={
        "control": part(
            "Textarea",
            "textarea",
            "Actual native multiline control; no fabricated textbox role.",
        ),
        "field": {
            "kind": "element",
            "declaration": "Textarea",
            "selector": '[data-part="textarea-field"]',
            "description": "Explicit caller label/control/help arrangement.",
            "ownership": "caller composition",
        },
        "label": {
            "kind": "element",
            "declaration": "Textarea",
            "selector": '[data-part="textarea-label"]',
            "description": "Explicit native caller label association.",
            "ownership": "caller composition",
        },
    },
    css="""
[data-part="textarea-field"] { display:grid; gap:var(--ui-control-label-gap); min-inline-size:0; }
[data-part="textarea-label"] { font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); font-weight:var(--ui-font-weight-medium); color:var(--ui-color-foreground); }
[data-slot="textarea"] { box-sizing:border-box; inline-size:100%; min-inline-size:0; min-block-size:var(--ui-textarea-min-height); field-sizing:content; resize:vertical; padding:var(--ui-textarea-padding-block) var(--ui-textarea-padding-inline); border:var(--ui-border-width) solid var(--ui-color-input); border-radius:var(--ui-textarea-radius); background:var(--ui-color-background); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); font-weight:var(--ui-font-weight-normal); }
[data-slot="textarea"]::placeholder { color:var(--ui-color-muted-foreground); opacity:1; }
[data-slot="textarea"]:focus-visible { outline:0; border-color:var(--ui-color-ring); box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow); }
[data-slot="textarea"]:disabled { opacity:var(--ui-textarea-disabled-opacity); cursor:default; }
[data-slot="textarea"][aria-invalid="true"] { border-color:var(--ui-color-destructive); }
""",
    stories=[
        fixture("empty", textarea()),
        fixture(
            "filled",
            textarea("First line\nSecond line"),
            {"value": "First line\nSecond line"},
        ),
        fixture(
            "disabled",
            textarea("Locked", disabled=True),
            {"disabled": True},
            "disabled",
        ),
        fixture(
            "readonly", textarea("Read-only notes", readonly=True), {"readOnly": True}
        ),
        fixture("error", textarea(error=True), {"aria-invalid": True}, "invalid"),
        fixture(
            "focused",
            textarea(),
            {},
            "focused",
            [{"action": "focus", "part": "control", "keyboard": True}],
        ),
        fixture("rtl", textarea("ملاحظات المشروع", rtl=True), {"dir": "rtl"}),
    ],
    default=textarea(),
    layout="Textarea is the actual native textarea export. Native 64px minimum height, 8/10px padding and 10px corners become semantic roles; the 360px sample width does not become a runtime constraint. Source field-sizing-content is represented directly, with a minimum-height fallback and native vertical resizing. Content can grow instead of clipping to a specimen height. Native label/help/error IDs are caller decisions, while readOnly, disabled, multiline value/selection/IME and native events remain browser-owned. Readonly stays focusable and selectable; disabled prevents user edits and is skipped in Tab order. Invalid styling supplements a linked readable error and does not invent validation.",
    variants={
        "disabled": {"prop": "disabled", "nativeAttribute": "disabled"},
        "readOnly": {"prop": "readOnly", "nativeAttribute": "readonly"},
        "invalid": {"nativeAttribute": "aria-invalid", "callerValidation": True},
    },
    measurements=[
        {
            "sourceNodeId": "1984:1853",
            "observationPath": "height,layout.padding,cornerRadius",
            "semanticTokens": [
                "components.textarea.minHeight",
                "components.textarea.paddingBlock",
                "components.textarea.paddingInline",
                "components.textarea.radius",
            ],
        }
    ],
)

add_tokens(
    "native-select",
    {
        "height": dim(
            observed("native-select", "2172:936", "height"),
            "Native single select36px height.",
        ),
        "smallHeight": dim(
            32,
            "Explicit compact reference for source sm API; no distinct native sm master is identified.",
        ),
        "insetBlock": dim(
            observed("native-select", "2172:936", "layout.padding.0"),
            "Native outer-edge-to-content block inset, including CSS border.",
        ),
        "insetInline": dim(
            observed("native-select", "2172:936", "layout.padding.1"),
            "Native outer-edge-to-content inline inset.",
        ),
        "gap": dim(
            observed("native-select", "2172:936", "layout.gap"),
            "Native text/chevron separation.",
        ),
        "radius": dim(
            observed("native-select", "2172:936", "cornerRadius.0"),
            "Native select corner.",
        ),
        "iconSize": dim(
            16, "Source chevron reference role matching adjacent native control icons."
        ),
        "disabledOpacity": token(
            "number", 0.5, "Actual wrapper has-select:disabled opacity50 utility."
        ),
    },
)


def native_select(
    size="default", disabled=False, error=False, multiple=False, rtl=False
):
    return (
        '<label for="region">Region</label><div data-slot="native-select-wrapper" data-size="'
        + size
        + '"'
        + "><select"
        + (' dir="rtl"' if rtl else "")
        + ' id="region" name="region" data-slot="native-select" data-size="'
        + size
        + '" aria-describedby="region-help'
        + (" region-error" if error else "")
        + '"'
        + (" disabled" if disabled else "")
        + (' aria-invalid="true"' if error else "")
        + (" multiple" if multiple else "")
        + '><optgroup data-slot="native-select-optgroup" label="Europe"><option data-slot="native-select-option" value="ch" selected>Switzerland</option><option data-slot="native-select-option" value="at"'
        + (" selected" if multiple else "")
        + '>Austria</option><option data-slot="native-select-option" value="de" disabled>Germany (unavailable)</option></optgroup><option data-slot="native-select-option" value="us">United States</option></select><svg data-slot="native-select-icon" aria-hidden="true" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor"/></svg></div><p id="region-help">Choose an available region.</p>'
        + ('<p id="region-error">Choose a valid region.</p>' if error else "")
    )


author(
    "native-select",
    parts={
        "wrapper": part(
            "NativeSelect",
            "native-select-wrapper",
            "Actual div owns className and visual size.",
        ),
        "control": part(
            "NativeSelect",
            "native-select",
            "Actual native select; platform owns popup/multiple selection.",
        ),
        "icon": part(
            "NativeSelect", "native-select-icon", "Actual aria-hidden chevron SVG."
        ),
        "option": part(
            "NativeSelectOption",
            "native-select-option",
            "Actual native option; disabled options remain native.",
        ),
        "option-group": part(
            "NativeSelectOptGroup",
            "native-select-optgroup",
            "Actual labelled native optgroup.",
        ),
    },
    css="""
[data-slot="native-select-wrapper"] { position:relative; inline-size:fit-content; max-inline-size:100%; min-inline-size:0; }
[data-slot="native-select-wrapper"]:has(> select[dir="rtl"]) { direction:rtl; }
[data-slot="native-select-wrapper"]:has(> select[dir="ltr"]) { direction:ltr; }
[data-slot="native-select"] { box-sizing:border-box; appearance:none; inline-size:100%; max-inline-size:100%; min-inline-size:0; min-block-size:var(--ui-native-select-height); padding-block:calc(var(--ui-native-select-inset-block) - var(--ui-border-width)); padding-inline-start:calc(var(--ui-native-select-inset-inline) - var(--ui-border-width)); padding-inline-end:calc(var(--ui-native-select-inset-inline) + var(--ui-native-select-icon-size) + var(--ui-native-select-gap) - var(--ui-border-width)); border:var(--ui-border-width) solid var(--ui-color-input); border-radius:var(--ui-native-select-radius); background:var(--ui-color-background); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); }
[data-slot="native-select"][data-size="sm"] { min-block-size:var(--ui-native-select-small-height); padding-block:calc((var(--ui-native-select-small-height) - var(--ui-line-height-body)) / 2 - var(--ui-border-width)); }
[data-slot="native-select-icon"] { position:absolute; pointer-events:none; inline-size:var(--ui-native-select-icon-size); block-size:var(--ui-native-select-icon-size); inset-inline-end:var(--ui-native-select-inset-inline); inset-block-start:50%; transform:translateY(-50%); color:var(--ui-color-muted-foreground); }
[data-slot="native-select"]:focus-visible { outline:0; border-color:var(--ui-color-ring); box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow); }
[data-slot="native-select-wrapper"]:has(> select:disabled) { opacity:var(--ui-native-select-disabled-opacity); }
[data-slot="native-select"][aria-invalid="true"] { border-color:var(--ui-color-destructive); }
[data-slot="native-select"][multiple] { appearance:auto; block-size:auto; padding-inline:calc(var(--ui-native-select-inset-inline) - var(--ui-border-width)); }
[data-slot="native-select"][multiple] + [data-slot="native-select-icon"] { display:none; }
[data-slot="native-select-option"],[data-slot="native-select-optgroup"] { background:Canvas; color:CanvasText; }
[data-slot="native-select"][multiple] [data-slot="native-select-option"]:checked { background:Highlight; color:HighlightText; }
""",
    stories=[
        fixture("native-single", native_select()),
        fixture("small", native_select("sm"), {"size": "sm"}),
        fixture(
            "disabled", native_select(disabled=True), {"disabled": True}, "disabled"
        ),
        fixture(
            "invalid", native_select(error=True), {"aria-invalid": True}, "invalid"
        ),
        fixture(
            "multiple",
            native_select(multiple=True),
            {"multiple": True, "value": ["ch", "at"]},
        ),
        fixture(
            "focused",
            native_select(),
            {},
            "focused",
            [{"action": "focus", "part": "control", "keyboard": True}],
        ),
        fixture("rtl", native_select(rtl=True), {"dir": "rtl"}),
        fixture(
            "explicit-ltr",
            native_select().replace("<select id=", '<select dir="ltr" id='),
            {"dir": "ltr"},
        ),
    ],
    default=native_select(),
    layout="NativeSelect maps all five actual parts across three exports. ClassName belongs to the wrapper; source size=sm/default is a visual API and never a native numeric select size attribute. Native 36px height, 8px outer block inset, 10px inline inset, 8px gap and 8px corner are retained. CSS padding subtracts its included1px border so the outer-edge-to-text inset stays faithful without inflating height to38px. The reference explicitly selects32px for the source-supported compact size, with no invented native sm observation. Width is content-dependent and capped by the host. Source dir is forwarded only to the select, so the wrapper derives explicit direction from that actual child attribute; logical chevron position stays aligned even under the opposite surrounding direction. Multiple remains a true native multiple select with intrinsic platform height and no misleading single-select chevron. Option/optgroup Canvas/CanvasText follows the source system-color utility; multiple selected options explicitly retain system Highlight/HighlightText so that utility cannot erase the visible selection. Native labels, selected values, disabled options, popup/typeahead/modifiers and events remain platform-owned; no fake ARIA listbox or selection events are introduced.",
    variants={
        "size": {"prop": "size", "attribute": "data-size", "values": ["default", "sm"]},
        "multiple": {"prop": "multiple", "nativeAttribute": "multiple"},
        "disabled": {"prop": "disabled", "nativeAttribute": "disabled"},
    },
    measurements=[
        {
            "sourceNodeId": "2172:936",
            "observationPath": "height,layout.padding,layout.gap,cornerRadius",
            "semanticTokens": [
                "components.native-select.height",
                "components.native-select.insetBlock",
                "components.native-select.insetInline",
                "components.native-select.gap",
                "components.native-select.radius",
            ],
        }
    ],
)

add_tokens(
    "breadcrumb",
    {
        "itemGap": dim(
            observed("breadcrumb", "2198:2514", "layout.gap"),
            "Native item content spacing.",
        ),
        "listGap": dim(
            8, "Explicit reference spacing between wrapped breadcrumb parts."
        ),
        "iconSize": dim(
            observed("breadcrumb", "2198:2611", "width"),
            "Native breadcrumb separator glyph.",
        ),
    },
)
chevron = '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="m9 5 7 7-7 7" fill="none" stroke="currentColor"/></svg>'
dots = '<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/></svg>'


def breadcrumb(ellipsis=False, rtl=False):
    return (
        '<nav data-slot="breadcrumb" aria-label="Project hierarchy"'
        + (' dir="rtl"' if rtl else "")
        + '><ol data-slot="breadcrumb-list"><li data-slot="breadcrumb-item"><a data-slot="breadcrumb-link" href="#home">Home</a></li><li data-slot="breadcrumb-separator" role="presentation" aria-hidden="true">'
        + chevron
        + "</li>"
        + (
            '<li data-slot="breadcrumb-item"><span data-slot="breadcrumb-ellipsis" role="presentation" aria-hidden="true">'
            + dots
            + '<span class="sr-only">More</span></span></li><li data-slot="breadcrumb-separator" role="presentation" aria-hidden="true">'
            + chevron
            + "</li>"
            if ellipsis
            else ""
        )
        + '<li data-slot="breadcrumb-item"><a data-slot="breadcrumb-link" href="#projects">Projects</a></li><li data-slot="breadcrumb-separator" role="presentation" aria-hidden="true">'
        + chevron
        + '</li><li data-slot="breadcrumb-item"><span data-slot="breadcrumb-page" role="link" aria-disabled="true" aria-current="page">Annual report</span></li></ol></nav>'
        + (
            '<p>Full hierarchy: <a href="#workspace">Workspace</a>, <a href="#projects">Projects</a>, Annual report.</p>'
            if ellipsis
            else ""
        )
        + '<section id="home"><h2>Home destination</h2></section><section id="projects"><h2>Projects destination</h2></section><section id="workspace"><h2>Workspace destination</h2></section>'
    )


author(
    "breadcrumb",
    parts={
        k: part(d, s, t)
        for k, d, s, t in [
            (
                "navigation",
                "Breadcrumb",
                "breadcrumb",
                "Actual named nav; caller can localize its label.",
            ),
            (
                "list",
                "BreadcrumbList",
                "breadcrumb-list",
                "Actual wrapping ordered hierarchy list.",
            ),
            ("item", "BreadcrumbItem", "breadcrumb-item", "Actual native list item."),
            (
                "link",
                "BreadcrumbLink",
                "breadcrumb-link",
                "Actual native ancestor anchor with real destination.",
            ),
            (
                "page",
                "BreadcrumbPage",
                "breadcrumb-page",
                "Actual nonfocusable current-page span with source role=link/aria-disabled/page.",
            ),
            (
                "separator",
                "BreadcrumbSeparator",
                "breadcrumb-separator",
                "Actual hidden presentation list item and separator glyph.",
            ),
            (
                "ellipsis",
                "BreadcrumbEllipsis",
                "breadcrumb-ellipsis",
                "Actual hidden presentation span; no automatic overflow action.",
            ),
        ]
    },
    css="""
[data-slot="breadcrumb"] { min-inline-size:0; color:var(--ui-color-muted-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); }
[data-slot="breadcrumb-list"] { display:flex; flex-wrap:wrap; align-items:center; gap:var(--ui-breadcrumb-list-gap); margin:0; padding:0; list-style:none; overflow-wrap:anywhere; }
[data-slot="breadcrumb-item"] { display:inline-flex; align-items:center; gap:var(--ui-breadcrumb-item-gap); min-inline-size:0; }
[data-slot="breadcrumb-link"] { color:inherit; text-decoration:none; }
[data-slot="breadcrumb-link"]:hover { color:var(--ui-color-foreground); text-decoration:underline; }
[data-slot="breadcrumb-link"]:focus-visible { outline:var(--ui-focus-width) solid var(--ui-color-ring); outline-offset:var(--ui-focus-width); }
[data-slot="breadcrumb-page"] { color:var(--ui-color-foreground); font-weight:var(--ui-font-weight-medium); }
[data-slot="breadcrumb-separator"],[data-slot="breadcrumb-ellipsis"] { display:inline-flex; flex:none; align-items:center; justify-content:center; }
[data-slot="breadcrumb-separator"] > svg,[data-slot="breadcrumb-ellipsis"] > svg { inline-size:var(--ui-breadcrumb-icon-size); block-size:var(--ui-breadcrumb-icon-size); }
[data-slot="breadcrumb"][dir="rtl"] [data-slot="breadcrumb-separator"] > svg { transform:scaleX(-1); }
[data-slot="breadcrumb-ellipsis"] > .sr-only { position:absolute; inline-size:1px; block-size:1px; margin:-1px; overflow:hidden; clip-path:inset(50%); white-space:nowrap; }
""",
    stories=[
        fixture("hierarchy", breadcrumb()),
        fixture("ellipsis-with-full-alternative", breadcrumb(True)),
        fixture(
            "ancestor-hover",
            breadcrumb(),
            {},
            "hovered",
            [{"action": "hover", "part": "link"}],
        ),
        fixture(
            "ancestor-focus",
            breadcrumb(),
            {},
            "focused",
            [{"action": "focus", "part": "link", "keyboard": True}],
        ),
        fixture("rtl", breadcrumb(rtl=True), {"dir": "rtl"}),
    ],
    default=breadcrumb(True),
    layout="Breadcrumb binds all seven actual exports. Native14px separator glyphs and4px item gap are retained, with an explicit8px wrapping-list reference gap and shared14/20px typography. Ancestors are real href anchors; the actual current-page wrapper is a nonfocusable span with role=link, aria-disabled=true and aria-current=page, preserved rather than silently rewritten. Native presentation separators and ellipsis are hidden from accessibility. Ellipsis is not a disclosure control: this concrete fixture supplies the full hierarchy as alternative links below, instead of inventing an overflow API or hiding essential destinations. Caller can separately compose a real menu if desired. RTL fixtures explicitly set dir on Root and mirror chevrons; logical wrapping remains fluid.",
    measurements=[
        {
            "sourceNodeId": "2198:2514",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.breadcrumb.itemGap"],
        },
        {
            "sourceNodeId": "2198:2611",
            "observationPath": "width",
            "semanticTokens": ["components.breadcrumb.iconSize"],
        },
    ],
)

add_tokens(
    "pagination",
    {
        "gap": dim(
            observed("pagination", "2074:1052", "layout.gap"),
            "Native adjacent page-action gap.",
        ),
        "itemSize": dim(
            observed("pagination", "2074:1053", "height"),
            "Native square page-action size.",
        ),
        "iconSize": dim(
            16, "Explicit icon role matching actual composed Button glyphs."
        ),
    },
)


def page_action(page, active=False, kind=None):
    classes = (
        "cn-button cn-button-variant-"
        + ("outline" if active else "ghost")
        + " cn-button-size-"
        + ("default" if kind else "icon")
        + " cn-pagination-link"
        + (" cn-pagination-" + kind if kind else "")
    )
    label = (
        (
            ' aria-label="Go to '
            + ("previous" if kind == "previous" else "next")
            + ' page"'
        )
        if kind
        else ""
    )
    body = (
        (
            chevron.replace("m9 5 7 7-7 7", "m15 5-7 7 7 7")
            + '<span class="cn-pagination-previous-text">Previous</span>'
        )
        if kind == "previous"
        else (
            '<span class="cn-pagination-next-text">Next</span>' + chevron
            if kind == "next"
            else str(page)
        )
    )
    return (
        '<li data-slot="pagination-item"><a data-slot="pagination-link" role="button" tabindex="0" href="#page-'
        + str(page)
        + '" class="'
        + classes
        + '"'
        + label
        + (
            ' aria-current="page" data-active="true"'
            if active
            else ' data-active="false"'
        )
        + ">"
        + body
        + "</a></li>"
    )


def pagination(current=2, rtl=False):
    return (
        '<nav role="navigation" aria-label="pagination" data-slot="pagination"'
        + (' dir="rtl"' if rtl else "")
        + '><ul data-slot="pagination-content">'
        + (page_action(current - 1, kind="previous") if current > 1 else "")
        + "".join(page_action(i, current == i) for i in [1, 2, 3])
        + '<li data-slot="pagination-item"><span data-slot="pagination-ellipsis" aria-hidden="true">'
        + dots
        + '<span class="sr-only">More pages</span></span></li>'
        + (page_action(current + 1, kind="next") if current < 3 else "")
        + "</ul></nav>"
        + "".join(
            '<section id="page-' + str(i) + '"><h2>Page ' + str(i) + "</h2></section>"
            for i in [1, 2, 3]
        )
    )


pagination_parts = {
    k: part(d, s, t)
    for k, d, s, t in [
        ("navigation", "Pagination", "pagination", "Actual named navigation surface."),
        (
            "list",
            "PaginationContent",
            "pagination-content",
            "Actual native unordered action list.",
        ),
        ("item", "PaginationItem", "pagination-item", "Actual native list item."),
        (
            "link",
            "PaginationLink",
            "pagination-link",
            "Actual Button-rendered anchor: selected primitive exposes role=button and Space activation.",
        ),
        (
            "ellipsis",
            "PaginationEllipsis",
            "pagination-ellipsis",
            "Actual hidden omitted-page glyph, not an action.",
        ),
    ]
}
pagination_parts.update(
    {
        "previous": {
            "kind": "element",
            "declaration": "PaginationPrevious",
            "selector": ".cn-pagination-previous",
            "description": "Actual previous-page anchor distinguished by its source class.",
        },
        "next": {
            "kind": "element",
            "declaration": "PaginationNext",
            "selector": ".cn-pagination-next",
            "description": "Actual next-page anchor distinguished by its source class.",
        },
    }
)
author(
    "pagination",
    parts=pagination_parts,
    css="""
@import "../button/layout.css";
[data-slot="pagination"] { display:flex; justify-content:center; min-inline-size:0; inline-size:100%; font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); }
[data-slot="pagination-content"] { display:flex; flex-wrap:wrap; align-items:center; justify-content:center; gap:var(--ui-pagination-gap); margin:0; padding:0; list-style:none; }
[data-slot="pagination-item"] { display:flex; align-items:center; }
[data-slot="pagination-link"] { flex:none; }
[data-slot="pagination-ellipsis"] { position:relative; display:flex; align-items:center; justify-content:center; inline-size:var(--ui-pagination-item-size); block-size:var(--ui-pagination-item-size); }
[data-slot="pagination-ellipsis"] > svg { inline-size:var(--ui-pagination-icon-size); block-size:var(--ui-pagination-icon-size); }
[data-slot="pagination-ellipsis"] > .sr-only { position:absolute; inline-size:1px; block-size:1px; margin:-1px; overflow:hidden; clip-path:inset(50%); white-space:nowrap; }
.cn-pagination-previous,.cn-pagination-next { gap:var(--ui-pagination-gap); }
[data-slot="pagination"][dir="rtl"] .cn-pagination-previous > svg,[data-slot="pagination"][dir="rtl"] .cn-pagination-next > svg { transform:scaleX(-1); }
@media(max-width:40rem) { .cn-pagination-previous-text,.cn-pagination-next-text { display:none; } }
""",
    stories=[
        fixture("middle-page", pagination()),
        fixture("first-boundary", pagination(1), {"currentPage": 1}),
        fixture("last-boundary", pagination(3), {"currentPage": 3}),
        fixture("rtl", pagination(rtl=True), {"dir": "rtl"}),
    ],
    default=pagination(),
    layout="Pagination binds all seven actual exports and explicitly imports its real Button styling dependency. Native32px square page actions and2px gap are retained; destination wording does not become fixed previous/next widths. The selected pinned Button primitive renders these anchors with role=button and tabindex=0 because nativeButton=false, and intentionally supplies Space activation while Enter uses native href activation. The reference faithfully describes page actions backed by href, rather than incorrectly claiming plain link roles or Enter-only behavior. isActive supplies aria-current=page, data-active and the source outline variant; it does not change a stored page index. Previous/Next text and accessible names are caller-localizable; the reference follows the source hide/show text recipe at explicit40rem. Unavailable boundary actions are omitted, not fake-disabled anchors. Ellipsis remains hidden and does not imply a menu. All page computation, routing/fetching and isActive updates remain caller-owned.",
    variants={
        "active": {
            "declaration": "PaginationLink",
            "prop": "isActive",
            "attribute": "data-active",
        },
        "size": {
            "declaration": "PaginationLink",
            "prop": "size",
            "dependency": "Button",
        },
    },
    measurements=[
        {
            "sourceNodeId": "2074:1052",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.pagination.gap"],
        },
        {
            "sourceNodeId": "2074:1053",
            "observationPath": "height",
            "semanticTokens": ["components.pagination.itemSize"],
        },
    ],
)
# Correct prior prose against the actual selected primitive, without modifying
# pinned source bytes or pretending that a Button-rendered anchor is a plain link.
f = LIB / "components/pagination"
u = read(f / "ux.json")
r = read(f / "accessibility.rules.json")
actual = "Selected Base UI1.9 Button nativeButton=false supplies role=button and tabindex=0 on the source href anchor. Space activates on keyup; Enter uses native link activation. Modified pointer clicks still carry native href/modifiers. There is no roving arrow selection or automatic page state."
u["sourceRule"] = (
    u["sourceRule"] + " " + actual if actual not in u["sourceRule"] else u["sourceRule"]
)
u["keyboardAndFocus"] = (
    actual
    + " The caller omits unavailable boundary actions and owns router cancellation/isActive updates."
)
u["updatesAndDescendants"] = u["sourceRule"] + " " + u["keyboardAndFocus"]
r["sourceRule"] = u["sourceRule"]
r["keyboard"] = u["keyboardAndFocus"]
write(f / "ux.json", u)
write(f / "accessibility.rules.json", r)
record = read(f / "validation/completeness.json")
profile = read(ROOT / "tools/completeness/profiles.json")["profiles"][
    record["profile"]
]["requirements"]
for requirement in profile:
    if requirement["domain"] == "ux":
        for e in record["requirements"][requirement["id"]].get("evidence", []):
            e["sha256"] = sha(f / "ux.json")
write(f / "validation/completeness.json", record)

add_tokens(
    "button-group",
    {
        "textInset": dim(
            10, "Explicit text-addon inset aligned with actual default Button padding."
        ),
        "textRadius": dim(
            observed("button-group", "1882:3988", "cornerRadius.0"),
            "Native default grouped-button outer corner reused for text chrome.",
        ),
    },
)


def grouped(
    orientation="horizontal", default=False, text=False, disabled=False, rtl=False
):
    button = (
        lambda name: '<button type="button" data-slot="button" class="cn-button cn-button-variant-outline cn-button-size-default"'
        + (" disabled data-disabled" if disabled else "")
        + ">"
        + name
        + "</button>"
    )
    prefix = '<div data-slot="button-group-text">Report</div>' if text else ""
    return (
        '<div data-slot="button-group" role="group" aria-label="Report actions" class="cn-button-group cn-button-group-orientation-'
        + orientation
        + '"'
        + ("" if default else ' data-orientation="' + orientation + '"')
        + (' dir="rtl"' if rtl else "")
        + ">"
        + prefix
        + button("Save report")
        + '<div data-slot="button-group-separator" data-orientation="'
        + ("vertical" if orientation == "horizontal" else "horizontal")
        + '" role="separator" aria-orientation="'
        + ("vertical" if orientation == "horizontal" else "horizontal")
        + '"></div>'
        + button("Export report")
        + "</div>"
    )


author(
    "button-group",
    parts={
        "group": part(
            "ButtonGroup",
            "button-group",
            "Actual named role=group, not an automatic toolbar/selection controller.",
        ),
        "text": part(
            "ButtonGroupText",
            "button-group-text",
            "Actual useRender text addon or explicit native override.",
        ),
        "separator": part(
            "ButtonGroupSeparator",
            "button-group-separator",
            "Actual composed Separator with independent orientation.",
        ),
        "action": {
            "kind": "element",
            "declaration": "ButtonGroup",
            "selector": '[data-slot="button-group"] > button',
            "description": "Explicit caller native Button children, with their own focus/actions.",
            "ownership": "caller composition",
        },
    },
    css="""
@import "../button/layout.css";
[data-slot="button-group"] { display:flex; align-items:stretch; inline-size:fit-content; max-inline-size:100%; min-inline-size:0; }
.cn-button-group-orientation-horizontal { flex-direction:row; }
.cn-button-group-orientation-vertical { flex-direction:column; }
.cn-button-group-orientation-horizontal > :not(:last-child) { border-start-end-radius:0; border-end-end-radius:0; }
.cn-button-group-orientation-horizontal > :not(:first-child) { border-inline-start:0; border-start-start-radius:0; border-end-start-radius:0; }
.cn-button-group-orientation-vertical > :not(:last-child) { border-end-start-radius:0; border-end-end-radius:0; }
.cn-button-group-orientation-vertical > :not(:first-child) { border-block-start:0; border-start-start-radius:0; border-start-end-radius:0; }
[data-slot="button-group"] > :focus-visible { position:relative; z-index:1; }
[data-slot="button-group-text"] { display:flex; align-items:center; min-inline-size:0; padding-inline:var(--ui-button-group-text-inset); border:var(--ui-border-width) solid var(--ui-color-border); border-radius:var(--ui-button-group-text-radius); background:var(--ui-color-muted); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); overflow-wrap:anywhere; }
[data-slot="button-group-separator"] { flex:none; align-self:stretch; background:var(--ui-color-border); }
[data-slot="button-group-separator"][data-orientation="vertical"] { inline-size:var(--ui-border-width); }
[data-slot="button-group-separator"][data-orientation="horizontal"] { block-size:var(--ui-border-width); }
""",
    stories=[
        fixture("implicit-default", grouped(default=True)),
        fixture(
            "horizontal-with-text", grouped(text=True), {"orientation": "horizontal"}
        ),
        fixture("vertical", grouped("vertical"), {"orientation": "vertical"}),
        fixture(
            "disabled-descendants",
            grouped(disabled=True),
            {"buttonsDisabled": True},
            "disabled",
        ),
        fixture(
            "focus",
            grouped(text=True),
            {},
            "focused",
            [{"action": "focus", "part": "action", "keyboard": True}],
        ),
        fixture("rtl", grouped(rtl=True), {"dir": "rtl"}),
    ],
    default=grouped(text=True),
    layout="ButtonGroup maps all three actual exports and imports its real Button styling dependency. Native grouped-button outer corners come from the measured10px default master; connected edges are logical rather than tied to specimen position labels. The source default horizontal CVA class exists even when data-orientation is omitted, so CSS follows actual orientation classes. Source Separator1.9 uses data-orientation, not the data-horizontal/data-vertical utility names left in the pinned wrapper. Text addon chrome is an explicit reference with intrinsic height stretched to adjacent buttons and10px inset; no fake Group size prop is added. Buttons retain their own sizes, states and keyboard/focus semantics. The group has no roving tabindex, toolbar role, group disabled state or selection API. Callers name the group and disable individual children; logical connected corners support explicit RTL.",
    variants={
        "orientation": {
            "prop": "orientation",
            "classes": [
                "cn-button-group-orientation-horizontal",
                "cn-button-group-orientation-vertical",
            ],
            "attributeMayBeOmittedForDefault": True,
        }
    },
    measurements=[
        {
            "sourceNodeId": "1882:3988",
            "observationPath": "cornerRadius",
            "semanticTokens": ["components.button-group.textRadius"],
            "decision": "Use native default connected corner; widths remain child content-dependent.",
        }
    ],
)

add_tokens(
    "input-group",
    {
        "height": dim(
            observed("input-group", "2160:1323", "height"),
            "Native input-group outer height.",
        ),
        "radius": dim(
            observed("input-group", "2160:1323", "cornerRadius.0"),
            "Native input-group corner.",
        ),
        "addonInset": dim(
            observed("input-group", "2159:1927", "layout.padding.3"),
            "Native outer addon inline inset; CSS border is included.",
        ),
        "gap": dim(
            observed("input-group", "2159:1927", "layout.gap"),
            "Native addon content gap.",
        ),
        "controlInset": dim(
            8, "Reference control inline inset matching native control/addon metric."
        ),
        "controlBlockInset": dim(
            4,
            "Reference inner native Input block inset with centered32px group chrome.",
        ),
        "buttonXsHeight": dim(
            observed("input-group", "2159:2506", "height"), "Native xs action24px."
        ),
        "buttonSmHeight": dim(
            28, "Source sm action reference matching actual Button sm dependency."
        ),
        "disabledOpacity": token(
            "number",
            0.5,
            "Explicit disabled-control group presentation; disabled logic remains with native descendants.",
        ),
    },
)


def input_group(
    align="inline-start", textarea=False, error=False, disabled=False, buttonSize="xs"
):
    control = (
        (
            '<textarea id="query" data-slot="input-group-control" class="cn-textarea cn-input-group-textarea"'
            if textarea
            else '<input id="query" type="text" data-slot="input-group-control" class="cn-input cn-input-group-input"'
        )
        + ' aria-describedby="query-help'
        + (" query-error" if error else "")
        + '"'
        + (' aria-invalid="true"' if error else "")
        + (" disabled" if disabled else "")
        + (">Project notes</textarea>" if textarea else ' value="Annual report">')
    )
    action = (
        '<button type="button" data-slot="button" data-size="'
        + buttonSize
        + '" class="cn-button cn-button-variant-ghost cn-button-size-default cn-input-group-button cn-input-group-button-size-'
        + buttonSize
        + '"'
        + (" disabled data-disabled" if disabled else "")
        + (' aria-label="Clear search"' if buttonSize.startswith("icon") else "")
        + ">"
        + (
            '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="m6 6 12 12M18 6 6 18" stroke="currentColor"/></svg>'
            if buttonSize.startswith("icon")
            else "Clear search"
        )
        + "</button>"
    )
    return (
        '<label data-part="input-group-label" for="query">Search reports</label><div role="group" aria-label="Report search" data-slot="input-group"><div role="group" data-slot="input-group-addon" data-align="'
        + align
        + '" class="cn-input-group-addon cn-input-group-addon-align-'
        + align
        + '"><span class="cn-input-group-text">Find</span></div>'
        + control
        + '<div role="group" data-slot="input-group-addon" data-align="inline-end" class="cn-input-group-addon cn-input-group-addon-align-inline-end">'
        + action
        + '</div></div><span id="query-help">Enter a report title.</span>'
        + ('<p id="query-error">Enter a valid report title.</p>' if error else "")
    )


input_parts = {
    "group": part(
        "InputGroup", "input-group", "Actual role=group chrome; caller names it."
    ),
    "addon": part(
        "InputGroupAddon",
        "input-group-addon",
        "Actual alignment-controlled addon; default pointer behavior focuses input only.",
    ),
    "input": {
        "kind": "element",
        "declaration": "InputGroupInput",
        "selector": '[data-slot="input-group-control"].cn-input-group-input',
        "description": "Actual composed Input; class distinguishes shared control slot.",
    },
    "textarea": {
        "kind": "element",
        "declaration": "InputGroupTextarea",
        "selector": '[data-slot="input-group-control"].cn-input-group-textarea',
        "description": "Actual composed Textarea; same slot, distinct source class.",
    },
    "button": {
        "kind": "element",
        "declaration": "InputGroupButton",
        "selector": ".cn-input-group-button",
        "description": "Actual composed Button remains data-slot=button; stable source class binds custom group sizes.",
    },
    "text": {
        "kind": "element",
        "declaration": "InputGroupText",
        "selector": ".cn-input-group-text",
        "description": "Actual span has no data-slot; stable source class is authoritative.",
    },
    "label": {
        "kind": "element",
        "declaration": "InputGroup",
        "selector": '[data-part="input-group-label"]',
        "description": "Explicit caller native label, not automatic InputGroupText behavior.",
        "ownership": "caller composition",
    },
}
input_stories = [
    fixture("inline", input_group()),
    fixture(
        "textarea",
        input_group("block-start", True),
        {"control": "textarea", "align": "block-start"},
    ),
    fixture("block-end", input_group("block-end"), {"align": "block-end"}),
    fixture("inline-end", input_group("inline-end"), {"align": "inline-end"}),
    fixture("invalid", input_group(error=True), {"controlInvalid": True}, "invalid"),
    fixture(
        "disabled", input_group(disabled=True), {"controlDisabled": True}, "disabled"
    ),
    fixture(
        "focus",
        input_group(),
        {},
        "focused",
        [{"action": "focus", "part": "input", "keyboard": True}],
    ),
]
for size in ["sm", "icon-xs", "icon-sm"]:
    input_stories.append(
        fixture("button-" + size, input_group(buttonSize=size), {"buttonSize": size})
    )
author(
    "input-group",
    parts=input_parts,
    css="""
@import "../button/layout.css";
[data-part="input-group-label"] { display:block; color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); font-weight:var(--ui-font-weight-medium); }
[data-slot="input-group"] { box-sizing:border-box; position:relative; display:flex; flex-wrap:wrap; align-items:center; min-inline-size:0; inline-size:100%; min-block-size:var(--ui-input-group-height); border:var(--ui-border-width) solid var(--ui-color-input); border-radius:var(--ui-input-group-radius); background:var(--ui-color-background); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); }
[data-slot="input-group-control"] { box-sizing:border-box; flex:1; min-inline-size:0; min-block-size:calc(var(--ui-input-group-height) - 2 * var(--ui-border-width)); padding:var(--ui-input-group-control-block-inset) var(--ui-input-group-control-inset); border:0; border-radius:inherit; outline:0; box-shadow:none; background:transparent; color:inherit; font:inherit; }
[data-slot="input-group-control"]::placeholder { color:var(--ui-color-muted-foreground); opacity:1; }
textarea[data-slot="input-group-control"] { min-block-size:var(--ui-textarea-min-height); field-sizing:content; resize:none; }
[data-slot="input-group-addon"] { display:flex; flex:none; align-self:stretch; align-items:center; justify-content:center; min-inline-size:0; min-block-size:calc(var(--ui-input-group-height) - 2 * var(--ui-border-width)); gap:var(--ui-input-group-gap); cursor:text; }
[data-slot="input-group-addon"][data-align="inline-start"] { order:-1; padding-inline-start:calc(var(--ui-input-group-addon-inset) - var(--ui-border-width)); }
[data-slot="input-group-addon"][data-align="inline-end"] { order:1; padding-inline-end:calc(var(--ui-input-group-addon-inset) - var(--ui-border-width)); }
[data-slot="input-group-addon"][data-align="block-start"],[data-slot="input-group-addon"][data-align="block-end"] { flex-basis:100%; inline-size:100%; justify-content:flex-start; padding-inline:calc(var(--ui-input-group-addon-inset) - var(--ui-border-width)); }
[data-slot="input-group-addon"][data-align="block-start"] { order:-1; }
[data-slot="input-group-addon"][data-align="block-end"] { order:1; }
.cn-input-group-text { display:flex; align-items:center; color:var(--ui-color-muted-foreground); font:inherit; }
[data-slot="input-group-addon"] .cn-input-group-text { font-weight:var(--ui-font-weight-medium); }
.cn-input-group-button { flex:none; box-shadow:none; border-radius:var(--ui-button-radius-sm); }
.cn-input-group-button-size-xs,.cn-input-group-button-size-icon-xs { min-block-size:var(--ui-input-group-button-xs-height); font-size:var(--ui-button-font-size-small); line-height:var(--ui-button-line-height-small); padding-inline:var(--ui-button-padding-xs); }
.cn-input-group-button-size-sm,.cn-input-group-button-size-icon-sm { min-block-size:var(--ui-input-group-button-sm-height); }
.cn-input-group-button-size-icon-xs { inline-size:var(--ui-input-group-button-xs-height); padding:0; }
.cn-input-group-button-size-icon-sm { inline-size:var(--ui-input-group-button-sm-height); padding:0; }
[data-slot="input-group"]:focus-within { border-color:var(--ui-color-ring); box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow); }
[data-slot="input-group"]:has(> [data-slot="input-group-control"][aria-invalid="true"]) { border-color:var(--ui-color-destructive); }
[data-slot="input-group"]:has(> [data-slot="input-group-control"]:disabled) { opacity:var(--ui-input-group-disabled-opacity); }
""",
    stories=input_stories,
    default=input_group(error=True),
    layout="InputGroup maps six actual exports plus an explicit caller label. InputGroupText has no data-slot; Input/InputGroupTextarea share input-group-control, and actual cn-input-group-input/cn-input-group-textarea classes distinguish identity. InputGroupButton stays data-slot=button and carries cn-input-group-button plus custom size classes; it does not forward its size to Button, so the adapter explicitly maps the source group size classes while importing real Button styling. Native32px outer height,10px corners,8px addon inset/gap and24px xs action are retained. Flex control width with min-inline-size=0 replaces overspecified per-instance widths. Text addons center inside chrome so their native6px outer text inset and4px xs-button inset arise from content height rather than inflating the group. Four actual addon align values use order and full-row layout for block variants; textarea is intrinsically sized from the real Textarea dependency. Focus-within and actual child invalid/disabled states style the group; they do not invent Group validation/disabled logic. Caller disables both control/action if the whole group is unavailable. Native label/help/error IDs remain explicit. Default Addon pointer behavior focuses the first input only and skips nested buttons; textarea is not promised addon focus, and caller onClick can replace the default handler.",
    variants={
        "align": {
            "declaration": "InputGroupAddon",
            "prop": "align",
            "attribute": "data-align",
            "values": ["inline-start", "inline-end", "block-start", "block-end"],
        },
        "buttonSize": {
            "declaration": "InputGroupButton",
            "prop": "size",
            "classes": [
                "cn-input-group-button-size-xs",
                "cn-input-group-button-size-sm",
                "cn-input-group-button-size-icon-xs",
                "cn-input-group-button-size-icon-sm",
            ],
        },
    },
    measurements=[
        {
            "sourceNodeId": "2160:1323",
            "observationPath": "height,cornerRadius",
            "semanticTokens": [
                "components.input-group.height",
                "components.input-group.radius",
            ],
        },
        {
            "sourceNodeId": "2159:1927",
            "observationPath": "layout.padding,layout.gap",
            "semanticTokens": [
                "components.input-group.addonInset",
                "components.input-group.gap",
            ],
        },
        {
            "sourceNodeId": "2159:2506",
            "observationPath": "height",
            "semanticTokens": ["components.input-group.buttonXsHeight"],
        },
    ],
)
# InputGroupTextarea genuinely composes this dependency, including its semantic
# minimum-height token despite the runtime data-slot override.
f = LIB / "components/input-group"
c = read(f / "component.json")
c.setdefault("composition", {}).update(
    {
        s: {"component": "../" + s + "/component.json"}
        for s in ["button", "input", "textarea"]
    }
)
write(f / "component.json", c)
r = read(f / "validation/completeness.json")
r["componentSha256"] = sha(f / "component.json")
write(f / "validation/completeness.json", r)
