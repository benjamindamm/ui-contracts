"""Conversation content: real wrapper anatomy, source colors and caller actions."""

from semantic_author import *


def part(declaration, slot, description):
    return {
        "kind": "element",
        "declaration": declaration,
        "selector": '[data-slot="' + slot + '"]',
        "description": description,
        "ownership": "actual wrapper",
    }


def fixture(id, html, inputs=None, state="default", steps=None):
    return {
        "id": id,
        "name": id.replace("-", " ").capitalize(),
        "inputs": inputs or {},
        "visualState": state,
        "fixture": {"html": html},
        "steps": steps or [],
        "expectation": "Speaker/status meaning is readable text. Actual source parts and props bind semantic presentation; native caller actions keep independent behavior.",
    }


def color(value, description):
    value = value.lstrip("#")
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
    "bubble",
    {
        "radius": dim(
            observed("bubble", "2377:824", "cornerRadius.0"), "Native bubble corner."
        ),
        "paddingBlock": dim(
            observed("bubble", "2377:824", "layout.padding.0"),
            "Native bubble block inset.",
        ),
        "paddingInline": dim(
            observed("bubble", "2377:824", "layout.padding.1"),
            "Native bubble inline inset.",
        ),
        "groupGap": dim(
            observed("bubble", "2388:457", "layout.gap"),
            "Representative native conversation group spacing, not documentation gallery48px.",
        ),
        "reactionGap": dim(
            observed("bubble", "2387:391", "layout.gap"), "Native reaction spacing."
        ),
        "reactionPaddingBlock": dim(
            observed("bubble", "2387:391", "layout.padding.0"),
            "Native reaction block inset.",
        ),
        "reactionPaddingInline": dim(
            observed("bubble", "2387:391", "layout.padding.1"),
            "Native reaction inline inset.",
        ),
        "reactionRadius": dim(
            observed("bubble", "2387:391", "cornerRadius.0"),
            "Native rounded reaction surface.",
        ),
        "reactionInset": dim(
            12,
            "Explicit reference reaction inline inset; distinct from content padding even when equal.",
        ),
        "tintedSurface": color(
            observed("bubble", "2377:820", "fills.0.color"),
            "Native unbound tinted surface; fixed with its observed dark text pair.",
        ),
        "tintedText": color(
            observed("bubble", "2377:809", "fills.0.color"),
            "Native tinted text color; preserves readability with fixed light-blue surface.",
        ),
    },
)


def bubble(
    variant="default",
    align="start",
    side="bottom",
    reactionAlign="end",
    react=True,
    action=False,
    rtl=False,
):
    content = (
        (
            '<button type="button" data-slot="bubble-content">'
            if action
            else '<div data-slot="bubble-content">'
        )
        + ("<span>" if action else "<p>")
        + "<span>Alex: </span>The report is ready."
        + ("</span>" if action else "</p>")
        + ("</button>" if action else "</div>")
    )
    return (
        '<div data-slot="bubble-group"'
        + (' dir="rtl"' if rtl else "")
        + '><div data-slot="bubble" data-variant="'
        + variant
        + '" data-align="'
        + align
        + '" class="cn-bubble cn-bubble-variant-'
        + variant
        + '">'
        + content
        + (
            '<div data-slot="bubble-reactions" data-side="'
            + side
            + '" data-align="'
            + reactionAlign
            + '"><button type="button" aria-label="Like Alex’s message" aria-pressed="false">Like</button></div>'
            if react
            else ""
        )
        + "</div></div>"
    )


bubble_stories = [
    fixture(v, bubble(v), {"variant": v})
    for v in [
        "default",
        "secondary",
        "muted",
        "tinted",
        "outline",
        "ghost",
        "destructive",
    ]
]
bubble_stories.append(
    fixture(
        "native-content-link",
        bubble(action=True, react=False)
        .replace(
            '<button type="button" data-slot="bubble-content">',
            '<a href="#bubble-report" data-slot="bubble-content">',
        )
        .replace("</button>", "</a>")
        + '<p id="bubble-report">Report destination</p>',
        {"contentRender": "a"},
        "focused",
        [{"action": "focus", "part": "content", "keyboard": True}],
    )
)
bubble_stories += [
    fixture("aligned-end", bubble(align="end"), {"align": "end"}),
    fixture("rtl", bubble(align="end", rtl=True), {"align": "end", "dir": "rtl"}),
    fixture(
        "native-content-action",
        bubble(action=True, react=False),
        {"contentRender": "button"},
        "focused",
        [{"action": "focus", "part": "content", "keyboard": True}],
    ),
]
for side in ["top", "bottom"]:
    for align in ["start", "end"]:
        bubble_stories.append(
            fixture(
                "reactions-" + side + "-" + align,
                bubble(side=side, reactionAlign=align),
                {"reactionSide": side, "reactionAlign": align},
            )
        )
author(
    "bubble",
    parts={
        "group": part(
            "BubbleGroup",
            "bubble-group",
            "Vertical group; spacing preserves room for reaction overhang.",
        ),
        "bubble": part(
            "Bubble", "bubble", "Actual variant/alignment-controlled message bubble."
        ),
        "content": part(
            "BubbleContent",
            "bubble-content",
            "Actual content wrapper or explicit native render override.",
        ),
        "reactions": part(
            "BubbleReactions",
            "bubble-reactions",
            "Actual positioned caller reaction controls/content; no built-in reaction state.",
        ),
    },
    css="""
[data-slot="bubble-group"] { display:flex; flex-direction:column; min-inline-size:0; gap:var(--ui-bubble-group-gap); }
[data-slot="bubble"] { box-sizing:border-box; position:relative; display:flex; flex-direction:column; align-self:flex-start; inline-size:fit-content; max-inline-size:100%; min-inline-size:0; padding:var(--ui-bubble-padding-block) var(--ui-bubble-padding-inline); border-radius:var(--ui-bubble-radius); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); font-weight:var(--ui-font-weight-normal); }
[data-slot="bubble"][data-align="end"] { align-self:flex-end; }
.cn-bubble-variant-default { background:var(--ui-color-primary); color:var(--ui-color-primary-foreground); }
.cn-bubble-variant-secondary { background:var(--ui-color-secondary); color:var(--ui-color-secondary-foreground); }
.cn-bubble-variant-muted { background:var(--ui-color-muted); color:var(--ui-color-foreground); }
.cn-bubble-variant-tinted { background:var(--ui-bubble-tinted-surface); color:var(--ui-bubble-tinted-text); }
.cn-bubble-variant-outline { background:transparent; color:var(--ui-color-foreground); box-shadow:inset 0 0 0 var(--ui-border-width) var(--ui-color-border); }
.cn-bubble-variant-ghost { background:transparent; color:var(--ui-color-foreground); }
.cn-bubble-variant-destructive { background:var(--ui-color-destructive-subtle); color:var(--ui-color-destructive); }
[data-slot="bubble-content"] { inline-size:fit-content; max-inline-size:100%; min-inline-size:0; overflow-wrap:anywhere; }
[data-slot="bubble-content"] > p { margin:0; }
button[data-slot="bubble-content"],a[data-slot="bubble-content"] { padding:0; border:0; background:transparent; color:inherit; font:inherit; text-align:start; text-decoration:none; cursor:pointer; }
button[data-slot="bubble-content"]:focus-visible,a[data-slot="bubble-content"]:focus-visible { outline:var(--ui-focus-width) solid var(--ui-color-ring); outline-offset:var(--ui-focus-width); box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow); }
[data-slot="bubble-reactions"] { position:absolute; display:flex; inline-size:fit-content; align-items:center; gap:var(--ui-bubble-reaction-gap); padding:var(--ui-bubble-reaction-padding-block) var(--ui-bubble-reaction-padding-inline); border-radius:var(--ui-bubble-reaction-radius); background:var(--ui-color-muted); color:var(--ui-color-foreground); z-index:1; }
[data-slot="bubble-reactions"][data-side="bottom"] { inset-block-start:100%; transform:translateY(-50%); }
[data-slot="bubble-reactions"][data-side="top"] { inset-block-end:100%; transform:translateY(50%); }
[data-slot="bubble-reactions"][data-align="start"] { inset-inline-start:var(--ui-bubble-reaction-inset); }
[data-slot="bubble-reactions"][data-align="end"] { inset-inline-end:var(--ui-bubble-reaction-inset); }
""",
    stories=bubble_stories,
    default=bubble(),
    layout="Bubble binds all four actual wrappers. The native Primary depiction maps to the selected React API variant=default, not an invented primary prop. Native 22px corners, 10/12px insets, 14/20px text and 32px representative group spacing become reusable roles; the short primary text uses a Light face while longer specimens use Regular, and this reference explicitly selects Regular consistently. Native widths/heights remain text-dependent. All seven actual variant classes are described, including source-supported ghost without a separate native master. The unbound #C7E8FF tinted surface keeps its observed #0A0A0A text as a fixed pair across modes rather than inventing an unseen dark tint. Outline uses an inset stroke without increasing native intrinsic height. Reactions retain 2/6px insets, 4px gap and rounded surface; top/bottom half-overlap and 12px inline inset are explicit positioning decisions. Native passive reactions are24px; an interactive child Button may enlarge this intrinsic surface. Speaker text is mandatory in this usage. Reaction state and native content actions belong to callers, not Bubble callbacks.",
    variants={
        "variant": {
            "prop": "variant",
            "attribute": "data-variant",
            "values": [
                "default",
                "secondary",
                "muted",
                "tinted",
                "outline",
                "ghost",
                "destructive",
            ],
        },
        "align": {
            "prop": "align",
            "attribute": "data-align",
            "values": ["start", "end"],
        },
        "reactionSide": {
            "declaration": "BubbleReactions",
            "prop": "side",
            "attribute": "data-side",
            "values": ["top", "bottom"],
        },
        "reactionAlign": {
            "declaration": "BubbleReactions",
            "prop": "align",
            "attribute": "data-align",
            "values": ["start", "end"],
        },
    },
    measurements=[
        {
            "sourceNodeId": "2377:824",
            "observationPath": "cornerRadius,layout.padding",
            "semanticTokens": [
                "components.bubble.radius",
                "components.bubble.paddingBlock",
                "components.bubble.paddingInline",
            ],
        },
        {
            "sourceNodeId": "2387:391",
            "observationPath": "layout,cornerRadius",
            "semanticTokens": [
                "components.bubble.reactionGap",
                "components.bubble.reactionPaddingBlock",
                "components.bubble.reactionPaddingInline",
                "components.bubble.reactionRadius",
            ],
        },
        {
            "sourceNodeId": "2377:820",
            "observationPath": "fills.0",
            "semanticTokens": ["components.bubble.tintedSurface"],
        },
    ],
)

add_tokens(
    "marker",
    {
        "gap": dim(
            observed("marker", "2388:3036", "layout.gap"), "Native inline marker gap."
        ),
        "iconSize": dim(
            observed("marker", "2388:3038", "width"), "Native marker icon."
        ),
        "fontSize": dim(
            observed("marker", "2388:3041", "text.fontSize"), "Native marker text14px."
        ),
        "lineHeight": dim(
            observed("marker", "2388:3041", "text.lineHeight"),
            "Native marker20px line.",
        ),
    },
)


def marker(variant="default", action=False, status=False):
    return (
        ('<button type="button"' if action else "<div")
        + ' data-slot="marker" class="cn-marker cn-marker-variant-'
        + variant
        + '"'
        + (' role="status"' if status else "")
        + '><span data-slot="marker-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m5 12 4 4L19 6" fill="none" stroke="currentColor"/></svg></span><span data-slot="marker-content">Review complete</span>'
        + ("</button>" if action else "</div>")
    )


author(
    "marker",
    parts={
        "marker": part(
            "Marker",
            "marker",
            "Native informative div or explicit caller native render override.",
        ),
        "icon": part(
            "MarkerIcon", "marker-icon", "Actual supplementary aria-hidden icon span."
        ),
        "content": part(
            "MarkerContent",
            "marker-content",
            "Actual readable status/system-note text.",
        ),
    },
    css="""
[data-slot="marker"] { box-sizing:border-box; position:relative; display:flex; align-items:center; gap:var(--ui-marker-gap); inline-size:100%; min-inline-size:0; padding:0; border:0; background:transparent; color:var(--ui-color-muted-foreground); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-marker-font-size); line-height:var(--ui-marker-line-height); font-weight:var(--ui-font-weight-normal); text-align:start; }
[data-slot="marker-icon"] { display:inline-flex; flex:none; align-items:center; justify-content:center; inline-size:var(--ui-marker-icon-size); block-size:var(--ui-marker-icon-size); }
[data-slot="marker-icon"] > svg { inline-size:100%; block-size:100%; }
[data-slot="marker-content"] { min-inline-size:0; overflow-wrap:anywhere; }
.cn-marker-variant-separator::before,.cn-marker-variant-separator::after { content:""; flex:1; min-inline-size:0; block-size:var(--ui-border-width); background:var(--ui-color-border); }
.cn-marker-variant-border { padding-block-end:var(--ui-marker-gap); box-shadow:inset 0 calc(-1 * var(--ui-border-width)) 0 var(--ui-color-border); }
button[data-slot="marker"] { cursor:pointer; }
button[data-slot="marker"] [data-slot="marker-content"] { text-decoration:underline; }
button[data-slot="marker"]:focus-visible { outline:var(--ui-focus-width) solid var(--ui-color-ring); outline-offset:var(--ui-focus-width); box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow); }
""",
    stories=[
        fixture(v, marker(v), {"variant": v})
        for v in ["default", "separator", "border"]
    ]
    + [
        fixture("caller-status", marker(status=True), {"role": "status"}),
        fixture(
            "native-button",
            marker(action=True),
            {"render": "button"},
            "focused",
            [{"action": "focus", "part": "marker", "keyboard": True}],
        ),
    ],
    default=marker(),
    layout="Marker maps all three actual wrappers. Native 8px spacing, 16px icon and 14/20px muted text remain semantic roles; native separator lines become flexible pseudo-elements and the border variant adds a logical bottom boundary after8px separation. The guide shows inline notes, labeled separators and bordered rows; variant alone does not add ARIA separator/status or control semantics. MarkerIcon is actually aria-hidden, so essential meaning stays in text. A caller may explicitly choose role=status for changing work feedback or render a native action. The native guide says asChild, while the pinned selected BaseUI wrapper exposes render; the contract follows the actual render API and retains the guide as source evidence. Optional shimmer is an external caller style utility, not an invented Marker prop or required animation.",
    variants={
        "variant": {
            "prop": "variant",
            "classes": [
                "cn-marker-variant-default",
                "cn-marker-variant-separator",
                "cn-marker-variant-border",
            ],
        }
    },
    measurements=[
        {
            "sourceNodeId": "2388:3036",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.marker.gap"],
        },
        {
            "sourceNodeId": "2388:3038",
            "observationPath": "width",
            "semanticTokens": ["components.marker.iconSize"],
        },
        {
            "sourceNodeId": "2388:3041",
            "observationPath": "text",
            "semanticTokens": [
                "components.marker.fontSize",
                "components.marker.lineHeight",
            ],
        },
    ],
)

add_tokens(
    "message",
    {
        "rowGap": dim(
            observed("message", "2394:984", "layout.gap"),
            "Native avatar/bubble row gap; visual node is named Message content, not the code part identity.",
        ),
        "contentGap": dim(
            observed("message", "2394:1294", "layout.gap"),
            "Native vertical message-content gap.",
        ),
        "groupGap": dim(
            observed("message", "2394:983", "layout.gap"),
            "Representative native conversation group gap.",
        ),
        "avatarSize": dim(
            observed("message", "2394:1265", "width"), "Native optional avatar32px."
        ),
        "avatarRadius": dim(
            observed("message", "2394:1265", "cornerRadius.0"), "Native round avatar."
        ),
        "metadataInset": dim(
            observed("message", "2394:1608", "layout.padding.1"),
            "Native message header/footer inline inset.",
        ),
        "footerSize": dim(
            observed("message", "2394:1311", "text.fontSize"), "Native footer text12px."
        ),
        "footerLine": dim(
            observed("message", "2394:1311", "text.lineHeight"),
            "Native footer text16px line.",
        ),
        "footerHeight": dim(
            observed("message", "2394:1609", "height"),
            "Native text footer24px minimum, growing for actions.",
        ),
    },
)


def message(align="start", rtl=False):
    return (
        '<div data-slot="message-group"'
        + (' dir="rtl"' if rtl else "")
        + '><div data-slot="message" data-align="'
        + align
        + '"><div data-slot="message-avatar" aria-hidden="true">AL</div><div data-slot="message-content"><div data-slot="message-header">Alex · <time datetime="2026-11-21T10:24:00Z">10:24</time></div><p>The report is ready.</p><div data-slot="message-footer">Delivered</div></div></div></div>'
    )


author(
    "message",
    parts={
        k: part(d, s, t)
        for k, d, s, t in [
            (
                "group",
                "MessageGroup",
                "message-group",
                "Actual vertical message grouping; no automatic log semantics.",
            ),
            (
                "message",
                "Message",
                "message",
                "Actual align-controlled avatar/content row.",
            ),
            (
                "avatar",
                "MessageAvatar",
                "message-avatar",
                "Optional supplementary visual identity; readable speaker remains in header.",
            ),
            (
                "content",
                "MessageContent",
                "message-content",
                "Flexible intrinsic-height message content stack.",
            ),
            (
                "header",
                "MessageHeader",
                "message-header",
                "Actual metadata row containing explicit speaker/time text.",
            ),
            (
                "footer",
                "MessageFooter",
                "message-footer",
                "Actual metadata/action row, not automatic delivery state.",
            ),
        ]
    },
    css="""
[data-slot="message-group"] { display:flex; flex-direction:column; min-inline-size:0; gap:var(--ui-message-group-gap); }
[data-slot="message"] { position:relative; display:flex; inline-size:100%; min-inline-size:0; gap:var(--ui-message-row-gap); font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif; font-size:var(--ui-font-size-body); line-height:var(--ui-line-height-body); color:var(--ui-color-foreground); }
[data-slot="message"][data-align="end"] { flex-direction:row-reverse; }
[data-slot="message-avatar"] { display:flex; flex:none; align-items:center; justify-content:center; align-self:flex-end; inline-size:var(--ui-message-avatar-size); block-size:var(--ui-message-avatar-size); overflow:hidden; border-radius:var(--ui-message-avatar-radius); background:var(--ui-color-muted); color:var(--ui-color-foreground); }
[data-slot="message-content"] { display:flex; flex:1; flex-direction:column; min-inline-size:0; gap:var(--ui-message-content-gap); overflow-wrap:anywhere; }
[data-slot="message-content"] > p { margin:0; }
[data-slot="message-header"] { display:flex; flex-wrap:wrap; align-items:center; gap:var(--ui-message-content-gap); max-inline-size:100%; min-inline-size:0; padding-inline:var(--ui-message-metadata-inset); color:var(--ui-color-muted-foreground); }
[data-slot="message-footer"] { display:flex; flex-wrap:wrap; align-items:center; gap:var(--ui-message-row-gap); min-block-size:var(--ui-message-footer-height); max-inline-size:100%; min-inline-size:0; padding-inline:var(--ui-message-metadata-inset); color:var(--ui-color-muted-foreground); font-size:var(--ui-message-footer-size); line-height:var(--ui-message-footer-line); }
[data-slot="message"][data-align="end"] [data-slot="message-header"],[data-slot="message"][data-align="end"] [data-slot="message-footer"] { justify-content:flex-end; }
""",
    stories=[
        fixture("start", message(), {"align": "start"}),
        fixture("end", message("end"), {"align": "end"}),
        fixture("rtl", message("end", True), {"align": "end", "dir": "rtl"}),
        fixture(
            "long-message",
            message().replace(
                "The report is ready.",
                "The quarterly report contains a detailed review of outstanding tasks, ownership and next steps. "
                * 6,
            ),
        ),
    ],
    default=message(),
    layout="Message maps all six actual wrappers. Visual frame names are not promoted to code identities: the native horizontal Message content example supplies the8px avatar/row gap, while the actual MessageContent code wrapper is vertical and takes the observed10px vertical gap. Representative group gap24px,32px round avatar,12px metadata inset and12/16px footer text are retained. Native header frame16px conflicts with its actual14/20px text; this reference retains20px text height without clipping. Footer has24px minimum and grows for native actions. Speaker/time and delivery text are explicit caller content, not inferred states or automatic announcements. Align=end reverses the row using actual data-align; logical layout works with direction. MessageGroup has no automatic live-log or pagination behavior. Optional Bubble children and new-message announcements remain explicit caller composition.",
    variants={
        "align": {
            "prop": "align",
            "attribute": "data-align",
            "values": ["start", "end"],
        }
    },
    measurements=[
        {
            "sourceNodeId": "2394:984",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.message.rowGap"],
        },
        {
            "sourceNodeId": "2394:1294",
            "observationPath": "layout.gap",
            "semanticTokens": ["components.message.contentGap"],
        },
        {
            "sourceNodeId": "2394:1265",
            "observationPath": "width,cornerRadius",
            "semanticTokens": [
                "components.message.avatarSize",
                "components.message.avatarRadius",
            ],
        },
        {
            "sourceNodeId": "2394:1311",
            "observationPath": "text",
            "semanticTokens": [
                "components.message.footerSize",
                "components.message.footerLine",
            ],
        },
    ],
)
