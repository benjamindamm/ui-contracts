"""Labels, proportional media and empty states with actual source/caller parts."""

from semantic_author import *


def part(declaration, slot, description, ownership="actual wrapper"):
    return {
        "kind": "element",
        "declaration": declaration,
        "selector": '[data-slot="' + slot + '"]',
        "description": description,
        "ownership": ownership,
    }


def fixture(id, html, inputs=None):
    return {
        "id": id,
        "name": id.replace("-", " ").capitalize(),
        "inputs": inputs or {},
        "visualState": "default",
        "fixture": {"html": html},
        "steps": [],
        "expectation": "Actual semantic source parts consume domain values; caller-owned content and associations stay explicit.",
    }


def color(hex, description):
    value = hex.lstrip("#")
    return token(
        "color",
        {
            "colorSpace": "srgb",
            "components": [int(value[i : i + 2], 16) / 255 for i in [0, 2, 4]],
            "alpha": 1,
        },
        description,
    )


add_tokens(
    "label",
    {
        "disabledOpacity": token(
            "number",
            0.5,
            "Chosen caller disabled-field presentation; Label itself has no disabled prop.",
        )
    },
)

# A normal native label has no built-in disabled prop or automatic field gap.
# Disabled presentation belongs to an explicitly described caller field context.
label = '<div data-part="label-field"><label data-slot="label" for="label-project">Project name</label><input id="label-project" type="text"></div>'
label_disabled = label.replace(
    'data-part="label-field"', 'data-part="label-field" data-disabled="true"'
).replace('type="text"', 'type="text" disabled')
author(
    "label",
    parts={
        "label": part(
            "Label", "label", "Native label; caller supplies htmlFor/target ID."
        ),
        "field": {
            "kind": "element",
            "declaration": "Label",
            "selector": '[data-part="label-field"]',
            "description": "Optional caller-owned field arrangement and disabled presentation context.",
            "ownership": "caller composition",
        },
    },
    css="""
[data-slot="label"] { display:flex; align-items:center; gap:var(--ui-control-label-gap); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); font-weight:var(--ui-font-weight-medium); user-select:none; }
[data-part="label-field"] { display:grid; gap:var(--ui-control-label-gap); min-inline-size:0; }
[data-part="label-field"][data-disabled="true"] [data-slot="label"] { opacity:var(--ui-label-disabled-opacity); cursor:default; }
""",
    stories=[
        fixture("named-input", label, {"htmlFor": "label-project"}),
        fixture(
            "disabled-host-field",
            label_disabled,
            {"htmlFor": "label-project", "hostDisabled": True},
        ),
        fixture(
            "rtl",
            label.replace(
                'data-part="label-field"', 'data-part="label-field" dir="rtl"'
            ),
            {"dir": "rtl"},
        ),
    ],
    default=label,
    layout="Label is the actual native label wrapper, not an inferred FieldLabel primitive or automatic ARIA association. The source Label page itself depicts a FieldLabel instance from the same kit; its20px row and8px gap support the shared14/20px medium text and8px arrangement role. Optional field spacing and disabled opacity are explicitly caller context; no disabled prop is invented for Label. The host must bind htmlFor to a real labelable control and disable that control separately. Source instance widths are not runtime label widths. Logical layout supports RTL.",
    variants={
        "disabledContext": {"callerAttribute": "data-disabled", "publicProp": False}
    },
    measurements=[
        {
            "sourceObservations": "../../figma/semantic-measurements/label.json",
            "sourceNodeId": "2084:2081",
            "observed": "20px row;8px gap; actual instance refers to FieldLabel1930:418",
            "semanticTokens": [
                "semantic.control.labelGap",
                "semantic.font.sizeBody",
                "semantic.font.lineHeightBody",
            ],
            "decision": "Shared body typography is an explicit reference role; no automatic FieldLabel API is attributed to Label.",
        }
    ],
)

# Required ratio is a source runtime property, not a design-node dimension.
# Native gray preview uses10px corners/clipping and384×216(16:9).
add_tokens(
    "aspect-ratio",
    {
        "radius": dim(
            observed("aspect-ratio", "1862:994", "cornerRadius.0"),
            "Native proportional media corner.",
        ),
        "surface": color(
            observed("aspect-ratio", "1862:994", "fills.0.color"),
            "Native gray/6 media preview surface; fixed neutral role, not a mode alias.",
        ),
    },
)
image = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 90"%3E%3Cpath fill="%23c9e8f4" d="M0 0h160v90H0z"/%3E%3Cpath fill="%235d6b7a" d="m0 60 45-45 50 55 35-35 30 25v30H0z"/%3E%3Cpath fill="%235ba9c8" d="M0 65h160v25H0z"/%3E%3C/svg%3E'
# Attribute quotes inside a data URL are entity-encoded for reusable HTML.
image = image.replace('"', "&quot;")


def ratio_html(ratio="16 / 9", rtl=False):
    return (
        '<div data-slot="aspect-ratio" style="--ratio:'
        + ratio
        + '"'
        + (' dir="rtl"' if rtl else "")
        + '><img src="'
        + image
        + '" alt="Mountain lake at sunrise"></div>'
    )


author(
    "aspect-ratio",
    parts={
        "frame": part(
            "AspectRatio",
            "aspect-ratio",
            "Actual source ratio frame; ratio prop supplies --ratio.",
        ),
        "media": {
            "kind": "element",
            "declaration": "AspectRatio",
            "selector": '[data-slot="aspect-ratio"] > img',
            "description": "Explicit caller image with meaningful alt and crop policy.",
            "ownership": "caller children",
        },
    },
    css="""
[data-slot="aspect-ratio"] { position:relative; min-inline-size:0; aspect-ratio:var(--ratio); overflow:hidden; border-radius:var(--ui-aspect-ratio-radius); background:var(--ui-aspect-ratio-surface); }
[data-slot="aspect-ratio"] > img { display:block; inline-size:100%; block-size:100%; object-fit:cover; }
""",
    stories=[
        fixture("landscape", ratio_html(), {"ratio": 16 / 9}),
        fixture("square", ratio_html("1"), {"ratio": 1}),
        fixture("portrait", ratio_html("9 / 16"), {"ratio": 9 / 16}),
        fixture("rtl", ratio_html(rtl=True), {"ratio": 16 / 9, "dir": "rtl"}),
    ],
    default=ratio_html(),
    layout="The actual wrapper sets --ratio from its required number prop. Caller precondition is finite positive ratio; there is no invented runtime validation/default. Native384×216 is one16:9 specimen, not a fixed output width.10px clipped corners and gray/6 preview surface retain observed visual values; the neutral surface is deliberately fixed rather than pretending it is a theme mode. Source docs explicitly show16:9,1:1 and9:16 examples and caller object-cover media. This reference adopts cover cropping with meaningful alt; the small vector image is independently authored test media, not native kit imagery. Intrinsic parent width controls both dimensions; child loading and announcements remain caller-owned.",
    variants={
        "ratio": {
            "prop": "ratio",
            "runtimeProperty": "--ratio",
            "precondition": "finite positive number",
        }
    },
    runtime={
        "--ratio": {
            "source": "AspectRatio ratio prop; pinned aspect-ratio.tsx.source sets style[--ratio]",
            "purpose": "Dimensionless required aspect ratio, evaluated by CSS aspect-ratio.",
        }
    },
    measurements=[
        {
            "sourceNodeId": "1862:994",
            "observationPath": "width,height,cornerRadius,fills",
            "observed": {
                "width": 384,
                "height": 216,
                "radius": 10,
                "surface": "#D9D9D9",
            },
            "semanticTokens": [
                "components.aspect-ratio.radius",
                "components.aspect-ratio.surface",
            ],
            "decision": "Keep width fluid, ratio caller-controlled, native clipping/radius/surface semantic.",
        }
    ],
)

supplement = read(LIB / "figma/semantic-measurements/empty-header.json")["observation"]
lookup = {}


def walk(node):
    lookup[node["id"]] = node
    for child in node.get("children", []):
        walk(child)


walk(supplement)
add_tokens(
    "empty",
    {
        "padding": dim(
            observed("empty", "2147:1196", "layout.padding.0"),
            "Native empty-state inset.",
        ),
        "gap": dim(
            observed("empty", "2147:1196", "layout.gap"),
            "Native empty-state section gap.",
        ),
        "radius": dim(
            observed("empty", "2147:1196", "cornerRadius.0"),
            "Native empty-state corner.",
        ),
        "headerGap": dim(
            observed("empty", "2147:1198", "layout.gap"),
            "Native icon/title/description spacing.",
        ),
        "contentMax": dim(
            observed("empty", "2147:1198", "width"),
            "Native content width reused as max-width, not forced width.",
        ),
        "iconBox": dim(lookup["2147:1199"]["width"], "Native icon surface32px."),
        "iconSize": dim(lookup["2147:1200"]["width"], "Native icon glyph16px."),
        "iconRadius": dim(
            lookup["2147:1199"]["cornerRadius"][0], "Native icon10px corner."
        ),
        "titleSize": dim(
            lookup["2147:1202"]["text"]["fontSize"],
            "Actual native Empty title18px; frame stub20px height is not text line height.",
        ),
        "titleLine": dim(
            lookup["2147:1202"]["text"]["lineHeight"],
            "Actual text28px line, retained without clipping to20px frame.",
        ),
    },
)


def empty_html(media=True, rtl=False):
    return (
        '<div data-slot="empty"'
        + (' dir="rtl"' if rtl else "")
        + '><div data-slot="empty-header">'
        + (
            '<div data-slot="empty-icon" data-variant="icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 7h16v13H4zM8 7V4h8v3" fill="none" stroke="currentColor"/></svg></div>'
            if media
            else ""
        )
        + '<div data-slot="empty-title"><h2>No documents</h2></div><div data-slot="empty-description">Upload a document to begin.</div></div><div data-slot="empty-content"><button type="button">Upload document</button></div></div>'
    )


author(
    "empty",
    parts={
        k: part(d, s, t)
        for k, d, s, t in [
            (
                "surface",
                "Empty",
                "empty",
                "Empty collection surface, chosen after successful loading.",
            ),
            (
                "header",
                "EmptyHeader",
                "empty-header",
                "Centered icon/title/description stack.",
            ),
            (
                "media",
                "EmptyMedia",
                "empty-icon",
                "Optional actual EmptyMedia slot, supplementary to text.",
            ),
            (
                "title",
                "EmptyTitle",
                "empty-title",
                "Title wrapper with caller heading.",
            ),
            (
                "description",
                "EmptyDescription",
                "empty-description",
                "Actual runtime div despite p-shaped source type annotation.",
            ),
            (
                "content",
                "EmptyContent",
                "empty-content",
                "Caller recovery content/actions.",
            ),
        ]
    },
    css="""
[data-slot="empty"] { box-sizing:border-box; display:flex; flex-direction:column; align-items:center; justify-content:center; min-inline-size:0; inline-size:100%; gap:var(--ui-empty-gap); padding:var(--ui-empty-padding); border:var(--ui-border-width) dashed var(--ui-color-border); border-radius:var(--ui-empty-radius); text-align:center; font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); color:var(--ui-color-foreground); overflow-wrap:anywhere; }
[data-slot="empty-header"] { display:flex; flex-direction:column; align-items:center; gap:var(--ui-empty-header-gap); max-inline-size:var(--ui-empty-content-max); min-inline-size:0; }
[data-slot="empty-icon"] { display:flex; flex:none; align-items:center; justify-content:center; }
[data-slot="empty-icon"][data-variant="icon"] { inline-size:var(--ui-empty-icon-box); block-size:var(--ui-empty-icon-box); border-radius:var(--ui-empty-icon-radius); background:var(--ui-color-muted); }
[data-slot="empty-icon"] > svg { inline-size:var(--ui-empty-icon-size); block-size:var(--ui-empty-icon-size); }
[data-slot="empty-title"] { font-size:var(--ui-empty-title-size); line-height:var(--ui-empty-title-line); font-weight:var(--ui-font-weight-medium); }
[data-slot="empty-title"] > h2 { margin:0; font:inherit; }
[data-slot="empty-description"] { color:var(--ui-color-muted-foreground); }
[data-slot="empty-content"] { display:flex; flex-direction:column; align-items:center; min-inline-size:0; max-inline-size:var(--ui-empty-content-max); gap:var(--ui-empty-header-gap); }
""",
    stories=[
        fixture("empty-with-recovery", empty_html()),
        fixture("text-only", empty_html(False)),
        fixture(
            "default-media",
            empty_html().replace('data-variant="icon"', 'data-variant="default"'),
            {"mediaVariant": "default"},
        ),
        fixture("rtl", empty_html(rtl=True), {"dir": "rtl"}),
    ],
    default=empty_html(),
    layout="Empty uses all six actual wrappers. Runtime EmptyDescription is a div even though its TypeScript props inherit p; the HTML projection follows runtime output. Native24px padding,16px section gap,14px corners,8px header gap,32px icon surface/16px glyph and10px icon corners are retained.384px text stack is an upper bound rather than fixed specimen width. A deeper native read finds18/28px title text inside a20px frame: the reference preserves text metrics and intrinsic height, avoiding native frame clipping. Title is a caller-supplied heading. Dashed outline is this chosen empty-collection composition, not a new public variant. Loading/error decisions and recovery actions belong to the caller; no automatic fetch/upload lifecycle is invented.",
    variants={
        "media": {
            "declaration": "EmptyMedia",
            "prop": "variant",
            "attribute": "data-variant",
            "values": ["default", "icon"],
        }
    },
    measurements=[
        {
            "sourceNodeId": "2147:1196",
            "observationPath": "layout.padding,layout.gap,cornerRadius",
            "semanticTokens": [
                "components.empty.padding",
                "components.empty.gap",
                "components.empty.radius",
            ],
        },
        {
            "sourceObservations": "../../figma/semantic-measurements/empty-header.json",
            "sourceNodeId": "2147:1202",
            "observationPath": "text",
            "semanticTokens": [
                "components.empty.titleSize",
                "components.empty.titleLine",
            ],
            "decision": "Prefer actual text18/28px over enclosing20px clipped frame height.",
        },
    ],
)
