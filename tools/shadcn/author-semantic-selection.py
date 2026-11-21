"""Selection recipes follow pinned wrapper behavior, including explicit limits."""

from semantic_author import *


def part(declaration, slot, description, selector=None, caller=False):
    return dict(
        kind="element",
        declaration=declaration,
        selector=selector or '[data-slot="' + slot + '"]',
        description=description,
        ownership="caller composition" if caller else "actual pinned wrapper",
    )


def fixture(id, html, inputs=None, state="default", steps=None):
    return dict(
        id=id,
        name=id.replace("-", " ").capitalize(),
        inputs=inputs or {},
        visualState=state,
        fixture=dict(html=html),
        steps=steps or [],
        expectation="Named source-native controls expose real selected/pressed/value state. Static registered-client fixtures do not substitute for actual native focus and callback checks.",
    )


def measurement(slug, node, path, role):
    return dict(
        sourceNodeId=node,
        property=path,
        value=observed(slug, node, path),
        semanticRole=role,
    )


add_tokens(
    "tabs",
    dict(
        triggerHeight=dim(
            observed("tabs", "2003:2318", "height"),
            "Native fixed tab box;20px text is vertically centered within25px despite nominal4px layout padding.",
        ),
        triggerRadius=dim(
            observed("tabs", "2003:2318", "cornerRadius.0"), "Native tab corner."
        ),
        triggerPaddingBlock=dim(
            observed("tabs", "2003:2318", "layout.padding.0"),
            "Native nominal trigger block inset; fixed box and centered line control actual text placement.",
        ),
        triggerPaddingInline=dim(
            observed("tabs", "2003:2318", "layout.padding.1"), "Native inline inset."
        ),
        triggerGap=dim(
            observed("tabs", "2003:2318", "layout.gap"), "Native icon/text gap."
        ),
        listPadding=dim(
            observed("tabs", "2004:1542", "layout.padding.0"), "Native list inset."
        ),
        listRadius=dim(
            observed("tabs", "2004:1542", "cornerRadius.0"), "Native list corner."
        ),
        lineGap=dim(
            observed("tabs", "2003:2308", "layout.gap"),
            "Native selected underline separation.",
        ),
        lineThickness=dim(
            1,
            "Native underline stroke1px; differs from pinned h-0.5 utility, resolved toward native visual value.",
        ),
        panelGap=dim(
            12,
            "Explicit reference separation between navigation and arbitrary panel content.",
        ),
    ),
)


def tabs(variant="default", active="summary", rtl=False, disabled=True):
    names = [("summary", "Summary"), ("details", "Details")] + (
        [("unavailable", "Unavailable tab")] if disabled else []
    )
    root = (
        '<div data-slot="tabs" data-orientation="horizontal"'
        + (' dir="rtl"' if rtl else "")
        + '><div data-slot="tabs-list" data-variant="'
        + variant
        + '" role="tablist" aria-label="Report views" aria-orientation="horizontal">'
    )
    for value, label in names:
        root += (
            '<button type="button" data-slot="tabs-trigger" role="tab" id="tab-'
            + value
            + '" aria-controls="panel-'
            + value
            + '" aria-selected="'
            + str(value == active).lower()
            + '" tabindex="'
            + ("0" if value == active else "-1")
            + '"'
            + (' data-active=""' if value == active else "")
            + (' aria-disabled="true"' if value == "unavailable" else "")
            + ">"
            + label
            + "</button>"
        )
    root += "</div>"
    for value, label in names:
        root += (
            '<div data-slot="tabs-content" role="tabpanel" id="panel-'
            + value
            + '" aria-labelledby="tab-'
            + value
            + '" tabindex="0"'
            + (' hidden=""' if value != active else "")
            + "><p>Report "
            + value
            + '</p><button type="button">'
            + label
            + " action</button></div>"
        )
    return root + "</div>"


css = """[data-slot="tabs"]{display:flex;flex-direction:column;gap:var(--ui-tabs-panel-gap);min-inline-size:0;color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="tabs-list"]{box-sizing:border-box;display:inline-flex;flex:none;align-items:center;inline-size:fit-content;max-inline-size:100%;padding:var(--ui-tabs-list-padding);border-radius:var(--ui-tabs-list-radius);background:var(--ui-color-muted);color:var(--ui-color-muted-foreground);overflow-x:auto;}
[data-slot="tabs-trigger"]{box-sizing:border-box;position:relative;display:inline-flex;flex:1;align-items:center;justify-content:center;gap:var(--ui-tabs-trigger-gap);block-size:var(--ui-tabs-trigger-height);padding:var(--ui-tabs-trigger-padding-block) var(--ui-tabs-trigger-padding-inline);border:0;border-radius:var(--ui-tabs-trigger-radius);background:transparent;color:var(--ui-color-muted-foreground);font:inherit;font-weight:var(--ui-font-weight-medium);white-space:nowrap;outline:none;}
[data-slot="tabs-trigger"]:hover:not([aria-disabled="true"]){color:var(--ui-color-foreground);}
[data-slot="tabs-trigger"][aria-selected="true"]{background:var(--ui-color-background);color:var(--ui-color-foreground);box-shadow:0 1px 3px rgb(0 0 0 / 0.1);}
[data-slot="tabs-trigger"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="tabs-trigger"][aria-disabled="true"]{opacity:0.5;pointer-events:none;}
[data-slot="tabs-list"][data-variant="line"]{gap:4px;padding:0 0 var(--ui-tabs-line-gap);border-radius:0;background:transparent;}
[data-slot="tabs-list"][data-variant="line"] [data-slot="tabs-trigger"][aria-selected="true"]{background:transparent;box-shadow:none;}
[data-slot="tabs-list"][data-variant="line"] [data-slot="tabs-trigger"][aria-selected="true"]::after{content:"";position:absolute;inset-inline:0;inset-block-end:calc(-1*var(--ui-tabs-line-gap));block-size:var(--ui-tabs-line-thickness);background:var(--ui-color-foreground);}
[data-slot="tabs-content"]{flex:1;min-inline-size:0;outline:none;overflow-wrap:anywhere;}
[data-slot="tabs-content"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);outline-offset:2px;}
[data-slot="tabs-content"] p{margin:0;}
"""
default = tabs()
author(
    "tabs",
    parts={
        "root": part(
            "Tabs",
            "tabs",
            "Actual raw Root; supported reference orientation is horizontal.",
        ),
        "list": part(
            "TabsList", "tabs-list", "Named tablist with actual default/line variant."
        ),
        "trigger": part(
            "TabsTrigger",
            "tabs-trigger",
            "Native focusable Tab, including focusable aria-disabled source tabs.",
        ),
        "panel": part(
            "TabsContent",
            "tabs-content",
            "Actual associated panel; inactive keepMounted projections remain hidden.",
        ),
    },
    css=css,
    default=default,
    stories=[
        fixture(
            "manual",
            default,
            {
                "value": "summary",
                "list": {"activateOnFocus": False},
                "panels": {"keepMounted": True},
            },
        ),
        fixture("details-selected", tabs(active="details"), {"value": "details"}),
        fixture("line", tabs("line"), {"list": {"variant": "line"}}),
        fixture("rtl", tabs(rtl=True), {"directionProvider": "rtl", "dir": "rtl"}),
        fixture(
            "hovered",
            tabs(disabled=False),
            steps=[{"action": "hover", "part": "trigger"}],
        ),
        fixture(
            "focused",
            tabs(disabled=False),
            steps=[
                {"action": "focus", "part": "trigger", "index": 0, "keyboard": True}
            ],
        ),
        fixture(
            "panel-focus",
            default,
            steps=[{"action": "focus", "part": "panel", "index": 0, "keyboard": True}],
        ),
    ],
    layout="The selected reference uses actual horizontal Tabs, with a native25px trigger box, centered14/20 Medium text, nominal4/10px insets,6px glyph gap,8px trigger radius,3px list inset and10px list corner. Nominal block padding and fixed height disagree as layout arithmetic; the centered20px line remains within the25px box and its real text bounds are checked rather than clipping it. The native selected underline uses1px stroke/4px separation, explicitly preferred over the pinned h-0.5 utility. Width is intrinsic with bounded native horizontal overflow, never fixed67px tab specimens. Panel spacing12px and visible panel focus outline are explicit reference decisions. Current pinned Root consumes orientation without forwarding it to the primitive; its keyboard/ARIA remain horizontal. This reference therefore does not advertise working vertical Tabs or change frozen code. Default/line appearance, selected versus focused state, disabled-focusable Tabs, manual/automatic activation and controlled cancellation retain source behavior. Client-registered ID relationships and keepMounted hidden inactive panels are explicit fixtures. RTL behavior requires the actual Base UI DirectionProvider plus matching HTML direction.",
    variants={
        "list.variant": ["default", "line"],
        "supportedReferenceOrientation": "horizontal",
        "upstreamLimitation": "Root orientation does not reach primitive context.",
    },
    measurements=[
        measurement("tabs", i, path, role)
        for i, path, role in [
            ("2003:2318", "height", "triggerHeight"),
            ("2003:2318", "layout.padding", "nominal insets"),
            ("2000:1540", "text", "intrinsic text"),
            ("2004:1542", "layout.padding.0", "listPadding"),
            ("2004:1542", "cornerRadius.0", "listRadius"),
            ("2003:2308", "layout.gap", "lineGap"),
        ]
    ],
)

add_tokens(
    "toggle-group",
    dict(
        height=dim(
            observed("toggle-group", "1988:5975", "height"),
            "Native default Toggle height.",
        ),
        heightSm=dim(
            observed("toggle-group", "1988:5959", "height"), "Native small height."
        ),
        heightLg=dim(
            observed("toggle-group", "1988:5991", "height"),
            "Native large maps to actual lg.",
        ),
        radius=dim(
            observed("toggle-group", "1988:5975", "cornerRadius.0"),
            "Native default/large corner.",
        ),
        radiusSm=dim(
            observed("toggle-group", "1988:5959", "cornerRadius.0"),
            "Native small corner, distinct from Button small6px.",
        ),
        padding=dim(
            observed("toggle-group", "1988:5975", "layout.padding.1"),
            "Native Toggle inline inset.",
        ),
        gap=dim(
            observed("toggle-group", "1988:5975", "layout.gap"), "Native icon/text gap."
        ),
        spacingUnit=dim(
            4,
            "Reference Tailwind spacing unit; actual spacing2 yields native8px group gap.",
        ),
    ),
)


def toggles(
    variant=None,
    size=None,
    spacing=2,
    multiple=False,
    values=(),
    rtl=False,
    disabled=True,
):
    root = (
        '<div data-slot="toggle-group" role="group" aria-label="Text formatting" data-orientation="horizontal" data-spacing="'
        + str(spacing)
        + '" style="--gap:'
        + str(spacing)
        + '"'
        + (' data-variant="' + variant + '"' if variant else "")
        + (' data-size="' + size + '"' if size else "")
        + (' dir="rtl"' if rtl else "")
        + ">"
    )
    for value, label in [("bold", "Bold"), ("italic", "Italic")] + (
        [("unavailable", "Unavailable formatting")] if disabled else []
    ):
        root += (
            '<button type="button" data-slot="toggle-group-item" data-variant="'
            + (variant or "default")
            + '" data-size="'
            + (size or "default")
            + '" data-spacing="'
            + str(spacing)
            + '" class="cn-toggle cn-toggle-variant-'
            + (variant or "default")
            + " cn-toggle-size-"
            + (size or "default")
            + '" aria-pressed="'
            + str(value in values).lower()
            + '"'
            + (' disabled=""' if value == "unavailable" else "")
            + ">"
            + label
            + "</button>"
        )
    return (
        root
        + '</div><button type="button" data-slot="toggle" class="cn-toggle cn-toggle-variant-outline cn-toggle-size-default" aria-pressed="false">Pin report</button>'
    )


css = """[data-slot="toggle-group"]{display:flex;align-items:center;inline-size:fit-content;max-inline-size:100%;gap:calc(var(--gap,2)*var(--ui-toggle-group-spacing-unit));overflow-x:auto;}
.cn-toggle{box-sizing:border-box;display:inline-flex;flex:none;align-items:center;justify-content:center;min-inline-size:var(--ui-toggle-group-height);block-size:var(--ui-toggle-group-height);gap:var(--ui-toggle-group-gap);padding:0 var(--ui-toggle-group-padding);border:0;border-radius:var(--ui-toggle-group-radius);background:transparent;color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-weight:var(--ui-font-weight-medium);font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);white-space:nowrap;outline:none;}
.cn-toggle-variant-outline{border:var(--ui-border-width) solid var(--ui-color-border);}
.cn-toggle-size-sm{min-inline-size:var(--ui-toggle-group-height-sm);block-size:var(--ui-toggle-group-height-sm);border-radius:var(--ui-toggle-group-radius-sm);font-size:12px;line-height:16px;}
.cn-toggle-size-lg{min-inline-size:var(--ui-toggle-group-height-lg);block-size:var(--ui-toggle-group-height-lg);}
.cn-toggle:hover:not(:disabled), .cn-toggle[aria-pressed="true"]{background:var(--ui-color-muted);}
.cn-toggle:focus-visible{position:relative;z-index:1;outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
.cn-toggle:disabled{opacity:0.5;pointer-events:none;}
[data-slot="toggle-group"][data-spacing="0"]>.cn-toggle-variant-outline:not(:first-child){border-inline-start-width:0;border-start-start-radius:0;border-end-start-radius:0;}
[data-slot="toggle-group"][data-spacing="0"]>.cn-toggle-variant-outline:not(:last-child){border-start-end-radius:0;border-end-end-radius:0;}
"""
default = toggles()
stories = [
    fixture("single", default, {"value": []}),
    fixture("pressed", toggles(values=["bold"]), {"value": ["bold"]}),
    fixture(
        "multiple",
        toggles(multiple=True, values=["bold", "italic"]),
        {"multiple": True, "value": ["bold", "italic"]},
    ),
    fixture(
        "outline-connected",
        toggles("outline", spacing=0),
        {"variant": "outline", "spacing": 0},
    ),
    fixture(
        "rtl-connected",
        toggles("outline", spacing=0, rtl=True),
        {"variant": "outline", "spacing": 0, "directionProvider": "rtl", "dir": "rtl"},
    ),
    fixture("small", toggles(size="sm"), {"size": "sm"}),
    fixture("large", toggles(size="lg"), {"size": "lg"}),
    fixture(
        "hovered", toggles(disabled=False), steps=[{"action": "hover", "part": "item"}]
    ),
    fixture(
        "focused",
        toggles(disabled=False),
        steps=[{"action": "focus", "part": "item", "index": 0, "keyboard": True}],
    ),
]
author(
    "toggle-group",
    parts={
        "group": part(
            "ToggleGroup",
            "toggle-group",
            "Named actual composite; values remain arrays in single/multiple mode.",
        ),
        "item": part(
            "ToggleGroupItem",
            "toggle-group-item",
            "Actual native pressed button using source toggleVariants classes/context.",
        ),
        "standalone": part(
            "Toggle",
            "toggle",
            "Actual standalone Toggle from its own pinned module; independent boolean pressed state.",
        ),
    },
    css=css,
    default=default,
    stories=stories,
    layout="Both grouped and standalone Toggle consume actual cn-toggle CVA classes; standalone does not emit invented data-size/data-variant attributes. Native heights28/32/36px map sm/default/lg, with8px small and10px default/large corners,10px inline inset and4px text/icon gap. Width is intrinsic, never copied59/66px specimen text widths. The actual Root --gap stores numeric spacing units; this reference binds the4px unit so default spacing2 becomes native8px. spacing0 outline groups join logical borders/corners, including RTL. This fixes the reference styling against actual data-orientation/data-spacing attributes instead of depending on stale data-horizontal utilities; it does not fix or claim vertical primitive keyboard support. Raw Root consumes orientation without forwarding it, so reference groups remain horizontal. Group size/variant context wins over item appearance when set; array-valued group selection and boolean standalone pressed state remain distinct. RTL keyboard behavior requires Base UI DirectionProvider in addition to HTML dir. Focus and single/multiple selection follow actual composite/native button behavior; no toolbar role or invented onToggle event is added.",
    runtime={
        "--gap": dict(
            source="../../sources/shadcn/apps/v4/registry/bases/base/ui/toggle-group.tsx.source#ToggleGroup",
            purpose="Actual numeric spacing style written by Root; multiplied by the reference spacing unit, not a Figma coordinate.",
        )
    },
    variants={
        "variant": ["default", "outline"],
        "size": ["sm", "default", "lg"],
        "spacing": "finite nonnegative spacing units; default2",
        "supportedReferenceOrientation": "horizontal",
        "standalone": "Own Toggle module, pressed:boolean",
    },
    measurements=[
        measurement("toggle-group", i, path, role)
        for i, path, role in [
            ("1988:5959", "height", "heightSm"),
            ("1988:5975", "height", "height"),
            ("1988:5991", "height", "heightLg"),
            ("1988:5959", "cornerRadius.0", "radiusSm"),
            ("1988:5975", "cornerRadius.0", "radius"),
            ("1997:2552", "layout.gap", "default spacing example"),
        ]
    ],
)

add_tokens(
    "radio-group",
    dict(
        size=dim(
            observed("radio-group", "2064:565", "width"),
            "Native visible radio diameter.",
        ),
        dotSize=dim(
            observed("radio-group", "2064:520", "width"), "Native selected white dot."
        ),
        labelGap=dim(
            observed("radio-group", "2240:3943", "layout.gap"),
            "Native control/label gap.",
        ),
        optionGap=dim(
            12, "Explicit reference option spacing; primitive Root is layout-neutral."
        ),
    ),
)


def radio(*, value="basic", invalid=False, disabled=False, readOnly=False, rtl=False):
    root = (
        '<span id="plan-label">Delivery plan</span><p id="plan-help">Choose one delivery plan.</p>'
        + ('<p id="plan-error">A delivery plan is required.</p>' if invalid else "")
        + '<div data-slot="radio-group" role="radiogroup" aria-labelledby="plan-label" aria-describedby="plan-help'
        + (" plan-error" if invalid else "")
        + '"'
        + (' aria-invalid="true"' if invalid else "")
        + (' aria-readonly="true"' if readOnly else "")
        + (' aria-disabled="true" data-disabled=""' if disabled else "")
        + (' dir="rtl"' if rtl else "")
        + ">"
    )
    for item, label in [
        ("basic", "Basic"),
        ("pro", "Pro"),
        ("unavailable", "Unavailable"),
    ]:
        off = disabled or item == "unavailable"
        checked = value == item
        root += (
            '<label data-part="radio-option"><span data-slot="radio-group-item" role="radio" aria-checked="'
            + str(checked).lower()
            + '" aria-labelledby="label-'
            + item
            + '" tabindex="'
            + ("0" if checked and not off else "-1")
            + '"'
            + (' data-disabled="" aria-disabled="true"' if off else "")
            + ">"
            + (
                '<span data-slot="radio-group-indicator"><span class="cn-radio-group-indicator-icon"></span></span>'
                if checked
                else ""
            )
            + '<input type="radio" name="plan" value="'
            + item
            + '"'
            + (' checked=""' if checked else "")
            + (' disabled=""' if off else "")
            + ' aria-hidden="true" tabindex="-1"/></span><span data-part="radio-label" id="label-'
            + item
            + '">'
            + label
            + "</span></label>"
        )
    return root + "</div>"


css = """[data-slot="radio-group"]{display:grid;inline-size:100%;min-inline-size:0;gap:var(--ui-radio-group-option-gap);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);color:var(--ui-color-foreground);}
[data-part="radio-option"]{display:flex;align-items:center;gap:var(--ui-radio-group-label-gap);min-inline-size:0;}
[data-part="radio-label"]{min-inline-size:0;overflow-wrap:anywhere;font-weight:var(--ui-font-weight-medium);}
[data-slot="radio-group-item"]{box-sizing:border-box;position:relative;display:inline-flex;flex:none;align-items:center;justify-content:center;inline-size:var(--ui-radio-group-size);block-size:var(--ui-radio-group-size);border:var(--ui-border-width) solid var(--ui-color-input);border-radius:50%;background:transparent;outline:none;}
[data-slot="radio-group-item"][aria-checked="true"]{border-color:var(--ui-color-primary);background:var(--ui-color-primary);}
[data-slot="radio-group-indicator"]{display:flex;align-items:center;justify-content:center;inline-size:100%;block-size:100%;}
.cn-radio-group-indicator-icon{inline-size:var(--ui-radio-group-dot-size);block-size:var(--ui-radio-group-dot-size);border-radius:50%;background:var(--ui-color-primary-foreground);}
[data-slot="radio-group-item"]>input[type="radio"]{position:absolute;inline-size:1px;block-size:1px;padding:0;margin:0;opacity:0;clip-path:inset(50%);pointer-events:none;}
[data-slot="radio-group-item"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="radio-group-item"][data-disabled]{opacity:0.5;cursor:not-allowed;}
[data-slot="radio-group"][aria-invalid="true"] [data-slot="radio-group-item"]{border-color:var(--ui-color-destructive);}
"""
default = radio()
author(
    "radio-group",
    parts={
        "group": part(
            "RadioGroup", "radio-group", "Actual named mutually exclusive composite."
        ),
        "control": part(
            "RadioGroupItem",
            "radio-group-item",
            "Visible source span role radio, not a second native radio.",
        ),
        "indicator": part(
            "RadioGroupItem",
            "radio-group-indicator",
            "Actual checked-only internal Indicator.",
        ),
        "dot": part(
            "RadioGroupItem",
            "",
            "Actual internal empty dot span.",
            selector=".cn-radio-group-indicator-icon",
        ),
        "form-input": part(
            "RadioGroupItem",
            "",
            "Actual hidden native radio form proxy.",
            selector='[data-slot="radio-group-item"]>input[type="radio"]',
        ),
        "option": part(
            "RadioGroupItem",
            "",
            "Caller native label row.",
            selector='[data-part="radio-option"]',
            caller=True,
        ),
        "label": part(
            "RadioGroupItem",
            "",
            "Caller readable option text explicitly names the visible custom radio.",
            selector='[data-part="radio-label"]',
            caller=True,
        ),
    },
    css=css,
    default=default,
    stories=[
        fixture("basic", default, {"value": "basic"}),
        fixture("pro", radio(value="pro"), {"value": "pro"}),
        fixture("error", radio(invalid=True), {"aria-invalid": True}),
        fixture("disabled", radio(disabled=True), {"disabled": True}),
        fixture("readonly", radio(readOnly=True), {"readOnly": True}),
        fixture("rtl", radio(rtl=True), {"directionProvider": "rtl", "dir": "rtl"}),
        fixture(
            "focused",
            default,
            steps=[
                {"action": "focus", "part": "control", "index": 0, "keyboard": True}
            ],
        ),
    ],
    layout="Actual visible16px source radios contain the checked-only8px primary-foreground dot and the real hidden native form input. No duplicate synthetic native control or decorative classification is introduced. Native control/label gap8px is retained;12px option spacing is an explicit caller layout decision because Root supplies no option layout. The selected background/border follows native primary roles; invalid styling changes border while readable group help/error describes the issue. Checked value stays singular, native form name/value remains plan, and labels explicitly name the actual visible roles. Disabled fades the control; readOnly stays focusable and visually distinct from disabled. Arrow/Space selection, Enter nonactivation, Home/End nonhandling and controlled cancellation follow actual source composite behavior. RTL keyboard composition requires the real DirectionProvider plus HTML direction.",
    variants={
        "state": "actual checked, disabled, readOnly and caller invalid semantics; not invented variant props"
    },
    measurements=[
        measurement("radio-group", i, path, role)
        for i, path, role in [
            ("2064:565", "width", "size"),
            ("2064:520", "width", "dotSize"),
            ("2240:3943", "layout.gap", "labelGap"),
        ]
    ],
)

add_tokens(
    "slider",
    dict(
        trackSize=dim(
            observed("slider", "2015:428", "height"), "Native track thickness."
        ),
        thumbSize=dim(
            observed("slider", "2013:281", "width"), "Native thumb diameter."
        ),
        radius=dim(
            observed("slider", "2015:428", "cornerRadius.0"),
            "Native fully rounded track.",
        ),
        verticalSize=dim(
            160,
            "Explicit reference vertical control extent; native320px specimen is not mandatory runtime height.",
        ),
    ),
)


def slider(values=(40,), *, vertical=False, disabled=False, invalid=False, rtl=False):
    name = "Playback volume" if len(values) == 1 else "Playback range"
    description = (
        "Percent from zero to one hundred."
        if len(values) == 1
        else "Percent from zero to one hundred; first handle is start, second handle is end."
    )
    axis = "vertical" if vertical else "horizontal"

    def position(value):
        return (
            "calc(var(--ui-slider-thumb-size)/2 + (100% - var(--ui-slider-thumb-size))*"
            + format(value / 100, ".6g")
            + ")"
        )

    start = position(min(values)) if len(values) > 1 else "0px"
    extent = (
        "calc((100% - var(--ui-slider-thumb-size))*"
        + format((max(values) - min(values)) / 100, ".6g")
        + ")"
        if len(values) > 1
        else position(values[0])
    )
    range_style = (
        "position:absolute;bottom:" + start + ";height:" + extent + ";width:inherit;"
        if vertical
        else "position:relative;inset-inline-start:"
        + start
        + ";width:"
        + extent
        + ";height:inherit;"
    )
    root = (
        '<div data-part="slider-field"><label data-part="slider-label" id="volume-label">'
        + name
        + '</label><div data-slot="slider" data-orientation="'
        + axis
        + '" aria-labelledby="volume-label"'
        + (' data-disabled=""' if disabled else "")
        + (' dir="rtl"' if rtl else "")
        + '><div class="cn-slider" data-orientation="'
        + axis
        + '"'
        + (' data-disabled=""' if disabled else "")
        + '><div data-slot="slider-track" data-orientation="'
        + axis
        + '"><div data-slot="slider-range" data-orientation="'
        + axis
        + '" style="'
        + range_style
        + '"></div></div>'
    )
    for index, value in enumerate(values):
        thumb_style = (
            "--position:"
            + position(value)
            + ";position:absolute;"
            + (
                "bottom:var(--position);left:50%;translate:-50% 50%;"
                if vertical
                else "inset-inline-start:var(--position);top:50%;translate:"
                + ("50%" if rtl else "-50%")
                + " -50%;"
            )
        )
        value_text = (
            str(value)
            + "%"
            + (
                (" start range" if index == 0 else " end range")
                if len(values) > 1
                else ""
            )
        )
        root += (
            '<div data-slot="slider-thumb" data-orientation="'
            + axis
            + '" data-index="'
            + str(index)
            + '"'
            + (' data-disabled=""' if disabled else "")
            + ' style="'
            + thumb_style
            + '"><input type="range" min="0" max="100" step="5" value="'
            + str(value)
            + '" aria-valuenow="'
            + str(value)
            + '" aria-valuetext="'
            + value_text
            + '" aria-orientation="'
            + axis
            + '" aria-labelledby="volume-label" aria-describedby="volume-help'
            + (" volume-error" if invalid else "")
            + '"'
            + (' disabled=""' if disabled else "")
            + (' aria-invalid="true"' if invalid else "")
            + "/></div>"
        )
    return (
        root
        + '</div></div><p data-part="slider-help" id="volume-help">'
        + description
        + "</p>"
        + (
            '<div data-part="slider-error" id="volume-error">This playback level is unavailable. Choose another level.</div>'
            if invalid
            else ""
        )
        + "</div>"
    )


css = """[data-slot="slider"]{inline-size:100%;min-inline-size:0;}
.cn-slider{position:relative;display:flex;align-items:center;inline-size:100%;min-block-size:var(--ui-slider-thumb-size);touch-action:none;user-select:none;}
[data-slot="slider-track"]{position:relative;flex:1;min-inline-size:0;block-size:var(--ui-slider-track-size);overflow:hidden;border-radius:var(--ui-slider-radius);background:var(--ui-color-muted);}
[data-slot="slider-range"]{border-radius:inherit;background:var(--ui-color-primary);}
[data-slot="slider-thumb"]{box-sizing:border-box;display:block;flex:none;inline-size:var(--ui-slider-thumb-size);block-size:var(--ui-slider-thumb-size);border:var(--ui-border-width) solid var(--ui-color-ring);border-radius:50%;background:var(--ui-palette-white);}
[data-slot="slider-thumb"]>input[type="range"]{position:absolute;inline-size:100%;block-size:100%;padding:0;margin:0;border:0;overflow:hidden;clip-path:inset(50%);white-space:nowrap;}
[data-slot="slider-thumb"]:has(>input:focus-visible), [data-slot="slider-thumb"]:hover:not([data-disabled]){box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
.cn-slider[data-disabled]{opacity:0.5;}
[data-slot="slider"][data-orientation="vertical"]{inline-size:var(--ui-slider-thumb-size);block-size:var(--ui-slider-vertical-size);}
.cn-slider[data-orientation="vertical"]{flex-direction:column;inline-size:100%;block-size:100%;}
[data-slot="slider-track"][data-orientation="vertical"]{inline-size:var(--ui-slider-track-size);block-size:100%;}
[data-part="slider-field"]{display:flex;flex-direction:column;min-inline-size:0;gap:8px;color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-part="slider-label"]{font-weight:var(--ui-font-weight-medium);}
[data-part="slider-help"]{margin:0;color:var(--ui-color-muted-foreground);}
[data-part="slider-error"]{margin:0;color:var(--ui-color-destructive);}
"""
default = slider()
stories = [
    fixture(
        "single",
        default,
        {"value": [40], "step": 5, "format": {"style": "unit", "unit": "percent"}},
    ),
    fixture(
        "range",
        slider((20, 80)),
        {"value": [20, 80], "format": {"style": "unit", "unit": "percent"}},
    ),
    fixture(
        "vertical", slider(vertical=True), {"value": [40], "orientation": "vertical"}
    ),
    fixture("disabled", slider(disabled=True), {"value": [40], "disabled": True}),
    fixture("error", slider(invalid=True), {"field": {"invalid": True}, "value": [40]}),
    fixture(
        "rtl",
        slider(rtl=True),
        {"value": [40], "directionProvider": "rtl", "dir": "rtl"},
    ),
    fixture("hovered", default, steps=[{"action": "hover", "part": "thumb"}]),
    fixture(
        "focused",
        default,
        steps=[{"action": "focus", "part": "input", "keyboard": True}],
    ),
]
for story in stories:
    story["inputs"].setdefault("format", {"style": "unit", "unit": "percent"})
    story["fixture"][
        "context"
    ] = "Actual Base UI Field.Root/Label/Description/Error; DirectionProvider where RTL, not arbitrary Root props."

author(
    "slider",
    parts={
        "root": part(
            "Slider",
            "slider",
            "Actual source Root, with deliberate one-value/range array cardinality.",
        ),
        "control": part(
            "Slider",
            "",
            "Actual private SliderPrimitive.Control, identified by the source cn-slider class.",
            selector=".cn-slider",
        ),
        "track": part(
            "Slider",
            "slider-track",
            "Actual private Track; orientation is primitive output.",
        ),
        "range": part(
            "Slider",
            "slider-range",
            "Actual private Indicator; position/extent are primitive inline style.",
        ),
        "thumb": part(
            "Slider",
            "slider-thumb",
            "Actual source Thumb div with primitive position/translate; not the focusable control itself.",
        ),
        "input": part(
            "Slider",
            "",
            "Actual nested native range input, with source min/max/value/keyboard behavior.",
            selector='[data-slot="slider-thumb"]>input[type="range"]',
        ),
        "field": part(
            "Slider",
            "",
            "Caller Base UI Field.Root context; not a claim shadcn Field automatically provides this context.",
            selector='[data-part="slider-field"]',
            caller=True,
        ),
        "label": part(
            "Slider",
            "",
            "Caller associated Field.Label.",
            selector='[data-part="slider-label"]',
            caller=True,
        ),
        "help": part(
            "Slider",
            "",
            "Caller Field.Description registered with actual input validation context.",
            selector='[data-part="slider-help"]',
            caller=True,
        ),
        "error": part(
            "Slider",
            "",
            "Caller Field.Error for concrete validation/recovery.",
            selector='[data-part="slider-error"]',
            caller=True,
        ),
    },
    css=css,
    default=default,
    stories=stories,
    layout="Native track4px/thumb12px and full track corner are reusable visual roles; fixed native100/140/320px track examples are not runtime widths. Thumb uses native fixed white surface and ring role; primitive inline position, translate, range percentage and clipping remain authoritative. Static edge-alignment fixtures use the equivalent thumb-size/available-travel calculation rather than a misleading center-aligned raw percentage. The hidden native range input remains the actual focus/keyboard control; parent :has(input:focus-visible) displays the ring without inventing a second slider role. This reference uses explicit arrays: raw wrapper creates two Thumb instances for scalar props, a documented limitation. It uses Root format unit=percent so single/range native value text conveys units and source start/end range suffixes. Root aria-labelledby is propagated, but Root aria-describedby is not a Thumb prop: actual Base UI Field.Root/Label/Description/Error context supplies the native input help/error instead. These primitives are explicit caller composition, not behavior attributed to the presentation-only shadcn Field. Both HTML dir and actual DirectionProvider are necessary for RTL primitive geometry/keys. True vertical Slider is forwarded by this wrapper and uses a selected160px extent. Source stepping, Home/End/Page/Shift behavior, array collision policy, disabled input Tab order, candidate cancellation and separate committed callbacks remain unchanged.",
    variants={
        "orientation": ["horizontal", "vertical"],
        "cardinality": "Explicit arrays; scalar wrapper quirk retained",
        "thumbAlignment": "Source default edge; source props may override",
    },
    measurements=[
        measurement("slider", i, path, role)
        for i, path, role in [
            ("2015:428", "height", "trackSize"),
            ("2013:281", "width", "thumbSize"),
            ("2013:281", "fills", "native fixed thumb surface"),
        ]
    ],
)


for slug in ["tabs", "toggle-group", "radio-group", "slider"]:
    f = LIB / "components" / slug
    u = read(f / "ux.json")
    u["referenceDecision"] = {
        "tabs": "Concrete summary/details values, registered client relations and keepMounted hidden panels are caller fixtures. Reference scope is horizontal because the pinned wrapper does not forward orientation; actual DirectionProvider enables RTL primitive navigation.",
        "toggle-group": "Concrete formatting values remain arrays; standalone Toggle has its own boolean and module. Horizontal reference scope preserves the raw orientation limitation. Actual numeric --gap and CVA classes supply spacing/size/variant styling.",
        "radio-group": "Named mutually exclusive delivery options retain native hidden form values. Concrete group help/error and readonly/disabled examples are caller composition; actual DirectionProvider enables RTL composite navigation.",
        "slider": "Array values deliberately control wrapper Thumb cardinality. Actual Base UI Field context supplies input descriptions/errors and format unit=percent supplies meaningful native value text; raw Root aria-describedby alone does not propagate to private Thumb inputs. Both DirectionProvider and HTML dir enable actual RTL geometry/keys.",
    }[slug]
    if slug == "slider":
        u["sourceRule"] = u["sourceRule"].replace(
            "This reference explicitly uses value={[40]} for one thumb and arrays for ranges.",
            "This reference explicitly uses value={[40]} for one thumb and arrays for ranges, with format={style:unit,unit:percent}.",
        )
        suffix = "Root aria-describedby is a div prop, not forwarded to private Thumb input props. The selected real Base UI Field.Root/Label/Description/Error composition supplies native input help/error context; the shadcn Field wrapper itself is presentation-only."
        u["sourceRule"] = (
            u["sourceRule"].replace(" " + suffix, "").strip() + " " + suffix
        )
        u[
            "referenceDecision"
        ] += " Caller-forced invalid state explicitly uses Field.Error match=true; invalid styling alone does not manufacture validityData errors."
        u.setdefault("sourceFiles", []).extend(
            p
            for p in [
                "sources/base-ui-1.9.0/field/root/FieldRoot.mjs.source",
                "sources/base-ui-1.9.0/field/description/FieldDescription.mjs.source",
                "sources/base-ui-1.9.0/direction-provider/DirectionProvider.mjs.source",
            ]
            if p not in u.get("sourceFiles", [])
        )
    write(f / "ux.json", u)
    record = read(f / "validation/completeness.json")
    profile = read(ROOT / "tools/completeness/profiles.json")["profiles"][
        record["profile"]
    ]
    for requirement in profile["requirements"]:
        if requirement["domain"] == "ux":
            for item in record["requirements"][requirement["id"]].get("evidence", []):
                item["sha256"] = sha(f / "ux.json")
    write(f / "validation/completeness.json", record)
