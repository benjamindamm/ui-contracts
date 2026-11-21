"""First semantic visual batch: actual control anatomy, states and source metrics."""

from semantic_author import *


def part(declaration, selector, description, ownership="actual wrapper"):
    return {
        "kind": "element",
        "declaration": declaration,
        "selector": selector,
        "description": description,
        "ownership": ownership,
    }


def story(id, html, inputs=None, state="default", steps=None):
    return {
        "id": id,
        "name": id.replace("-", " ").capitalize(),
        "visualState": state,
        "inputs": inputs or {},
        "fixture": {"html": html},
        "steps": steps or [],
        "expectation": "Native semantics, actual source attributes and declared semantic styles apply; behavior remains with the bound source actor.",
    }


def svg(slot=None):
    return (
        "<svg"
        + (' data-slot="' + slot + '"' if slot else "")
        + ' aria-hidden="true" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor"/></svg>'
    )


# BUTTON: source CVA classes remain stable even when a composed Trigger overrides
# data-slot on the render-prop Button. No document-node or invented variant attr.
add_tokens(
    "button",
    {
        "secondaryBackground": token(
            "color",
            "{semantic.color.secondary}",
            "Mode-aware secondary action surface.",
        ),
        "destructiveForeground": token(
            "color",
            "{semantic.color.destructive}",
            "Mode-aware destructive action text.",
        ),
        "destructiveBackground": token(
            "color",
            "{semantic.color.destructiveSubtle}",
            "Mode-aware subtle destructive surface; native variable alpha is authoritative.",
        ),
        "pillRadius": dim(9999, "Explicit caller rounded shape."),
        "iconSize": dim(
            16, "Default icon glyph size; square control width is separate."
        ),
    },
)


def button(variant="default", size="default", disabled=False, rounded=False):
    icon = size.startswith("icon")
    label = "Save document" if icon else "Run action"
    return (
        '<button type="button" class="cn-button cn-button-variant-'
        + variant
        + " cn-button-size-"
        + size
        + (" ui-button-rounded" if rounded else "")
        + '" data-slot="button"'
        + (" disabled data-disabled" if disabled else "")
        + (' aria-label="Save document"' if icon else "")
        + ">"
        + (svg() if icon else label)
        + "</button>"
    )


buttonStories = []
for variant in ["default", "outline", "secondary", "ghost", "destructive", "link"]:
    for state in ["default", "hovered", "focused", "disabled"]:
        buttonStories.append(
            story(
                variant + "-" + state,
                button(variant, disabled=state == "disabled"),
                {
                    "variant": variant,
                    "size": "default",
                    "disabled": state == "disabled",
                },
                state,
                (
                    [{"action": "hover", "part": "control"}]
                    if state == "hovered"
                    else (
                        [{"action": "focus", "part": "control", "keyboard": True}]
                        if state == "focused"
                        else []
                    )
                ),
            )
        )
for size in ["xs", "sm", "lg", "icon", "icon-xs", "icon-sm", "icon-lg"]:
    buttonStories.append(
        story(
            "size-" + size,
            button(size=size),
            (
                {"size": size, "aria-label": "Save document"}
                if size.startswith("icon")
                else {"size": size}
            ),
        )
    )
buttonStories.append(
    story(
        "rounded-caller-shape", button(rounded=True), {"className": "ui-button-rounded"}
    )
)
css = """
.cn-button { box-sizing:border-box; display:inline-flex; align-items:center; justify-content:center; gap:var(--ui-button-gap); min-inline-size:0; inline-size:auto; min-block-size:var(--ui-button-height-default); padding:0 var(--ui-button-padding); border:var(--ui-button-border-width) solid transparent; border-radius:var(--ui-button-radius); font-family:var(--ui-button-font),var(--ui-font-fallback),sans-serif; font-size:var(--ui-button-font-size); font-weight:var(--ui-button-font-weight); line-height:var(--ui-button-line-height); text-decoration:none; white-space:normal; vertical-align:middle; cursor:pointer; }
.cn-button > svg { flex:none; inline-size:var(--ui-button-icon-size); block-size:var(--ui-button-icon-size); }
.cn-button-variant-default { background:var(--ui-color-primary); color:var(--ui-color-primary-foreground); }
.cn-button-variant-outline { background:var(--ui-color-background); color:var(--ui-color-foreground); border-color:var(--ui-color-border); }
.cn-button-variant-secondary { background:var(--ui-button-secondary-background); color:var(--ui-color-foreground); }
.cn-button-variant-ghost { background:transparent; color:var(--ui-color-foreground); }
.cn-button-variant-destructive { background:var(--ui-button-destructive-background); color:var(--ui-button-destructive-foreground); }
.cn-button-variant-link { background:transparent; color:var(--ui-color-primary); text-underline-offset:.2em; }
.cn-button:not(:disabled):hover { opacity:var(--ui-button-hover-opacity); }
.cn-button-variant-outline:not(:disabled):hover,.cn-button-variant-ghost:not(:disabled):hover { background:var(--ui-button-secondary-background); }
.cn-button-variant-link:not(:disabled):hover { text-decoration:underline; }
.cn-button:focus-visible { outline:var(--ui-button-border-width) solid var(--ui-color-ring); outline-offset:var(--ui-button-border-width); box-shadow:0 0 0 var(--ui-button-focus-spread) var(--ui-button-focus-shadow); }
.cn-button:disabled,.cn-button[data-disabled] { cursor:default; opacity:var(--ui-button-disabled-opacity); }
.cn-button.ui-button-rounded { border-radius:var(--ui-button-pill-radius); }
"""
for size, path in [("xs", "xs"), ("sm", "sm"), ("lg", "lg")]:
    css += (
        "\n.cn-button-size-"
        + size
        + " { min-block-size:var(--ui-button-height-"
        + path
        + "); "
        + (
            "padding-inline:var(--ui-button-padding-xs);font-size:var(--ui-button-font-size-small);line-height:var(--ui-button-line-height-small);border-radius:var(--ui-button-radius-sm);"
            if size == "xs"
            else ""
        )
        + " }"
    )
for size, path in [
    ("icon", "default"),
    ("icon-xs", "xs"),
    ("icon-sm", "sm"),
    ("icon-lg", "lg"),
]:
    css += (
        "\n.cn-button-size-"
        + size
        + " { inline-size:var(--ui-button-height-"
        + path
        + "); min-block-size:var(--ui-button-height-"
        + path
        + "); padding:0; }"
    )
css += "\n.cn-button-size-sm,.cn-button-size-icon-xs,.cn-button-size-icon-sm { border-radius:var(--ui-button-radius-sm); }\n"
author(
    "button",
    parts={
        "control": part(
            "Button",
            ".cn-button",
            "Native source action button; base CVA class survives render-prop composition.",
        ),
        "icon": part(
            "Button",
            ".cn-button > svg",
            "Optional caller icon, supplementary to an accessible action name.",
            "caller children",
        ),
    },
    css=css,
    stories=buttonStories,
    default=button("default", "icon"),
    layout="Action controls size intrinsically from content and semantic height/padding; no imported sample width is imposed. Source CVA emphasis/size classes are actual runtime variants. Focus/hover/disabled are native states. Icon-only squares center a 16px glyph with zero CSS padding: the native 32px square/16px glyph and conflicting 10px horizontal auto-layout padding are retained in evidence, not converted into a shrinking/clipping constraint. Rounded shape is an explicit caller className, not an invented upstream prop.",
    variants={
        "emphasis": {
            "prop": "variant",
            "values": [
                "default",
                "outline",
                "secondary",
                "ghost",
                "destructive",
                "link",
            ],
            "binding": "cn-button-variant-<value>",
        },
        "size": {"prop": "size", "binding": "cn-button-size-<value>"},
        "shape": {"source": "caller className", "rounded": "ui-button-rounded"},
    },
    measurements=[
        {
            "token": "components.button.secondaryBackground",
            "nodeId": "1872:3158",
            "property": "fills.0.color",
            "observed": "#F5F5F5",
        },
        {
            "token": "components.button.destructiveBackground",
            "nodeId": "1872:3127",
            "property": "fills.0",
            "observed": {"color": "#E7000B", "opacity": 0.1},
        },
        {
            "token": "components.button.pillRadius",
            "nodeId": "1891:2700",
            "property": "cornerRadius",
            "observed": [9999] * 4,
        },
        {
            "token": "components.button.iconSize",
            "nodeId": "1891:6763",
            "property": "width",
            "observed": 16,
        },
        {
            "decision": "Square icon outer32px/glyph16px retained; zero CSS padding is a deliberate native-layout conflict resolution.",
            "nodeId": "1892:603",
            "observed": {"width": 32, "layout.padding": [0, 10, 0, 10]},
        },
    ],
)


# CHECKBOX: span role control/real indicator; caller field is explicitly separate.
def checkbox(state="unchecked", disabled=False, error=False):
    checked = state == "checked"
    mixed = state == "mixed"
    return (
        '<div data-part="checkbox-field"><span data-slot="checkbox" role="checkbox" aria-checked="'
        + ("mixed" if mixed else str(checked).lower())
        + '" aria-labelledby="checkbox-label" tabindex="'
        + ("-1" if disabled else "0")
        + '"'
        + (" data-checked" if checked else "")
        + (" data-indeterminate" if mixed else "")
        + (' data-disabled aria-disabled="true"' if disabled else "")
        + (' aria-invalid="true" aria-describedby="checkbox-error"' if error else "")
        + ">"
        + (
            '<span data-slot="checkbox-indicator" aria-hidden="true">'
            + svg().replace("m6 9 6 6 6-6", "m20 6-11 11-5-5")
            + "</span>"
            if checked or mixed
            else ""
        )
        + '</span><span id="checkbox-label">Notifications</span></div>'
        + (
            '<p id="checkbox-error">Confirm your notification preference.</p>'
            if error
            else ""
        )
    )


cs = [
    story("unchecked", checkbox(), {"checked": False}),
    story("checked", checkbox("checked"), {"checked": True}, "checked"),
    story(
        "mixed", checkbox("mixed"), {"checked": False, "indeterminate": True}, "mixed"
    ),
    story("disabled", checkbox(disabled=True), {"disabled": True}, "disabled"),
    story("invalid", checkbox(error=True), {"aria-invalid": True}, "invalid"),
    story(
        "focused",
        checkbox(),
        {},
        "focused",
        [{"action": "focus", "part": "control", "keyboard": True}],
    ),
]
css = """
[data-part="checkbox-field"] { display:inline-flex; align-items:center; gap:var(--ui-control-label-gap); }
[data-slot="checkbox"] { box-sizing:border-box; display:inline-flex; flex:none; align-items:center; justify-content:center; inline-size:var(--ui-checkbox-size); block-size:var(--ui-checkbox-size); border:var(--ui-checkbox-border-width) solid var(--ui-color-border); border-radius:var(--ui-checkbox-radius); background:var(--ui-color-background); color:var(--ui-color-primary-foreground); vertical-align:middle; }
[data-slot="checkbox-indicator"] { position:relative; display:flex; align-items:center; justify-content:center; inline-size:var(--ui-checkbox-indicator-size); block-size:var(--ui-checkbox-indicator-size); }
[data-slot="checkbox-indicator"] svg { inline-size:100%; block-size:100%; }
[data-slot="checkbox"][data-checked],[data-slot="checkbox"][data-indeterminate] { background:var(--ui-color-primary); border-color:var(--ui-color-primary); }
[data-slot="checkbox"][data-indeterminate] [data-slot="checkbox-indicator"] svg { visibility:hidden; }
[data-slot="checkbox"][data-indeterminate] [data-slot="checkbox-indicator"]::after { content:""; position:absolute; inline-size:50%; block-size:var(--ui-checkbox-border-width); background:currentColor; }
[data-slot="checkbox"]:focus-visible { outline:var(--ui-checkbox-border-width) solid var(--ui-color-ring); outline-offset:var(--ui-checkbox-border-width); box-shadow:0 0 0 var(--ui-checkbox-focus-spread) var(--ui-checkbox-focus-shadow); }
[data-slot="checkbox"][data-disabled] { opacity:var(--ui-checkbox-disabled-opacity); }
[data-slot="checkbox"][aria-invalid="true"] { border-color:var(--ui-color-destructive); }
"""
author(
    "checkbox",
    parts={
        "field": part(
            "Checkbox",
            '[data-part="checkbox-field"]',
            "Optional labelled field arrangement; not emitted by Checkbox itself.",
            "explicit caller composition",
        ),
        "control": part(
            "Checkbox",
            '[data-slot="checkbox"]',
            "Actual span role=checkbox source root.",
        ),
        "indicator": part(
            "Checkbox",
            '[data-slot="checkbox-indicator"]',
            "Actual checked/mixed source indicator.",
        ),
    },
    css=css,
    stories=cs,
    default=checkbox("checked"),
    layout="The source span role control has a 16px square and14px indicator. Explicit caller field layout owns8px label spacing; this wrapper is not falsely attributed to upstream. Checked/mixed/disabled/error reflect actual native/ARIA/data attributes. No separate native mixed specimen is present in the pinned page; mixed is supported by the React API. Mixed state retains checked=false as separate authority; a deliberately chosen half-indicator-width CSS minus replaces the source check glyph for the source-supported indeterminate presentation, without changing the native event/value contract.",
    variants={
        "checked": {"prop": "checked", "attribute": "data-checked"},
        "mixed": {"prop": "indeterminate", "attribute": "data-indeterminate"},
        "disabled": {"prop": "disabled", "attribute": "data-disabled"},
    },
)


# SWITCH: dimensions and directional travel are control semantics, not frame IDs.
def switch(checked=False, disabled=False, size="default", rtl=False):
    return (
        '<div data-part="switch-field"><span data-slot="switch" data-size="'
        + size
        + '" role="switch" aria-checked="'
        + str(checked).lower()
        + '" aria-labelledby="switch-label" tabindex="'
        + ("-1" if disabled else "0")
        + '"'
        + (" data-checked" if checked else "")
        + (' data-disabled aria-disabled="true"' if disabled else "")
        + (' dir="rtl"' if rtl else "")
        + '><span data-slot="switch-thumb" aria-hidden="true"></span></span><span id="switch-label">Auto updates</span></div>'
    )


ss = [
    story("unchecked", switch(), {"checked": False}),
    story("checked", switch(True), {"checked": True}, "checked"),
    story("disabled", switch(disabled=True), {"disabled": True}, "disabled"),
    story("small", switch(size="sm"), {"size": "sm"}),
    story(
        "checked-small",
        switch(True, size="sm"),
        {"checked": True, "size": "sm"},
        "checked",
    ),
    story(
        "rtl-checked",
        switch(True, rtl=True),
        {"checked": True, "dir": "rtl"},
        "checked",
    ),
    story(
        "rtl-checked-small",
        switch(True, size="sm", rtl=True),
        {"checked": True, "size": "sm", "dir": "rtl"},
        "checked",
    ),
    story(
        "focused",
        switch(),
        {},
        "focused",
        [{"action": "focus", "part": "control", "keyboard": True}],
    ),
]
css = """
[data-part="switch-field"] { display:inline-flex; align-items:center; gap:var(--ui-control-label-gap); }
[data-slot="switch"] { box-sizing:border-box; display:inline-flex; flex:none; align-items:center; inline-size:var(--ui-switch-width); block-size:var(--ui-switch-height); padding:var(--ui-switch-inset); border:0; border-radius:var(--ui-switch-radius); background:var(--ui-color-input); vertical-align:middle; }
[data-slot="switch-thumb"] { display:block; inline-size:var(--ui-switch-thumb); block-size:var(--ui-switch-thumb); flex:none; border-radius:var(--ui-switch-radius); background:var(--ui-color-background); }
[data-slot="switch"][data-checked] { background:var(--ui-color-primary); }
[data-slot="switch"][data-checked] [data-slot="switch-thumb"] { transform:translateX(calc(var(--ui-switch-width) - var(--ui-switch-thumb) - 2 * var(--ui-switch-inset))); }
[data-slot="switch"][dir="rtl"][data-checked] [data-slot="switch-thumb"] { transform:translateX(calc(-1 * (var(--ui-switch-width) - var(--ui-switch-thumb) - 2 * var(--ui-switch-inset)))); }
[data-slot="switch"][data-size="sm"] { inline-size:var(--ui-switch-small-width); block-size:var(--ui-switch-small-height); }
[data-slot="switch"][data-size="sm"] [data-slot="switch-thumb"] { inline-size:var(--ui-switch-small-thumb); block-size:var(--ui-switch-small-thumb); }
[data-slot="switch"][data-size="sm"][data-checked] [data-slot="switch-thumb"] { transform:translateX(calc(var(--ui-switch-small-width) - var(--ui-switch-small-thumb) - 2 * var(--ui-switch-inset))); }
[data-slot="switch"][data-size="sm"][dir="rtl"][data-checked] [data-slot="switch-thumb"] { transform:translateX(calc(-1 * (var(--ui-switch-small-width) - var(--ui-switch-small-thumb) - 2 * var(--ui-switch-inset)))); }
[data-slot="switch"]:focus-visible { outline:var(--ui-switch-focus-width) solid var(--ui-color-ring); outline-offset:var(--ui-switch-focus-width); }
[data-slot="switch"][data-disabled] { opacity:var(--ui-switch-disabled-opacity); }
"""
author(
    "switch",
    parts={
        "field": part(
            "Switch",
            '[data-part="switch-field"]',
            "Optional labelled field layout.",
            "explicit caller composition",
        ),
        "control": part(
            "Switch", '[data-slot="switch"]', "Actual span role=switch source root."
        ),
        "thumb": part(
            "Switch",
            '[data-slot="switch-thumb"]',
            "Actual source thumb with directional checked travel.",
        ),
    },
    css=css,
    stories=ss,
    default=switch(True),
    layout="Default track 32×18px/thumb 16px and small track 24×14px/thumb 12px retain the native semantic sizes. Thumb travel derives from track minus thumb minus two 1px insets, including RTL. An explicit optional caller field owns label arrangement. Native checked/disabled/focus states remain independent from label content; no imported fixed specimen position or synthetic value event is used.",
    variants={
        "size": {"prop": "size", "attribute": "data-size", "values": ["default", "sm"]},
        "checked": {"prop": "checked", "attribute": "data-checked"},
        "direction": {"prop": "dir", "values": ["ltr", "rtl"]},
    },
)


# INPUT: fluid field; specimenWidth320 remains source evidence, never default width.
def input_html(disabled=False, invalid=False, filled=False, rounded=False):
    return (
        '<div data-part="input-field"><label for="reference-input" data-part="input-label">Project name</label><input id="reference-input" data-slot="input" type="text"'
        + (" disabled" if disabled else "")
        + (' aria-invalid="true"' if invalid else "")
        + (' class="ui-input-rounded"' if rounded else "")
        + ' value="'
        + ("Roadmap" if filled else "")
        + '" placeholder="Project name" aria-describedby="input-help"><p id="input-help" data-part="input-help">'
        + ("Use a project name." if invalid else "Enter the project name.")
        + "</p></div>"
    )


is_ = [
    story("empty", input_html(), {"placeholder": "Project name"}),
    story("filled", input_html(filled=True), {"value": "Roadmap"}),
    story("disabled", input_html(disabled=True), {"disabled": True}, "disabled"),
    story("invalid", input_html(invalid=True), {"aria-invalid": True}, "invalid"),
    story(
        "rounded-caller-shape",
        input_html(rounded=True),
        {"className": "ui-input-rounded"},
    ),
    story(
        "focused-empty",
        input_html(),
        {},
        "focused",
        [{"action": "focus", "part": "control", "keyboard": True}],
    ),
    story(
        "focused-filled",
        input_html(filled=True),
        {"value": "Roadmap"},
        "focused",
        [{"action": "focus", "part": "control", "keyboard": True}],
    ),
]
css = """
[data-part="input-field"] { display:grid; gap:var(--ui-control-label-gap); min-inline-size:0; }
[data-part="input-label"] { font-family:var(--ui-input-font),var(--ui-font-fallback),sans-serif; font-size:var(--ui-input-font-size); line-height:var(--ui-input-line-height); color:var(--ui-color-foreground); }
[data-part="input-help"] { margin:0; font-family:var(--ui-input-font),var(--ui-font-fallback),sans-serif; font-size:var(--ui-input-font-size); line-height:var(--ui-input-line-height); color:var(--ui-color-muted-foreground); }
[data-slot="input"] { box-sizing:border-box; min-inline-size:0; inline-size:100%; min-block-size:var(--ui-input-height); padding:var(--ui-input-padding-block) var(--ui-input-padding-inline); border:var(--ui-input-border-width) solid var(--ui-color-input); border-radius:var(--ui-input-radius); background:var(--ui-color-background); color:var(--ui-color-foreground); font-family:var(--ui-input-font),var(--ui-font-fallback),sans-serif; font-size:var(--ui-input-font-size); font-weight:var(--ui-input-font-weight); line-height:var(--ui-input-line-height); }
[data-slot="input"]::placeholder { color:var(--ui-color-muted-foreground); opacity:1; }
[data-slot="input"].ui-input-rounded { border-radius:var(--ui-input-round-radius); }
[data-slot="input"]:focus-visible { outline:0; border-color:var(--ui-color-ring); box-shadow:0 0 0 var(--ui-input-focus-spread) var(--ui-input-focus-shadow); }
[data-slot="input"]:focus-visible:placeholder-shown { box-shadow:0 var(--ui-input-empty-focus-offset) var(--ui-input-empty-focus-blur) var(--ui-input-empty-focus-shadow); }
[data-slot="input"]:disabled { opacity:var(--ui-input-disabled-opacity); background:var(--ui-input-disabled-fill); }
[data-slot="input"][aria-invalid="true"] { border-color:var(--ui-color-destructive); }
"""
author(
    "input",
    parts={
        "field": part(
            "Input",
            '[data-part="input-field"]',
            "Caller form-field arrangement, not an automatic Input wrapper.",
            "explicit caller composition",
        ),
        "label": part(
            "Input",
            '[data-part="input-label"]',
            "Visible native label with exact input association.",
            "explicit caller composition",
        ),
        "control": part(
            "Input", '[data-slot="input"]', "Actual native input source element."
        ),
        "help": part(
            "Input",
            '[data-part="input-help"]',
            "Persistent caller help or error text.",
            "explicit caller composition",
        ),
    },
    css=css,
    stories=is_,
    default=input_html(),
    layout="Input fills its caller layout with min-inline-size0 and semantic 32px minimum height. The native 320px sample width is not an intrinsic component token and remains in source evidence. Source font14/20px,10px inline/4px block padding, border/radius and distinct placeholder/focus/disabled/error styling are retained. Label/help/field are explicit caller parts. Rounded shape is caller className, not an invented Input prop.",
    variants={
        "disabled": {"prop": "disabled", "nativeAttribute": "disabled"},
        "invalid": {"prop": "aria-invalid", "attribute": "aria-invalid"},
        "shape": {"source": "caller className", "rounded": "ui-input-rounded"},
    },
)

# ACCORDION: source-derived meaningful metrics, actual source Header/Trigger/Panel.
metrics = {
    "triggerMinHeight": (
        "1827:3335",
        "height",
        "Minimum trigger block size; may grow with wrapped label.",
    ),
    "triggerPaddingBlock": ("1827:3325", "layout.padding.0", "Trigger block padding."),
    "triggerGap": (
        "1827:3325",
        "layout.gap",
        "Space between label and disclosure icon.",
    ),
    "triggerRadius": (
        "1827:3335",
        "cornerRadius.0",
        "Trigger focus-surface corner radius.",
    ),
    "iconSize": ("1827:3354", "width", "Disclosure glyph size."),
    "contentPaddingEnd": (
        "2179:585",
        "layout.padding.2",
        "Content padding at block end.",
    ),
    "fontSize": ("1827:3327", "text.fontSize", "Source trigger type size."),
    "lineHeight": ("1827:3327", "text.lineHeight", "Source trigger line height."),
}
definitions = {
    key: dim(observed("accordion", node, path), description)
    for key, (node, path, description) in metrics.items()
}
definitions["disabledOpacity"] = token(
    "number",
    observed("accordion", "1827:3360", "opacity"),
    "Disabled trigger content opacity.",
)
add_tokens("accordion", definitions)


def accordion(open=True, disabled=False, rtl=False):
    return (
        '<div data-slot="accordion"'
        + (' dir="rtl"' if rtl else "")
        + '><div data-slot="accordion-item" data-value="alpha"><h3><button type="button" data-slot="accordion-trigger" id="accordion-trigger-alpha" aria-expanded="'
        + str(open).lower()
        + '"'
        + (' aria-controls="accordion-panel-alpha"' if open else "")
        + (" disabled data-disabled" if disabled else "")
        + ">"
        + ("القسم الأول" if rtl else "First section")
        + svg("accordion-trigger-icon")
        + svg("accordion-trigger-icon").replace("m6 9 6 6 6-6", "m6 15 6-6 6 6")
        + "</button></h3>"
        + (
            '<div data-slot="accordion-content" id="accordion-panel-alpha" role="region" aria-labelledby="accordion-trigger-alpha"><div class="cn-accordion-content-inner"><p>First panel content</p></div></div>'
            if open
            else ""
        )
        + "</div></div>"
    )


acs = [
    story("expanded", accordion(), {"value": ["alpha"]}, "expanded"),
    story("collapsed", accordion(False), {"value": []}),
    story("disabled", accordion(False, True), {"disabled": True}, "disabled"),
    story("rtl", accordion(rtl=True), {"dir": "rtl", "value": ["alpha"]}, "expanded"),
    story(
        "hovered",
        accordion(),
        {"value": ["alpha"]},
        "hovered",
        [{"action": "hover", "part": "trigger"}],
    ),
    story(
        "focused",
        accordion(),
        {"value": ["alpha"]},
        "focused",
        [{"action": "focus", "part": "trigger", "keyboard": True}],
    ),
]
css = """
[data-slot="accordion"] { min-inline-size:0; inline-size:100%; color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; }
[data-slot="accordion-item"] { border-block-end:var(--ui-border-width) solid var(--ui-color-border); }
[data-slot="accordion-item"] > h3 { margin:0; font:inherit; }
[data-slot="accordion-trigger"] { box-sizing:border-box; display:flex; align-items:flex-start; justify-content:space-between; inline-size:100%; min-inline-size:0; min-block-size:var(--ui-accordion-trigger-min-height); gap:var(--ui-accordion-trigger-gap); padding:var(--ui-accordion-trigger-padding-block) 0; border:0; border-radius:var(--ui-accordion-trigger-radius); background:transparent; color:inherit; font-family:inherit; font-size:var(--ui-accordion-font-size); line-height:var(--ui-accordion-line-height); font-weight:var(--ui-font-weight-medium); text-align:start; overflow-wrap:anywhere; }
[data-slot="accordion-trigger-icon"] { display:none; flex:none; inline-size:var(--ui-accordion-icon-size); block-size:var(--ui-accordion-icon-size); }
[data-slot="accordion-trigger"][aria-expanded="false"] [data-slot="accordion-trigger-icon"]:nth-last-child(2),[data-slot="accordion-trigger"][aria-expanded="true"] [data-slot="accordion-trigger-icon"]:last-child { display:block; }
[data-slot="accordion-trigger"]:hover:not(:disabled) { text-decoration:underline; }
[data-slot="accordion-trigger"]:focus-visible { outline:var(--ui-border-width) solid var(--ui-color-ring); outline-offset:var(--ui-border-width); box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow); }
[data-slot="accordion-trigger"]:disabled,[data-slot="accordion-trigger"][data-disabled] { opacity:var(--ui-accordion-disabled-opacity); }
[data-slot="accordion-content"] { overflow:hidden; min-inline-size:0; padding-block-end:var(--ui-accordion-content-padding-end); font-size:var(--ui-accordion-font-size); line-height:var(--ui-accordion-line-height); }
[data-slot="accordion-content"] p { margin:0; }
"""
author(
    "accordion",
    parts={
        "root": part(
            "Accordion", '[data-slot="accordion"]', "Accordion visual collection."
        ),
        "item": part(
            "AccordionItem",
            '[data-slot="accordion-item"]',
            "Repeated item keyed by domain value, not document node.",
        ),
        "heading": part(
            "AccordionTrigger",
            '[data-slot="accordion-item"] > h3',
            "Actual source native heading owner around the trigger.",
        ),
        "trigger": part(
            "AccordionTrigger",
            '[data-slot="accordion-trigger"]',
            "Native source disclosure button.",
        ),
        "icon": part(
            "AccordionTrigger",
            '[data-slot="accordion-trigger-icon"]',
            "Actual alternative expand/collapse glyph set appended by the source; only the matching glyph is visible.",
        ),
        "content": part(
            "AccordionContent",
            '[data-slot="accordion-content"]',
            "Owned source panel with exact instance relation.",
        ),
    },
    css=css,
    stories=acs,
    default=accordion(),
    layout="Accordion width is fluid; the 400px native specimen is not a runtime identity or imposed width. Trigger minimum40px,10px block padding,8px label/icon gap,16px icon and10px panel padding are meaningful native measures. Content height is intrinsic to its actual children. The source appends separate down/up icons; semantic CSS selects the correct source-appended glyph rather than rotating both. Its content wrapper is retained in the fixture so text resets match the actual DOM. aria-expanded/data-disabled/native focus/hover reflect real source state; no synthetic state prop, per-node selector or fixed content-height dump is introduced. Open/closed ownership and keyboard focus remain with the bound source actor.",
    variants={
        "expanded": {
            "callback": "onValueChange",
            "triggerAttribute": "aria-expanded",
            "panel": "owned source Presence lifecycle",
        },
        "disabled": {"prop": "disabled", "triggerAttribute": "data-disabled"},
        "direction": {"prop": "dir", "values": ["ltr", "rtl"]},
    },
    measurements=[
        {
            "token": "components.accordion." + key,
            "nodeId": node,
            "property": path,
            "observed": observed("accordion", node, path),
        }
        for key, (node, path, _) in metrics.items()
    ]
    + [
        {
            "token": "components.accordion.disabledOpacity",
            "nodeId": "1827:3360",
            "property": "opacity",
            "observed": 0.5,
        }
    ],
    sourcePartMap={
        "1827:3337": ["trigger", "icon", "heading"],
        "2179:558": ["content"],
        "2182:521": ["item", "root"],
    },
)

# Bind the native button element and explicit icon-only name in the actual
# canonical usage, rather than a retired imported data-part selector.
f = LIB / "components/button"
r = read(f / "validation/completeness.json")
r["requirements"]["A11Y-001"] = evidence(
    f, "accessibility.html", "xpath", '//button[@type="button"]'
)
r["requirements"]["A11Y-002"] = evidence(
    f, "accessibility.html", "xpath", '//button[@aria-label="Save document"]'
)
write(f / "validation/completeness.json", r)
