"""Semantic content surfaces: source anatomy, measured values and explicit layouts."""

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
        "expectation": "Content keeps its native meaning; caller content and composition own updates/actions. Semantic source adapter styles match actual slots.",
    }


def measurement(node, path, token):
    return {"sourceNodeId": node, "observationPath": path, "semanticToken": token}


# CARD: actual seven exported slots. Header action is optional content, not a
# fabricated Card variant. Compact metrics are an explicit reference decision.
add_tokens(
    "card",
    {
        "radius": dim(
            observed("card", "1932:3293", "cornerRadius.0"), "Native card corner."
        ),
        "gap": dim(
            observed("card", "1932:3293", "layout.gap"), "Native card section gap."
        ),
        "padding": dim(
            observed("card", "1932:859", "layout.padding.1"),
            "Native header/footer inset.",
        ),
        "headerGap": dim(
            observed("card", "1932:859", "layout.gap"),
            "Native heading/description spacing.",
        ),
        "titleSize": dim(
            observed("card", "1932:820", "text.fontSize"), "Native medium card title."
        ),
        "titleLine": dim(
            observed("card", "1932:820", "text.lineHeight"),
            "Native medium card title line.",
        ),
        "compactGap": dim(
            12,
            "Chosen compact spacing for the source-supported sm API; not a measured native sm master.",
        ),
        "compactTitle": dim(
            14, "Chosen compact title matching observed alternate14px card title."
        ),
        "compactTitleLine": dim(
            20, "Chosen compact line height matching alternate native title."
        ),
    },
)


def card(size="default", action=True, rtl=False):
    return (
        '<div data-slot="card" data-size="'
        + size
        + '"'
        + (' dir="rtl"' if rtl else "")
        + '><div data-slot="card-header"><div data-slot="card-title"><h2>Project overview</h2></div><div data-slot="card-description">Current project status</div>'
        + (
            '<div data-slot="card-action"><button type="button">More actions</button></div>'
            if action
            else ""
        )
        + '</div><div data-slot="card-content"><p>Three tasks remain.</p></div><div data-slot="card-footer"><button type="button">View project</button></div></div>'
    )


card_css = """
[data-slot="card"] { box-sizing:border-box; display:flex; flex-direction:column; min-inline-size:0; gap:var(--ui-card-gap); padding-block-start:var(--ui-card-padding); border:var(--ui-border-width) solid var(--ui-color-border); border-radius:var(--ui-card-radius); background:var(--ui-color-background); color:var(--ui-color-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); overflow-wrap:anywhere; }
[data-slot="card-header"] { display:grid; grid-template-columns:minmax(0,1fr) auto; grid-template-rows:auto auto; align-items:start; gap:var(--ui-card-header-gap); padding-inline:var(--ui-card-padding); }
[data-slot="card-title"] { grid-column:1; font-size:var(--ui-card-title-size); line-height:var(--ui-card-title-line); font-weight:var(--ui-font-weight-medium); }
[data-slot="card-title"] > h2 { margin:0; font:inherit; }
[data-slot="card-description"] { grid-column:1; color:var(--ui-color-muted-foreground); }
[data-slot="card-action"] { grid-column:2; grid-row:1 / span 2; justify-self:end; }
[data-slot="card-content"] { min-inline-size:0; padding-inline:var(--ui-card-padding); }
[data-slot="card-content"] > p { margin:0; }
[data-slot="card-footer"] { display:flex; flex-wrap:wrap; align-items:center; gap:var(--ui-card-header-gap); padding:var(--ui-card-padding); border-radius:0 0 var(--ui-card-radius) var(--ui-card-radius); background:var(--ui-color-muted); }
[data-slot="card"][data-size="sm"] { gap:var(--ui-card-compact-gap); padding-block-start:var(--ui-card-compact-gap); }
[data-slot="card"][data-size="sm"] [data-slot="card-title"] { font-size:var(--ui-card-compact-title); line-height:var(--ui-card-compact-title-line); }
"""
author(
    "card",
    sourcePartMap={
        "1932:860": ["header", "title", "description", "action"],
        "2203:7511": ["header", "title", "description", "action"],
        "1932:931": ["footer"],
    },
    parts={
        key: part(decl, slot, desc)
        for key, decl, slot, desc in [
            (
                "surface",
                "Card",
                "card",
                "Content grouping surface, not an automatic landmark or action.",
            ),
            (
                "header",
                "CardHeader",
                "card-header",
                "Title/description grid and optional action placement.",
            ),
            (
                "title",
                "CardTitle",
                "card-title",
                "Title wrapper; caller supplies a real heading.",
            ),
            ("description", "CardDescription", "card-description", "Supporting text."),
            (
                "action",
                "CardAction",
                "card-action",
                "Optional caller actions, with their own native semantics.",
            ),
            ("content", "CardContent", "card-content", "Fluid body content."),
            (
                "footer",
                "CardFooter",
                "card-footer",
                "Wrapped caller footer actions or text.",
            ),
        ]
    },
    css=card_css,
    stories=[
        fixture("default-with-action", card()),
        fixture("compact", card("sm"), {"size": "sm"}),
        fixture("without-action", card(action=False)),
        fixture("rtl", card(rtl=True), {"dir": "rtl"}),
    ],
    default=card(),
    layout="Card keeps intrinsic content height, fluid width,16px section spacing/insets and14px native corners. Native header/footer sample widths are not fixed runtime dimensions. The seven actual exported wrappers own distinct semantic parts. Native typography varies across specimens; the reference selects the observed16/24px medium title and14/20px body, with native headings explicitly supplied by the caller. The public sm size has no identified native sm master:12px section gap and14/20px title are an explicit compact reference choice, not a fabricated observation. RTL uses logical layout; footer actions wrap. No Card-specific activation event is invented.",
    variants={
        "size": {"prop": "size", "attribute": "data-size", "values": ["default", "sm"]},
        "direction": {"prop": "dir", "values": ["ltr", "rtl"]},
    },
    measurements=[
        measurement("1932:3293", "cornerRadius.0", "components.card.radius"),
        measurement("1932:3293", "layout.gap", "components.card.gap"),
        measurement("1932:859", "layout.padding.1", "components.card.padding"),
        measurement("1932:820", "text.fontSize", "components.card.titleSize"),
    ],
)

# BADGE: CVA classes are the actual variant selectors; the default span remains
# plain informative text. A caller-rendered anchor has native link semantics.
add_tokens(
    "badge",
    {
        "height": dim(
            observed("badge", "1868:494", "height"), "Native badge outer height."
        ),
        "paddingInline": dim(
            observed("badge", "1868:494", "layout.padding.1"), "Native inline inset."
        ),
        "paddingBlock": dim(
            observed("badge", "1868:494", "layout.padding.0"), "Native block inset."
        ),
        "gap": dim(
            observed("badge", "1868:494", "layout.gap"), "Native icon/text gap."
        ),
        "radius": dim(
            observed("badge", "1868:494", "cornerRadius.0"),
            "Native badge rounded radius.",
        ),
        "fontSize": dim(
            observed("badge", "1868:310", "text.fontSize"), "Native badge12px text."
        ),
        "lineHeight": dim(
            observed("badge", "1868:310", "text.lineHeight"), "Native badge16px line."
        ),
        "iconSize": dim(
            observed("badge", "1868:927", "width"), "Native optional12px icon."
        ),
    },
)


def badge(variant="default", link=False, icon=False):
    return (
        ('<a href="#review-details"' if link else "<span")
        + ' data-slot="badge" class="cn-badge cn-badge-variant-'
        + variant
        + '">'
        + (
            '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" stroke="currentColor"/></svg>'
            if icon
            else ""
        )
        + "Pending review"
        + ('</a><p id="review-details">Review details</p>' if link else "</span>")
    )


badge_css = """
[data-slot="badge"] { box-sizing:border-box; display:inline-flex; align-items:center; justify-content:center; flex:none; inline-size:fit-content; min-block-size:var(--ui-badge-height); gap:var(--ui-badge-gap); padding:var(--ui-badge-padding-block) var(--ui-badge-padding-inline); border:var(--ui-border-width) solid transparent; border-radius:var(--ui-badge-radius); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-badge-font-size); line-height:var(--ui-badge-line-height); font-weight:var(--ui-font-weight-medium); white-space:nowrap; text-decoration:none; }
[data-slot="badge"] > svg { inline-size:var(--ui-badge-icon-size); block-size:var(--ui-badge-icon-size); flex:none; }
.cn-badge-variant-default { background:var(--ui-color-primary); color:var(--ui-color-primary-foreground); }
.cn-badge-variant-secondary { background:var(--ui-color-secondary); color:var(--ui-color-secondary-foreground); }
.cn-badge-variant-destructive { background:var(--ui-color-destructive-subtle); color:var(--ui-color-destructive); }
.cn-badge-variant-outline { border-color:var(--ui-color-border); background:transparent; color:var(--ui-color-foreground); }
.cn-badge-variant-ghost { background:transparent; color:var(--ui-color-foreground); }
.cn-badge-variant-link { background:transparent; color:var(--ui-color-primary); }
a[data-slot="badge"]:hover { text-decoration:underline; }
a[data-slot="badge"]:focus-visible { outline:var(--ui-focus-width) solid var(--ui-color-ring); outline-offset:var(--ui-focus-width); box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow); }
"""
author(
    "badge",
    parts={
        "badge": part(
            "Badge",
            "badge",
            "Default informative span or explicit caller native render override.",
        ),
        "icon": {
            "kind": "element",
            "declaration": "Badge",
            "selector": '[data-slot="badge"] > svg',
            "description": "Optional supplementary caller icon.",
            "ownership": "caller children",
        },
    },
    css=badge_css,
    stories=[
        fixture(v, badge(v), {"variant": v})
        for v in ["default", "secondary", "destructive", "outline", "ghost", "link"]
    ]
    + [
        fixture("with-icon", badge(icon=True)),
        fixture(
            "native-link-hover",
            badge("link", link=True),
            {"variant": "link", "render": "a"},
            "hovered",
            [{"action": "hover", "part": "badge"}],
        ),
        fixture(
            "native-link-focus",
            badge("link", link=True),
            {"variant": "link", "render": "a"},
            "focused",
            [{"action": "focus", "part": "badge", "keyboard": True}],
        ),
    ],
    default=badge(),
    layout="Badge uses the actual six CVA variant classes and native22px minimum height,8/2px insets,4px gap,12/16px medium text and12px optional glyph. Native sample widths depend on wording and are never fixed. Borders are included in the22px box; content may enlarge it. The default informative span is not focusable or activatable. Only explicit caller anchor rendering gets hover/focus link rules and a real destination; variant=link alone does not invent link semantics.",
    variants={
        "variant": {
            "prop": "variant",
            "classes": [
                "cn-badge-variant-" + v
                for v in [
                    "default",
                    "secondary",
                    "destructive",
                    "outline",
                    "ghost",
                    "link",
                ]
            ],
        }
    },
    measurements=[
        measurement("1868:494", "height", "components.badge.height"),
        measurement("1868:494", "layout.padding", "components.badge.paddingInline"),
        measurement("1868:310", "text", "components.badge.fontSize"),
    ],
)

# Native separator has zero geometric height/width because its visible thickness
# is a stroke. The source wrapper explicitly uses1px and data-horizontal/vertical.
separator = '<div role="separator" aria-orientation="horizontal" data-orientation="horizontal" data-slot="separator"></div>'
vertical = '<div style="display:flex;block-size:6rem"><span>Before</span><div role="separator" aria-orientation="vertical" data-orientation="vertical" data-slot="separator"></div><span>After</span></div>'
author(
    "separator",
    parts={
        "separator": part(
            "Separator", "separator", "Nonfocusable orientation-aware content boundary."
        )
    },
    css="""
[data-slot="separator"] { box-sizing:border-box; flex:none; border:0; background:var(--ui-color-border); }
[data-slot="separator"][data-orientation="horizontal"] { block-size:var(--ui-border-width); inline-size:100%; }
[data-slot="separator"][data-orientation="vertical"] { inline-size:var(--ui-border-width); align-self:stretch; }
""",
    stories=[
        fixture("horizontal", separator, {"orientation": "horizontal"}),
        fixture("vertical", vertical, {"orientation": "vertical"}),
    ],
    default=separator,
    layout="Actual selected BaseUI1.9 state is data-orientation=horizontal/vertical. The pinned wrapper utility text targets data-horizontal/data-vertical, which this runtime does not emit; the semantic adapter deliberately binds the observed actual orientation attribute without modifying upstream bytes. The native0px path dimensions describe a stroked line, not an invisible runtime element: the pinned wrapper explicitly supplies1px thickness, mapped to the semantic border width. Horizontal stretches across available width; vertical stretches to its flex/grid host block extent. Native100/120px specimen lengths remain host examples. No drag/resize or keyboard focus semantics are invented.",
    variants={
        "orientation": {
            "prop": "orientation",
            "attribute": "data-orientation",
            "values": ["horizontal", "vertical"],
        }
    },
)

add_tokens(
    "kbd",
    {
        "height": dim(observed("kbd", "1986:1863", "height"), "Native keycap height."),
        "radius": dim(
            observed("kbd", "1986:1863", "cornerRadius.0"), "Native keycap corner."
        ),
        "padding": dim(
            observed("kbd", "1986:1863", "layout.padding.1"),
            "Native keycap inline inset.",
        ),
        "gap": dim(
            observed("kbd", "1986:1863", "layout.gap"),
            "Native keycap/group spacing reference.",
        ),
        "fontSize": dim(
            observed("kbd", "1986:1604", "text.fontSize"), "Native key glyph text."
        ),
        "lineHeight": dim(
            observed("kbd", "1986:1604", "text.lineHeight"), "Native key glyph line."
        ),
    },
)
kbd = '<p>Save with <kbd data-slot="kbd-group"><kbd data-slot="kbd">Ctrl</kbd> + <kbd data-slot="kbd">S</kbd></kbd>.</p>'
author(
    "kbd",
    parts={
        "key": part(
            "Kbd", "kbd", "Native keyboard-input notation, not shortcut registration."
        ),
        "group": part("KbdGroup", "kbd-group", "Native kbd grouping of the notation."),
    },
    css="""
[data-slot="kbd"] { box-sizing:border-box; display:inline-flex; align-items:center; justify-content:center; min-inline-size:0; min-block-size:var(--ui-kbd-height); padding-inline:var(--ui-kbd-padding); border-radius:var(--ui-kbd-radius); background:var(--ui-color-muted); color:var(--ui-color-muted-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-kbd-font-size); line-height:var(--ui-kbd-line-height); font-weight:var(--ui-font-weight-normal); user-select:none; pointer-events:none; }
[data-slot="kbd-group"] { display:inline-flex; flex-wrap:wrap; align-items:center; gap:var(--ui-kbd-gap); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; }
""",
    stories=[
        fixture("shortcut-group", kbd),
        fixture("single-key", '<kbd data-slot="kbd">Enter</kbd>'),
        fixture("long-key", '<kbd data-slot="kbd">Page Down</kbd>'),
    ],
    default=kbd,
    layout="The actual two exports render native kbd elements.20px minimum keycap height,6px corners,4px inline inset and12/16px text retain native metrics. The21px specimen width is glyph-dependent and stays in evidence. Group notation wraps at its host boundary, while no tabstop, role=button or automatic shortcut handling is added.",
    measurements=[
        measurement("1986:1863", "height", "components.kbd.height"),
        measurement("1986:1604", "text", "components.kbd.fontSize"),
    ],
)

add_tokens(
    "skeleton",
    {
        "textHeight": dim(
            observed("skeleton", "2015:1043", "height"),
            "Native text placeholder height.",
        ),
        "avatarSize": dim(
            observed("skeleton", "2015:1044", "width"),
            "Native avatar placeholder size.",
        ),
        "cardHeight": dim(
            observed("skeleton", "2015:1042", "height"),
            "Native card placeholder height.",
        ),
        "radius": dim(
            observed("skeleton", "2015:1043", "cornerRadius.0"),
            "Native text/card corner.",
        ),
        "avatarRadius": dim(
            observed("skeleton", "2015:1044", "cornerRadius.0"),
            "Native avatar round corner.",
        ),
        "pulseDuration": token(
            "duration",
            {"value": 2000, "unit": "ms"},
            "Explicit reference pulse duration for upstream animate-pulse; static Figma does not measure timing.",
        ),
        "pulseMinimum": token(
            "number",
            0.5,
            "Explicit reduced pulse opacity; meaningful loading status stays outside.",
        ),
    },
)


def skeleton(shape="text"):
    return (
        '<section aria-busy="true" aria-labelledby="skeleton-heading"><h2 id="skeleton-heading">Contacts</h2><div role="status">Loading contacts</div><div data-slot="skeleton" class="ui-skeleton-'
        + shape
        + '" aria-hidden="true"></div></section>'
    )


author(
    "skeleton",
    parts={
        "placeholder": part(
            "Skeleton",
            "skeleton",
            "Decorative loading geometry; host owns meaningful busy/status text.",
        )
    },
    css="""
[data-slot="skeleton"] { box-sizing:border-box; inline-size:100%; block-size:var(--ui-skeleton-text-height); border-radius:var(--ui-skeleton-radius); background:var(--ui-color-accent); animation:ui-skeleton-pulse var(--ui-skeleton-pulse-duration) ease-in-out infinite; }
[data-slot="skeleton"].ui-skeleton-avatar { inline-size:var(--ui-skeleton-avatar-size); block-size:var(--ui-skeleton-avatar-size); border-radius:var(--ui-skeleton-avatar-radius); }
[data-slot="skeleton"].ui-skeleton-card { block-size:var(--ui-skeleton-card-height); }
@keyframes ui-skeleton-pulse { 0%,100% { opacity:1; } 50% { opacity:var(--ui-skeleton-pulse-minimum); } }
@media (prefers-reduced-motion:reduce) { [data-slot="skeleton"] { animation:none; } }
""",
    stories=[
        fixture(
            "loading-" + shape,
            skeleton(shape),
            {"className": "ui-skeleton-" + shape},
            "loading",
        )
        for shape in ["text", "avatar", "card"]
    ],
    default=skeleton(),
    layout="Skeleton is a decorative div whose source accepts caller className; text/avatar/card here are explicit caller classes, not invented shape props. Native16px text height,40px avatar,125px card height and8px/round corners are retained. Text/card width fills caller space rather than fixing the290px specimen width. The host supplies aria-busy and readable loading status; decorative shape is hidden from accessibility. Static Figma has no timing; a chosen2s pulse to50% opacity expresses source animate-pulse, and reduced-motion removes the animation without removing status.",
    variants={
        "shape": {
            "callerClassNames": [
                "ui-skeleton-text",
                "ui-skeleton-avatar",
                "ui-skeleton-card",
            ],
            "publicProp": False,
        }
    },
    measurements=[
        measurement("2015:1043", "height", "components.skeleton.textHeight"),
        measurement("2015:1044", "width", "components.skeleton.avatarSize"),
        measurement("2015:1042", "height", "components.skeleton.cardHeight"),
    ],
)

add_tokens(
    "spinner",
    {
        "size": dim(
            observed("spinner", "2009:423", "width"), "Native default spinner16px."
        ),
        "smallSize": dim(
            observed("spinner", "2009:424", "width"), "Native small spinner12px."
        ),
        "largeSize": dim(
            observed("spinner", "2009:422", "width"), "Native large spinner20px."
        ),
        "extraLargeSize": dim(
            observed("spinner", "2009:421", "width"), "Native extra-large spinner24px."
        ),
        "duration": token(
            "duration",
            {"value": 1000, "unit": "ms"},
            "Explicit reference1s rotation for source animate-spin; static source has no timing.",
        ),
    },
)


def spinner(size="default"):
    return (
        '<svg data-slot="spinner" class="ui-spinner-'
        + size
        + '" role="status" aria-label="Loading contacts" viewBox="0 0 24 24"><path d="M20 12a8 8 0 1 1-8-8" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
    )


author(
    "spinner",
    parts={
        "indicator": part(
            "Spinner",
            "spinner",
            "Actual named role=status SVG, with caller naming for task context.",
        )
    },
    css="""
[data-slot="spinner"] { display:inline-block; flex:none; inline-size:var(--ui-spinner-size); block-size:var(--ui-spinner-size); color:var(--ui-color-foreground); vertical-align:middle; animation:ui-spinner-turn var(--ui-spinner-duration) linear infinite; }
[data-slot="spinner"].ui-spinner-small { inline-size:var(--ui-spinner-small-size); block-size:var(--ui-spinner-small-size); }
[data-slot="spinner"].ui-spinner-large { inline-size:var(--ui-spinner-large-size); block-size:var(--ui-spinner-large-size); }
[data-slot="spinner"].ui-spinner-extra-large { inline-size:var(--ui-spinner-extra-large-size); block-size:var(--ui-spinner-extra-large-size); }
@keyframes ui-spinner-turn { to { transform:rotate(360deg); } }
@media (prefers-reduced-motion:reduce) { [data-slot="spinner"] { animation:none; } }
""",
    stories=[
        fixture(
            "loading-" + size,
            spinner(size),
            {"className": "ui-spinner-" + size},
            "loading",
        )
        for size in ["default", "small", "large", "extra-large"]
    ],
    default=spinner(),
    layout="The actual source indicator is a role=status SVG with a default Loading name. Reference usage supplies the task-specific Loading contacts name. The default16px size and12/20/24px source specimens map to explicit caller classes, not an invented public size prop. The source icon adapter chooses a vendor glyph; canonical SVG is a semantic icon projection, not a claim that native path bytes match all vendors. A chosen1s rotation expresses animate-spin; reduced-motion removes movement while preserving named status.",
    variants={
        "size": {
            "callerClassNames": [
                "ui-spinner-default",
                "ui-spinner-small",
                "ui-spinner-large",
                "ui-spinner-extra-large",
            ],
            "publicProp": False,
        }
    },
    measurements=[
        measurement("2009:423", "width", "components.spinner.size"),
        measurement("2009:424", "width", "components.spinner.smallSize"),
    ],
)
