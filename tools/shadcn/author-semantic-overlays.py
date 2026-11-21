"""Disclosure and overlay reference adapters from pinned public wrapper anatomy."""

from semantic_author import *

selected = next(
    (
        set(arg.split("=", 1)[1].split(","))
        for arg in sys.argv
        if arg.startswith("--only=")
    ),
    set(),
)
source_author, source_add_tokens = author, add_tokens


def author(slug, **kwargs):
    if not selected or slug in selected:
        source_author(slug, **kwargs)


def add_tokens(slug, definitions):
    if not selected or slug in selected:
        source_add_tokens(slug, definitions)


def part(declaration, slot, description, selector=None):
    return dict(
        kind="element",
        declaration=declaration,
        selector=selector or '[data-slot="' + slot + '"]',
        description=description,
        ownership="actual pinned wrapper",
    )


def controller(declaration, description):
    return dict(
        kind="controller",
        declaration=declaration,
        description=description,
        ownership="React context/portal control, no promised DOM element",
    )


def fixture(id, html, inputs=None, state="default", steps=None):
    return dict(
        id=id,
        name=id.replace("-", " ").capitalize(),
        inputs=inputs or {},
        visualState=state,
        fixture=dict(html=html),
        steps=steps or [],
        expectation="Actual source parts and caller-owned content match the semantic adapter. Static visibility is a fixture; primitive lifecycle, event cancellation and focus are checked in the real target.",
    )


def metric(slug, node, path, role):
    return dict(
        sourceNodeId=node,
        property=path,
        value=observed(slug, node, path),
        semanticRole=role,
    )


# Bare primitive wrappers have no built-in card/header recipe. The selected compact
# disclosure uses the native 32px header while keeping its content intrinsic.
add_tokens(
    "collapsible",
    dict(
        triggerMinHeight=dim(
            observed("collapsible", "2124:439", "height"),
            "Native compact disclosure header.",
        ),
        triggerInset=dim(
            observed("collapsible", "2124:439", "layout.padding.1"),
            "Native header inline inset.",
        ),
        gap=dim(
            observed("collapsible", "2124:3753", "layout.gap"),
            "Native compact disclosure stack gap.",
        ),
    ),
)


def collapse(open=True, disabled=False, rtl=False):
    return (
        '<div data-slot="collapsible"'
        + (' dir="rtl"' if rtl else "")
        + '><button type="button" data-slot="collapsible-trigger" aria-expanded="'
        + str(open).lower()
        + '"'
        + (' disabled=""' if disabled else "")
        + (' aria-controls="details"' if open else "")
        + ">Project details</button>"
        + (
            '<div data-slot="collapsible-content" id="details"><p>Additional project information.</p><a href="#details-help">Read project help</a></div>'
            if open
            else ""
        )
        + '<p id="details-help">Help remains available in the document.</p></div>'
    )


css = """[data-slot="collapsible"]{display:flex;flex-direction:column;gap:var(--ui-collapsible-gap);min-inline-size:0;font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;color:var(--ui-color-foreground);font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body)}
[data-slot="collapsible-trigger"]{display:flex;align-items:center;justify-content:space-between;min-block-size:var(--ui-collapsible-trigger-min-height);padding:0 var(--ui-collapsible-trigger-inset);border:0;border-radius:0;background:transparent;color:inherit;font:inherit;font-weight:var(--ui-font-weight-medium);text-align:start;overflow-wrap:anywhere}
[data-slot="collapsible-trigger"]:hover:not(:disabled){background:var(--ui-color-accent)}
[data-slot="collapsible-trigger"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow)}
[data-slot="collapsible-trigger"]:disabled{opacity:0.5}
[data-slot="collapsible-content"]{min-inline-size:0;overflow-wrap:anywhere}
[data-slot="collapsible-content"] p{margin:0}
"""
author(
    "collapsible",
    parts={
        "root": part("Collapsible", "collapsible", "Primitive root layout."),
        "trigger": part(
            "CollapsibleTrigger",
            "collapsible-trigger",
            "Actual native disclosure button.",
        ),
        "content": part(
            "CollapsibleContent",
            "collapsible-content",
            "Mounted primitive panel; absence on closed state is intentional.",
        ),
    },
    css=css,
    default=collapse(),
    stories=[
        fixture("open", collapse()),
        fixture("closed", collapse(False), {"open": False}),
        fixture("hovered", collapse(), steps=[{"action": "hover", "part": "trigger"}]),
        fixture("disabled", collapse(True, True), {"disabled": True}),
        fixture("rtl", collapse(rtl=True)),
        fixture(
            "focused",
            collapse(),
            steps=[
                {
                    "action": "focus",
                    "part": "trigger",
                    "keyboard": True,
                }
            ],
        ),
    ],
    layout="The three pinned wrappers are unstyled primitives. This reference adopts the native compact 32px header, 16px inline inset and 8px stack gap; content height and width remain intrinsic. No card, chevron, animation, invented variant or fixed source instance width is implied. A composed Button may replace the trigger through the actual render API; its own chrome then belongs to that composition.",
    measurements=[
        metric("collapsible", "2124:439", "height", "triggerMinHeight"),
        metric("collapsible", "2124:439", "layout.padding.1", "triggerInset"),
        metric("collapsible", "2124:3753", "layout.gap", "gap"),
    ],
)

# Four modal surface families share primitive naming, but placement and ownership
# differ. Metrics below are selected native component samples, never gallery sizes.
configs = {
    "dialog": dict(
        prefix="Dialog",
        node="2137:552",
        padding=16,
        gap=16,
        radius=14,
        maxWidth=448,
        headerGap=8,
        footerPadding=16,
    ),
    "alert-dialog": dict(
        prefix="AlertDialog",
        node="1861:670",
        padding=16,
        gap=16,
        radius=14,
        maxWidth=424,
        headerGap=6,
        footerPadding=16,
    ),
    "sheet": dict(
        prefix="Sheet",
        node="2055:995",
        padding=16,
        gap=16,
        radius=0,
        maxWidth=384,
        headerGap=2,
        footerPadding=20,
    ),
    "drawer": dict(
        prefix="Drawer",
        node="2138:1363",
        padding=16,
        gap=16,
        radius=14,
        maxWidth=384,
        headerGap=2,
        footerPadding=20,
    ),
}


def modal_fixture(
    slug, *, side="right", compact=False, rtl=False, close=True, state="open"
):
    drawer = slug == "drawer"
    alert = slug == "alert-dialog"
    title = "Delete project?" if alert else "Project " + slug
    prefix = (
        '<button type="button" data-slot="'
        + slug
        + '-trigger" aria-haspopup="dialog" aria-expanded="'
        + str(state == "open").lower()
        + '">Open '
        + slug
        + "</button>"
    )
    if state == "closed":
        return prefix
    attrs = (
        ' data-side="' + side + '"'
        if slug == "sheet"
        else (
            ' data-swipe-direction="'
            + side
            + '" data-swipe-axis="'
            + ("y" if side in ["up", "down"] else "x")
            + '"'
            if drawer
            else (
                ' data-size="' + ("sm" if compact else "default") + '"' if alert else ""
            )
        )
    )
    popup = (
        '<div data-slot="'
        + slug
        + ("-popup" if drawer else "-content")
        + '" role="'
        + ("alertdialog" if alert else "dialog")
        + '" id="overlay-popup" aria-labelledby="overlay-title" aria-describedby="overlay-description" tabindex="-1"'
        + attrs
        + (' dir="rtl"' if rtl else "")
        + ">"
    )
    if drawer:
        popup += '<div data-slot="drawer-swipe-handle" aria-hidden="true"></div><div data-slot="drawer-content">'
    popup += (
        '<div data-slot="'
        + slug
        + '-header">'
        + (
            '<div data-slot="alert-dialog-media" aria-hidden="true">!</div>'
            if alert
            else ""
        )
        + '<h2 data-slot="'
        + slug
        + '-title" id="overlay-title">'
        + title
        + '</h2><p data-slot="'
        + slug
        + '-description" id="overlay-description">'
        + (
            "This action cannot be undone."
            if alert
            else "Review the project details before saving."
        )
        + "</p></div>"
    )
    popup += '<div data-slot="' + slug + '-footer">'
    if alert:
        popup += '<button type="button" data-slot="alert-dialog-cancel" class="cn-button cn-button-variant-outline cn-button-size-default">Cancel deletion</button><button type="button" data-slot="alert-dialog-action" class="cn-button cn-button-variant-destructive cn-button-size-default">Confirm deletion</button>'
    else:
        popup += (
            '<button type="button" data-slot="'
            + slug
            + '-close" class="cn-button cn-button-variant-outline cn-button-size-default">Close '
            + slug
            + "</button>"
        )
    popup += "</div>"
    if close and slug in ["dialog", "sheet"]:
        popup += (
            '<button type="button" data-slot="'
            + slug
            + '-close" class="cn-'
            + slug
            + '-close cn-button cn-button-variant-ghost cn-button-size-icon-sm" aria-label="Close"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="m6 6 12 12M18 6 6 18"/></svg><span class="sr-only">Close</span></button>'
        )
    popup += "</div>" + ("</div>" if drawer else "")
    if drawer:
        popup = '<div data-slot="drawer-viewport" data-modal="true">' + popup + "</div>"
    return (
        prefix.replace(
            'aria-expanded="true"', 'aria-expanded="true" aria-controls="overlay-popup"'
        )
        + '<div data-slot="'
        + slug
        + '-overlay" aria-hidden="true"></div>'
        + popup
    )


for slug, config in configs.items():
    p = config["prefix"]
    drawer = slug == "drawer"
    sheet = slug == "sheet"
    alert = slug == "alert-dialog"
    definitions = {
        k: dim(
            v,
            "Selected native metric or explicit reusable reference constraint; exact provenance/choice is in component traceability.",
        )
        for k, v in config.items()
        if isinstance(v, (int, float))
    }
    title_node = {
        "dialog": "2136:6740",
        "alert-dialog": "2188:652",
        "sheet": "2055:1022",
        "drawer": "2138:1345",
    }[slug]
    definitions["titleSize"] = dim(
        observed(slug, title_node, "text.fontSize"),
        "Native component title, distinct from documentation headings.",
    )
    definitions["titleLineHeight"] = dim(
        observed(slug, title_node, "text.lineHeight"),
        "Native intrinsic title line height.",
    )
    definitions["titleWeight"] = token(
        "number",
        600 if alert else 500,
        "Native title Semi Bold for AlertDialog; Medium for other modal surfaces.",
    )
    definitions["backdropOpacity"] = token(
        "number",
        0.5,
        "Explicit dimming policy; static native component examples do not establish live backdrop opacity.",
    )
    add_tokens(slug, definitions)
    root_selector = '[data-slot="' + slug + ("-popup" if drawer else "-content") + '"]'
    parts = {
        "root": controller(p, "Owns open/modal state without a DOM root."),
        "trigger": part(
            p + "Trigger", slug + "-trigger", "Actual primitive native trigger."
        ),
        "content": part(
            p + "Content",
            slug + ("-popup" if drawer else "-content"),
            "Actual focus-managed popup surface.",
        ),
        "overlay": part(
            p + "Content" if sheet else p + "Overlay",
            slug + "-overlay",
            "Actual modal backdrop; Sheet owns its unexported internal wrapper through Content.",
        ),
        "header": part(p + "Header", slug + "-header", "Intrinsic heading stack."),
        "footer": part(
            p + "Footer", slug + "-footer", "Actions, kept in caller order."
        ),
        "title": part(
            p + "Title", slug + "-title", "Actual heading named by primitive relation."
        ),
        "description": part(
            p + "Description", slug + "-description", "Actual descriptive paragraph."
        ),
    }
    if not sheet:
        parts["portal"] = controller(
            p + "Portal", "Portal ownership, not a styled anatomy element."
        )
    if alert:
        parts.update(
            media=part(
                "AlertDialogMedia", "alert-dialog-media", "Optional native media tile."
            ),
            cancel=part(
                "AlertDialogCancel",
                "alert-dialog-cancel",
                "Primitive Close rendered through Button.",
            ),
            action=part(
                "AlertDialogAction",
                "alert-dialog-action",
                "Button action; the caller owns confirmation and closing.",
            ),
        )
    else:
        parts["close"] = part(
            p + "Close",
            slug + "-close",
            "Native close action, including optional internal icon close.",
        )
    if drawer:
        parts["viewport"] = part(
            "DrawerContent",
            "drawer-viewport",
            "Primitive viewport, separate from focus popup.",
        )
        parts["body"] = part(
            "DrawerContent",
            "drawer-content",
            "Primitive content container, not the outer popup.",
        )
        parts["swipe-handle"] = part(
            "DrawerSwipeHandle",
            "drawer-swipe-handle",
            "Optional hidden grip; no independent button behavior.",
        )
    css = '@import "../button/layout.css";\n'
    css += (
        '[data-slot="'
        + slug
        + '-overlay"]{position:fixed;inset:0;z-index:50;background:rgb(0 0 0 / var(--ui-'
        + slug
        + "-backdrop-opacity));}\n"
    )
    css += (
        root_selector
        + "{box-sizing:border-box;position:fixed;z-index:51;display:flex;flex-direction:column;gap:var(--ui-"
        + slug
        + "-gap);min-inline-size:0;background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-"
        + slug
        + "-radius);outline:none;max-block-size:calc(100dvh - 32px);overflow:auto;overflow-wrap:anywhere;}\n"
    )
    if slug in ["dialog", "alert-dialog"]:
        css += (
            root_selector
            + "{inset-block-start:50%;inset-inline-start:50%;transform:translate(-50%,-50%);inline-size:calc(100vw - 32px);max-inline-size:var(--ui-"
            + slug
            + "-max-width);padding:var(--ui-"
            + slug
            + "-padding);}\n"
        )
        # Physical left centering avoids translating toward the wrong side in RTL.
        css += root_selector + '[dir="rtl"]{inset-inline-start:auto;left:50%;}\n'
    if alert:
        css += '[data-slot="alert-dialog-content"][data-size="sm"]{max-inline-size:320px;}\n[data-slot="alert-dialog-media"]{display:flex;align-items:center;justify-content:center;inline-size:40px;block-size:40px;flex:none;border-radius:6px;background:var(--ui-color-muted);}\n'
    if sheet:
        css += '[data-slot="sheet-content"][data-side="right"],[data-slot="sheet-content"][data-side="left"]{inset-block:0;inline-size:min(100vw,var(--ui-sheet-max-width));max-block-size:100dvh;}\n[data-slot="sheet-content"][data-side="right"]{right:0;}\n[data-slot="sheet-content"][data-side="left"]{left:0;}\n[data-slot="sheet-content"][data-side="top"],[data-slot="sheet-content"][data-side="bottom"]{inset-inline:0;inline-size:100%;}\n[data-slot="sheet-content"][data-side="top"]{top:0;}\n[data-slot="sheet-content"][data-side="bottom"]{bottom:0;}\n'
    if drawer:
        css += '[data-slot="drawer-viewport"]{position:fixed;inset:0;z-index:51;pointer-events:none;}\n[data-slot="drawer-popup"]{pointer-events:auto;}\n[data-slot="drawer-popup"][data-swipe-direction="down"],[data-slot="drawer-popup"][data-swipe-direction="up"]{inset-inline:0;inline-size:100%;}\n[data-slot="drawer-popup"][data-swipe-direction="down"]{bottom:0;border-end-start-radius:0;border-end-end-radius:0;}\n[data-slot="drawer-popup"][data-swipe-direction="up"]{top:0;border-start-start-radius:0;border-start-end-radius:0;}\n[data-slot="drawer-popup"][data-swipe-direction="left"],[data-slot="drawer-popup"][data-swipe-direction="right"]{inset-block:0;max-block-size:100dvh;inline-size:min(100vw,var(--ui-drawer-max-width));}\n[data-slot="drawer-popup"][data-swipe-direction="left"]{left:0;}\n[data-slot="drawer-popup"][data-swipe-direction="right"]{right:0;}\n[data-slot="drawer-content"]{display:flex;flex-direction:column;gap:var(--ui-drawer-gap);min-block-size:0;overflow:auto;}\n[data-slot="drawer-swipe-handle"]{flex:none;align-self:center;inline-size:40px;block-size:4px;margin-block:8px;border-radius:99px;background:var(--ui-color-muted-foreground);}\n'
    css += (
        '[data-slot="'
        + slug
        + '-header"]{display:flex;flex-direction:column;gap:var(--ui-'
        + slug
        + "-header-gap);min-inline-size:0;}\n"
    )
    if sheet or drawer:
        css += (
            '[data-slot="'
            + slug
            + '-header"]{padding:var(--ui-'
            + slug
            + "-padding);}\n"
        )
    css += (
        '[data-slot="'
        + slug
        + '-title"]{margin:0;font-size:var(--ui-'
        + slug
        + "-title-size);line-height:var(--ui-"
        + slug
        + "-title-line-height);font-weight:var(--ui-"
        + slug
        + '-title-weight);}\n[data-slot="'
        + slug
        + '-description"]{margin:0;color:var(--ui-color-muted-foreground);font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}\n[data-slot="'
        + slug
        + '-footer"]{display:flex;flex-direction:row;flex-wrap:wrap;justify-content:flex-end;gap:8px;}\n'
    )
    if sheet or drawer:
        css += (
            '[data-slot="'
            + slug
            + '-footer"]{margin-block-start:auto;flex-direction:column;padding:var(--ui-'
            + slug
            + "-footer-padding);}\n"
        )
    if slug in ["dialog", "sheet"]:
        css += (
            '[data-slot="'
            + slug
            + '-close"].cn-'
            + slug
            + '-close{position:absolute;inset-block-start:12px;inset-inline-end:12px;}\n[data-slot="'
            + slug
            + '-header"]{padding-inline-end:32px;}\n[data-slot="'
            + slug
            + '-close"] svg{inline-size:16px;block-size:16px;}\n[data-slot="'
            + slug
            + '-close"] .sr-only{position:absolute;inline-size:1px;block-size:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap;}\n'
        )
    # Real trigger is a bare primitive. Its visual recipe explicitly composes the
    # documented Button; canonical fixtures expose the same source class contract.
    css += '[data-slot="' + slug + '-trigger"]:disabled{opacity:0.5;}\n'
    # Every selector must have an actual fixture, including the disabled path.
    default = modal_fixture(slug, side="down" if drawer else "right")
    stories = [
        fixture("open", default, {"open": True}),
        fixture("closed", modal_fixture(slug, state="closed"), {"open": False}),
        fixture(
            "rtl", modal_fixture(slug, rtl=True, side="down" if drawer else "right")
        ),
        fixture(
            "disabled-trigger",
            modal_fixture(slug, state="closed").replace(
                'type="button"', 'type="button" disabled=""', 1
            ),
            {"disabled": True},
        ),
    ]
    if alert:
        stories.append(
            fixture("compact", modal_fixture(slug, compact=True), {"size": "sm"})
        )
    if sheet or drawer:
        for side in (
            ["top", "right", "bottom", "left"]
            if sheet
            else ["up", "right", "down", "left"]
        ):
            stories.append(
                fixture(
                    "side-" + side,
                    modal_fixture(slug, side=side),
                    {"side" if sheet else "swipeDirection": side},
                )
            )
    if slug in ["dialog", "sheet"]:
        stories.append(
            fixture(
                "without-icon-close",
                modal_fixture(slug, close=False),
                {"showCloseButton": False},
            )
        )
    layout = (
        "The pinned "
        + p
        + " wrapper owns the actual parts and primitive lifecycle; Root/Portal are controllers rather than invented DOM identities. "
        + (
            "Content is centered with a native 14px corner and 16px inset/gap; 448px (Dialog) or 424px (AlertDialog) is a selected maximum, shrinking to viewport minus 32px. AlertDialog sm uses the native 320px compact surface and actual 40px media tile. "
            if slug in ["dialog", "alert-dialog"]
            else "The edge surface follows actual "
            + ("side" if sheet else "swipeDirection")
            + " values; horizontal edge surfaces cap at the selected native 384px width, vertical edge surfaces span the available viewport. Header inset 16px/gap 2px and footer inset 20px/gap 8px retain native section metrics. "
        )
        + "Native title 16/24 (Medium, or Semi Bold for AlertDialog) and body 14/20 are intrinsic text roles, never fixed frame heights. Footer order remains DOM order and wraps. Button actions explicitly depend on Button tokens/CVA, while primitive triggers remain bare unless the caller composes Button. Backdrop 50% and viewport clearance are explicit reference decisions; static examples do not measure live dimming. "
        + (
            "Action is not a primitive Close: the caller performs/accepts confirmation and explicitly closes; Cancel is the real primitive Close."
            if alert
            else "Close and Escape follow the actual primitive callback and host authority; no CSS rule invents state transitions."
        )
    )
    runtime = {}
    if drawer:
        from semantic_drawer import CSS, RUNTIME, SOURCE, state_fixture

        css += CSS
        runtime = RUNTIME
        layout += " The pinned Drawer motion utilities bind the documented live primitive swipe, measured height, snap offset and nested-stack variables. These are real runtime inputs, not DTCG observations. Upstream450ms easing,400ms release scalar,16px stack peek,0.05 scale step and96px vertical clearance are explicit source-code decisions. Reduced motion disables transitions without disabling gestures or closing. All lifecycle attributes remain primitive output, never new public state props."
        for state, attrs in [
            ("starting", 'data-starting-style=""'),
            ("ending", 'data-ending-style=""'),
            ("swiping", 'data-swiping=""'),
            ("snap-points", 'data-snap-points=""'),
            ("nested-open", 'data-nested-drawer-open=""'),
            ("nested-swiping", 'data-nested-drawer-swiping=""'),
        ]:
            story = fixture(state, state_fixture(default, attrs), {}, state)
            story["fixture"]["primitiveOutputState"] = state
            stories.append(story)
    author(
        slug,
        parts=parts,
        css=css,
        default=default,
        stories=stories,
        layout=layout,
        runtime=runtime,
        variants={
            "placement": "Actual public "
            + (
                "side"
                if sheet
                else (
                    "swipeDirection"
                    if drawer
                    else "size" if alert else "showCloseButton"
                )
            )
        },
        measurements=[
            metric(slug, config["node"], "width", "selected surface width evidence"),
            metric(slug, config["node"], "layout.gap", "content gap"),
            metric(slug, title_node, "text", "title typography"),
            metric(
                slug,
                {
                    "dialog": "2136:6738",
                    "alert-dialog": "2192:925",
                    "sheet": "2056:233",
                    "drawer": "2138:1917",
                }[slug],
                "layout",
                "header layout",
            ),
            *(
                [metric(slug, "2192:1298", "width", "selected default maximum")]
                if alert
                else []
            ),
        ],
    )

for slug, p, node in [
    ("popover", "Popover", "2174:1481"),
    ("tooltip", "Tooltip", "1984:2993"),
    ("hover-card", "HoverCard", "2156:674"),
]:
    add_tokens(
        slug,
        dict(
            radius=dim(observed(slug, node, "cornerRadius.0"), "Native popup corner."),
            paddingBlock=dim(
                observed(slug, node, "layout.padding.0"), "Native popup block inset."
            ),
            paddingInline=dim(
                observed(slug, node, "layout.padding.1"), "Native popup inline inset."
            ),
            maxWidth=dim(
                320 if slug == "tooltip" else 272 if slug == "hover-card" else 288,
                "Selected reference maximum: source width utility/popover 18rem, native hover-card272, tooltip max-w-xs; fluid within viewport.",
            ),
        ),
    )
    parts = {
        "root": controller(
            p, "Primitive open state/controller with no stable DOM root."
        ),
        "trigger": part(
            p + "Trigger",
            slug + "-trigger",
            "Actual native trigger; caller provides its complete accessible name.",
        ),
        "content": part(
            p + "Content",
            slug + "-content",
            "Actual portal popup, positioned by the primitive.",
        ),
    }
    if slug == "tooltip":
        parts["provider"] = controller(
            "TooltipProvider", "Delay context, no promised DOM wrapper."
        )
        parts["arrow"] = part(
            "TooltipContent",
            "",
            "Actual internal primitive Arrow; source exposes stable class, not a data-slot.",
            ".cn-tooltip-arrow",
        )
    if slug == "popover":
        for name in ["header", "title", "description"]:
            parts[name] = part(
                "Popover" + name.capitalize(),
                "popover-" + name,
                "Actual named popup " + name + ".",
            )

    def popup(side="bottom", rtl=False, closed=False):
        trig = (
            "<"
            + ('a href="#profile"' if slug == "hover-card" else 'button type="button"')
            + ' data-slot="'
            + slug
            + '-trigger"'
            + (' aria-describedby="persistent-help"' if slug == "tooltip" else "")
            + (
                (
                    ' aria-haspopup="dialog" aria-expanded="'
                    + str(not closed).lower()
                    + '"'
                    + (' aria-controls="options-popup"' if not closed else "")
                )
                if slug == "popover"
                else ""
            )
            + ">"
            + (
                "Alex profile"
                if slug == "hover-card"
                else "Save" if slug == "tooltip" else "Project options"
            )
            + "</"
            + ("a" if slug == "hover-card" else "button")
            + ">"
        )
        essential = (
            '<p id="persistent-help">Save stores the current document in the project.</p>'
            if slug == "tooltip"
            else (
                '<p id="profile">Alex profile remains available here without a hover interaction.</p>'
                if slug == "hover-card"
                else ""
            )
        )
        if closed:
            return trig + essential
        content = (
            '<div data-slot="popover-header"><h2 data-slot="popover-title" id="popup-title">Project options</h2><p data-slot="popover-description" id="popup-description">Choose a project setting.</p></div><label>Project name <input type="text" value="Report"/></label>'
            if slug == "popover"
            else (
                'Save the current document<span class="cn-tooltip-arrow" aria-hidden="true"></span>'
                if slug == "tooltip"
                else "<p>Alex writes project reports.</p>"
            )
        )
        return (
            trig
            + '<div data-slot="'
            + slug
            + '-content" data-side="'
            + side
            + '"'
            + (
                ' role="dialog" id="options-popup" tabindex="-1" aria-labelledby="popup-title" aria-describedby="popup-description"'
                if slug == "popover"
                else ' aria-hidden="true"' if slug == "tooltip" else ""
            )
            + (' dir="rtl"' if rtl else "")
            + ">"
            + content
            + "</div>"
            + essential
        )

    css = (
        '[data-slot="'
        + slug
        + '-content"]{box-sizing:border-box;z-index:50;inline-size:max-content;max-inline-size:min(var(--ui-'
        + slug
        + "-max-width),calc(100vw - 16px));padding:var(--ui-"
        + slug
        + "-padding-block) var(--ui-"
        + slug
        + "-padding-inline);border-radius:var(--ui-"
        + slug
        + "-radius);background:var(--ui-color-"
        + ("foreground" if slug == "tooltip" else "background")
        + ");color:var(--ui-color-"
        + ("background" if slug == "tooltip" else "foreground")
        + ");font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);overflow-wrap:anywhere;outline:none;}\n"
    )
    if slug != "tooltip":
        css += (
            '[data-slot="'
            + slug
            + '-content"]{border:var(--ui-border-width) solid var(--ui-color-border);}\n[data-slot="'
            + slug
            + '-content"] p{margin:0;}\n'
        )
    if slug == "popover":
        css += '[data-slot="popover-content"]{display:flex;flex-direction:column;gap:10px;}\n[data-slot="popover-header"]{display:flex;flex-direction:column;gap:2px;}\n[data-slot="popover-title"]{margin:0;font:inherit;font-weight:var(--ui-font-weight-medium);}\n[data-slot="popover-description"]{color:var(--ui-color-muted-foreground);}\n'
    if slug == "tooltip":
        css += '.cn-tooltip-arrow{inline-size:8px;block-size:8px;position:absolute;background:var(--ui-color-foreground);fill:var(--ui-color-foreground);transform:rotate(45deg);}\n[data-slot="tooltip-content"][data-side="top"] .cn-tooltip-arrow{bottom:-4px;left:calc(50% - 4px);}\n[data-slot="tooltip-content"][data-side="bottom"] .cn-tooltip-arrow{top:-4px;left:calc(50% - 4px);}\n[data-slot="tooltip-content"][data-side="left"] .cn-tooltip-arrow{right:-4px;top:calc(50% - 4px);}\n[data-slot="tooltip-content"][data-side="right"] .cn-tooltip-arrow{left:-4px;top:calc(50% - 4px);}\n'
    stories = [
        fixture("open", popup(), {"open": True}),
        fixture("closed", popup(closed=True), {"open": False}),
        fixture("rtl", popup(rtl=True)),
    ] + [
        fixture("side-" + side, popup(side), {"side": side})
        for side in ["top", "right", "bottom", "left"]
    ]
    author(
        slug,
        parts=parts,
        css=css,
        stories=stories,
        default=popup(),
        layout=(
            "Actual "
            + p
            + " portal positioning, collision handling and defaults remain primitive-owned; CSS does not recreate anchor coordinates. Native radius/insets are adopted as semantic popup metrics, while width is fluid with an explicit bounded maximum. "
            + (
                "Tooltip uses native 8px corners and 8/12px insets, inverse foreground/background colors, and its actual internal Arrow class. The chosen usage hides duplicate visual tooltip text from accessibility and provides essential help persistently with a real aria-describedby relation; this is an explicit accessible usage, not a claim the pinned source automatically creates that relation."
                if slug == "tooltip"
                else (
                    "HoverCard keeps native 10px corners, 12/16px insets and 272px maximum; the real trigger remains an anchor and essential profile information is available outside the hover card. No invented Title/Description exports or automatic dialog role."
                    if slug == "hover-card"
                    else "Popover keeps native 10px corners/10px insets and the actual 288px source width maximum. Header gap is 2px with native 14/20 typography; Title/Description relations are explicitly supplied in the reference usage. The primitive owns opening, Escape, outside press, focus restoration and controlled callbacks."
                )
            )
        ),
        measurements=[
            metric(slug, node, "cornerRadius.0", "radius"),
            metric(slug, node, "layout.padding", "insets"),
        ],
    )

# Naming locators identify the meaningful native text/relationship in this
# reusable fixture, not a retired specimen's arbitrary DOM id.
for slug in ["collapsible", "tooltip", "hover-card"]:
    if selected and slug not in selected:
        continue
    f = LIB / "components" / slug
    record = read(f / "validation/completeness.json")
    selector = (
        '//a[@href="#profile" and normalize-space(.)="Alex profile"]'
        if slug == "hover-card"
        else (
            '//button[@type="button" and normalize-space(.)="Project details"]'
            if slug == "collapsible"
            else '//button[@type="button" and @aria-describedby="persistent-help" and normalize-space(.)="Save"]'
        )
    )
    record["requirements"]["A11Y-002"] = evidence(
        f, "accessibility.html", "xpath", selector
    )
    if slug == "tooltip":
        record["requirements"]["A11Y-001"] = evidence(
            f, "accessibility.html", "xpath", selector
        )
    write(f / "validation/completeness.json", record)
