"""Source-specific semantic feedback/content recipes, authored in bounded batches."""

from semantic_author import *
from urllib.parse import quote

PORTRAIT = "data:image/svg+xml," + quote(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#c7e8ff"/><circle cx="16" cy="12" r="6" fill="#345"/><path d="M4 32a12 12 0 0 1 24 0" fill="#345"/></svg>',
    safe="",
)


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
        selector=selector
        or (
            '[data-part="avatar-status"]'
            if slot == "avatar-status"
            else '[data-slot="' + slot + '"]'
        ),
        description=description,
        ownership="caller" if slot == "avatar-status" else "actual pinned wrapper",
    )


def fixture(id, html, inputs=None, state="default", steps=None):
    return dict(
        id=id,
        name=id.replace("-", " ").capitalize(),
        inputs=inputs or {},
        visualState=state,
        fixture=dict(html=html),
        steps=steps or [],
        expectation="Actual source slots, public variants and caller-provided meaning match the fixture; lifecycle changes are checked separately through the real source target.",
    )


add_tokens(
    "avatar",
    dict(
        size=dim(
            observed("avatar", "2192:2553", "width"),
            "Native default portrait diameter.",
        ),
        sizeSm=dim(observed("avatar", "2192:2567", "width"), "Native small diameter."),
        sizeLg=dim(observed("avatar", "2192:2561", "width"), "Native large diameter."),
        badgeSize=dim(
            observed("avatar", "2192:2529", "width"), "Native default badge diameter."
        ),
        badgeSizeSm=dim(
            observed("avatar", "2192:2531", "width"), "Native small badge diameter."
        ),
        badgeSizeLg=dim(
            observed("avatar", "2192:2528", "width"), "Native large badge diameter."
        ),
        overlap=dim(
            -observed("avatar", "2118:11461", "layout.gap"),
            "Native group overlap magnitude; logical layout mirrors in RTL.",
        ),
        ring=dim(2, "Pinned group and badge ring-2 utility."),
    ),
)


def avatar(size="default", image=False, badge=False):
    return (
        '<div data-slot="avatar" data-size="'
        + size
        + '">'
        + (
            '<img data-slot="avatar-image" src="' + PORTRAIT + '" alt="Alex Morgan"/>'
            if image
            else '<span data-slot="avatar-fallback" role="img" aria-label="Alex Morgan">AM</span>'
        )
        + (
            '<span data-slot="avatar-badge" aria-hidden="true"><svg viewBox="0 0 8 8" aria-hidden="true"><path d="m1 4 2 2 4-4"/></svg></span>'
            if badge
            else ""
        )
        + "</div>"
        + (
            '<span data-part="avatar-status">Alex Morgan — available</span>'
            if badge
            else ""
        )
    )


def avatar_group(rtl=False):
    return (
        '<div data-slot="avatar-group" role="group" aria-label="Report collaborators"'
        + (' dir="rtl"' if rtl else "")
        + ">"
        + avatar()
        + avatar(image=True)
        + '<div data-slot="avatar-group-count" aria-label="Four additional collaborators">+4</div></div>'
    )


css = """[data-slot="avatar"]{position:relative;display:flex;flex:none;inline-size:var(--ui-avatar-size);block-size:var(--ui-avatar-size);border-radius:50%;font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;user-select:none;}
[data-slot="avatar"][data-size="sm"]{inline-size:var(--ui-avatar-size-sm);block-size:var(--ui-avatar-size-sm);}
[data-slot="avatar"][data-size="lg"]{inline-size:var(--ui-avatar-size-lg);block-size:var(--ui-avatar-size-lg);}
[data-slot="avatar"]::after{content:"";position:absolute;inset:0;pointer-events:none;box-sizing:border-box;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:inherit;}
[data-slot="avatar-image"], [data-slot="avatar-fallback"]{box-sizing:border-box;inline-size:100%;block-size:100%;border-radius:inherit;}
[data-slot="avatar-image"]{object-fit:cover;}
[data-slot="avatar-fallback"]{display:flex;align-items:center;justify-content:center;background:var(--ui-color-muted);color:var(--ui-color-foreground);font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="avatar"][data-size="sm"] [data-slot="avatar-fallback"]{font-size:12px;line-height:16px;}
[data-slot="avatar-badge"]{position:absolute;right:0;bottom:0;display:inline-flex;align-items:center;justify-content:center;z-index:1;inline-size:var(--ui-avatar-badge-size);block-size:var(--ui-avatar-badge-size);border-radius:50%;background:var(--ui-color-primary);color:var(--ui-color-primary-foreground);box-shadow:0 0 0 var(--ui-avatar-ring) var(--ui-color-background);}
[data-slot="avatar"][data-size="sm"] [data-slot="avatar-badge"]{inline-size:var(--ui-avatar-badge-size-sm);block-size:var(--ui-avatar-badge-size-sm);}
[data-slot="avatar"][data-size="lg"] [data-slot="avatar-badge"]{inline-size:var(--ui-avatar-badge-size-lg);block-size:var(--ui-avatar-badge-size-lg);}
[data-slot="avatar-badge"]>svg{inline-size:8px;block-size:8px;}
[data-slot="avatar"][data-size="sm"] [data-slot="avatar-badge"]>svg{display:none;}
[data-slot="avatar-group"]{display:flex;align-items:center;min-inline-size:0;}
[data-slot="avatar-group"]>[data-slot="avatar"], [data-slot="avatar-group-count"]{box-shadow:0 0 0 var(--ui-avatar-ring) var(--ui-color-background);border-radius:50%;}
[data-slot="avatar-group"]>:not(:first-child){margin-inline-start:calc(-1*var(--ui-avatar-overlap));}
[data-slot="avatar-group-count"]{display:flex;flex:none;align-items:center;justify-content:center;inline-size:var(--ui-avatar-size);block-size:var(--ui-avatar-size);background:var(--ui-color-muted);color:var(--ui-color-muted-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
"""
stories = [
    fixture("fallback", avatar()),
    fixture("loaded-image", avatar(image=True)),
    fixture("group", avatar_group()),
    fixture("rtl-group", avatar_group(True)),
] + [
    fixture("badge-" + size, avatar(size, badge=True), {"size": size})
    for size in ["sm", "default", "lg"]
]
author(
    "avatar",
    parts={
        name: part(decl, slot, desc)
        for name, decl, slot, desc in [
            ("root", "Avatar", "avatar", "Actual portrait root with public size."),
            (
                "image",
                "AvatarImage",
                "avatar-image",
                "Loaded native image; alt is caller meaning.",
            ),
            (
                "fallback",
                "AvatarFallback",
                "avatar-fallback",
                "Fallback content mounted by primitive lifecycle; named image role belongs to this caller.",
            ),
            (
                "badge",
                "AvatarBadge",
                "avatar-badge",
                "Small visual badge, with status conveyed separately as ordinary text.",
            ),
            (
                "group",
                "AvatarGroup",
                "avatar-group",
                "Actual group layout, optional caller grouping/name.",
            ),
            (
                "status",
                "AvatarBadge",
                "avatar-status",
                "Caller-owned readable status outside the visual badge.",
            ),
            (
                "count",
                "AvatarGroupCount",
                "avatar-group-count",
                "Passive visible overflow count, not an invented action or size API.",
            ),
        ]
    },
    css=css,
    stories=stories,
    default=avatar(),
    layout="Actual Root sizes sm/default/lg map to native24/32/40px circles; source badge sizes map to8/10/12px. The primitive owns image loading/error and fallback delay. Root remains overflow-visible for the badge; image/fallback inherit circle clipping. Group retains native8px logical overlap and pinned2px rings. Native size/type artwork does not create a public type prop. Count has a selected default32px presentation because its actual API has no size prop; applications may explicitly adapt className for other group recipes. Badge uses the pinned physical right/bottom anchor even in RTL; ordinary adjacent text conveys any essential status. Independently authored portrait assets are fixtures, not extracted native image claims.",
    variants={"size": ["sm", "default", "lg"]},
    measurements=[
        dict(sourceNodeId=i, semanticRole=role, value=observed("avatar", i, "width"))
        for i, role in [
            ("2192:2567", "sizeSm"),
            ("2192:2553", "size"),
            ("2192:2561", "sizeLg"),
            ("2192:2531", "badgeSizeSm"),
            ("2192:2529", "badgeSize"),
            ("2192:2528", "badgeSizeLg"),
        ]
    ],
)

track = read(LIB / "figma/semantic-measurements/progress-track.json")
add_tokens(
    "progress",
    dict(
        trackHeight=dim(
            track["children"][0]["height"],
            "Native visible track height; the12px artwork frame contains4px track centered with4px empty margins.",
        ),
        gap=dim(
            12, "Pinned root gap-3 and native label20px to track-frame32px placement."
        ),
        radius=dim(
            track["children"][0]["cornerRadius"][0], "Native fully rounded track."
        ),
    ),
)


def progress(value=40, rtl=False):
    indeterminate = value is None
    attrs = (
        ' data-indeterminate=""'
        if indeterminate
        else (' data-complete=""' if value == 100 else ' data-progressing=""')
    )
    return (
        '<div data-slot="progress" role="progressbar" aria-labelledby="task-label" aria-valuemin="0" aria-valuemax="100"'
        + ("" if indeterminate else ' aria-valuenow="' + str(value) + '"')
        + ' aria-valuetext="'
        + ("indeterminate progress" if indeterminate else str(value) + "%")
        + '"'
        + attrs
        + (' dir="rtl"' if rtl else "")
        + '><span data-slot="progress-label" id="task-label">Uploading report</span><span data-slot="progress-value" aria-hidden="true">'
        + ("" if indeterminate else str(value) + "%")
        + '</span><div data-slot="progress-track"'
        + attrs
        + '><div data-slot="progress-indicator"'
        + attrs
        + (
            ""
            if indeterminate
            else ' style="inset-inline-start:0;height:inherit;width:'
            + str(value)
            + '%"'
        )
        + "></div></div></div>"
    )


css = """[data-slot="progress"]{display:flex;flex-wrap:wrap;gap:var(--ui-progress-gap);min-inline-size:0;color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="progress-label"]{min-inline-size:0;overflow-wrap:anywhere;}
[data-slot="progress-value"]{margin-inline-start:auto;font-variant-numeric:tabular-nums;}
[data-slot="progress-track"]{position:relative;display:flex;flex-basis:100%;inline-size:100%;block-size:var(--ui-progress-track-height);overflow:hidden;border-radius:var(--ui-progress-radius);background:var(--ui-color-muted);}
[data-slot="progress-indicator"]{block-size:100%;border-radius:inherit;background:var(--ui-color-primary);}
[data-slot="progress-indicator"][data-indeterminate]{inline-size:35%;margin-inline:auto;}
"""
author(
    "progress",
    parts={
        name: part(decl, slot, desc)
        for name, decl, slot, desc in [
            (
                "root",
                "Progress",
                "progress",
                "Actual named native progressbar; primitive clamps numeric state.",
            ),
            (
                "track",
                "ProgressTrack",
                "progress-track",
                "Actual full-width track automatically included by Progress.",
            ),
            (
                "indicator",
                "ProgressIndicator",
                "progress-indicator",
                "Actual primitive inline width, not a fixed specimen width.",
            ),
            (
                "label",
                "ProgressLabel",
                "progress-label",
                "Actual primitive-associated task label.",
            ),
            (
                "value",
                "ProgressValue",
                "progress-value",
                "Primitive localized/clamped visible value; empty for indeterminate.",
            ),
        ]
    },
    css=css,
    stories=[
        fixture("value-" + str(v), progress(v), {"value": v}) for v in [0, 40, 100]
    ]
    + [
        fixture("indeterminate", progress(None), {"value": None}),
        fixture("rtl", progress(40, True), {"value": 40, "dir": "rtl"}),
    ],
    default=progress(),
    layout="The pinned Progress root adds exactly one Track/Indicator after caller children; callers should not add a duplicate default track. Visible native track height is4px inside a12px artwork frame, confirmed by the separate deep native read. The source root gap12px and native full corner are semantic metrics; sample384px width and240px range are observations, never runtime dimensions. The primitive owns clamping, localized value, aria-valuenow/valuetext and inline indicator percentage across min/max; CSS preserves that inline width and logical start in RTL. Indeterminate state has no numeric value: this reference uses a static centered35% segment plus the real indeterminate description, without inventing a measured animation timing. The caller provides separate completion/error feedback; progress itself is passive and has no disabled or keyboard-action API.",
    measurements=[
        dict(
            sourceFile="../../../figma/semantic-measurements/progress-track.json",
            sourceSha256=sha(LIB / "figma/semantic-measurements/progress-track.json"),
            sourceNodeId=track["children"][0]["id"],
            property="height",
            value=track["children"][0]["height"],
            semanticRole="trackHeight",
        ),
        dict(
            sourceNodeId="2066:2393",
            property="height",
            value=20,
            semanticRole="native label row height",
        ),
    ],
)

# Attachment states are caller-owned presentation, never a hidden upload engine.
add_tokens(
    "attachment",
    dict(
        radius=dim(
            observed("attachment", "2376:1339", "cornerRadius.0"),
            "Native attachment surface corner.",
        ),
        padding=dim(
            observed("attachment", "2376:1339", "layout.padding.0"),
            "Native tile inset.",
        ),
        gap=dim(
            observed("attachment", "2376:1339", "layout.gap"), "Native tile spacing."
        ),
        media=dim(
            observed("attachment", "2376:1160", "width"),
            "Native Large media maps to actual default size.",
        ),
        mediaSm=dim(
            observed("attachment", "2376:1159", "width"),
            "Native Medium media maps to actual sm size.",
        ),
        mediaXs=dim(
            observed("attachment", "2376:1158", "width"),
            "Native Small media maps to actual xs size.",
        ),
        mediaRadius=dim(
            observed("attachment", "2376:1160", "cornerRadius.0"),
            "Native media corner.",
        ),
        tileWidth=dim(
            observed("attachment", "2376:1342", "width"),
            "Selected native vertical tile preferred width, clamped to available width; not a universal filename width.",
        ),
    ),
)


def attachment(
    state="error",
    size="default",
    vertical=False,
    thumb=False,
    trigger=True,
    status=True,
):
    root = (
        '<div data-slot="attachment" data-state="'
        + state
        + '" data-size="'
        + size
        + '" data-orientation="'
        + ("vertical" if vertical else "horizontal")
        + '">'
    )
    root += (
        '<div data-slot="attachment-media" data-variant="'
        + ("image" if thumb else "icon")
        + '">'
        + (
            '<img src="' + PORTRAIT + '" alt=""/>'
            if thumb
            else '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M6 2h8l4 4v16H6z" fill="none" stroke="currentColor"/></svg>'
        )
        + '</div><div data-slot="attachment-content"><span data-slot="attachment-title">annual-report.pdf</span><span data-slot="attachment-description">'
        + (
            {
                "error": "Upload failed. Check the connection and retry.",
                "idle": "Ready to attach.",
                "uploading": "Uploading report.",
                "processing": "Processing report.",
                "done": "PDF · 2 MB",
            }[state]
        )
        + "</span></div>"
    )
    if trigger:
        root += '<button type="button" data-slot="attachment-trigger" aria-label="Open annual-report.pdf"></button>'
    root += (
        '<div data-slot="attachment-actions"><button type="button" data-slot="attachment-action" class="cn-button cn-button-variant-ghost cn-button-size-icon-xs" aria-describedby="code-help" aria-label="Retry annual-report.pdf"'
        + (' disabled=""' if state in ["uploading", "processing"] else "")
        + '><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M4 10a8 8 0 1 1 1 9M4 4v6h6" fill="none" stroke="currentColor"/></svg></button></div></div>'
    )
    if status:
        root += (
            '<p role="status">'
            + (
                "annual-report.pdf upload failed."
                if state == "error"
                else "annual-report.pdf: " + state + "."
            )
            + "</p>"
        )
    return root


css = """@import "../button/layout.css";
[data-slot="attachment"]{position:relative;box-sizing:border-box;display:flex;flex-wrap:wrap;align-items:center;min-inline-size:0;max-inline-size:100%;gap:var(--ui-attachment-gap);padding:var(--ui-attachment-padding);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-attachment-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="attachment"][data-state="idle"]{border-style:dashed;}
[data-slot="attachment"][data-state="error"]{border-color:color-mix(in srgb,var(--ui-color-destructive) 30%,transparent);}
[data-slot="attachment"]:has(>[data-slot="attachment-trigger"]):hover{background:var(--ui-color-muted);}
[data-slot="attachment"]:has(>[data-slot="attachment-trigger"]:focus-visible){outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="attachment-media"]{display:flex;flex:none;align-items:center;justify-content:center;inline-size:var(--ui-attachment-media);block-size:var(--ui-attachment-media);overflow:hidden;border-radius:var(--ui-attachment-media-radius);background:var(--ui-color-muted);}
[data-slot="attachment"][data-size="sm"] [data-slot="attachment-media"]{inline-size:var(--ui-attachment-media-sm);block-size:var(--ui-attachment-media-sm);}
[data-slot="attachment"][data-size="xs"] [data-slot="attachment-media"]{inline-size:var(--ui-attachment-media-xs);block-size:var(--ui-attachment-media-xs);}
[data-slot="attachment-media"] svg{inline-size:20px;block-size:20px;pointer-events:none;}
[data-slot="attachment-media"] img{inline-size:100%;block-size:100%;object-fit:cover;}
[data-slot="attachment"][data-state="error"] [data-slot="attachment-media"]{background:var(--ui-color-destructive-subtle);color:var(--ui-color-destructive);}
[data-slot="attachment-content"]{flex:1;min-inline-size:0;max-inline-size:100%;}
[data-slot="attachment-title"], [data-slot="attachment-description"]{display:block;min-inline-size:0;max-inline-size:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
[data-slot="attachment-title"]{font-weight:var(--ui-font-weight-medium);}
[data-slot="attachment-description"]{color:var(--ui-color-muted-foreground);}
[data-slot="attachment"][data-state="error"] [data-slot="attachment-description"]{color:var(--ui-color-destructive);}
[data-slot="attachment"][data-size="xs"] [data-slot="attachment-content"], [data-slot="attachment"][data-size="sm"] [data-slot="attachment-content"]{font-size:12px;line-height:16px;}
[data-slot="attachment-trigger"]{position:absolute;inset:0;z-index:1;border:0;border-radius:inherit;background:transparent;outline:none;cursor:pointer;}
[data-slot="attachment-actions"]{position:relative;z-index:2;display:flex;flex:none;align-items:center;gap:4px;}
[data-slot="attachment-action"]{position:relative;z-index:2;}
[data-slot="attachment"][data-orientation="vertical"]{flex-direction:column;align-items:stretch;inline-size:min(100%,var(--ui-attachment-tile-width));}
[data-slot="attachment"][data-orientation="vertical"] [data-slot="attachment-media"][data-variant="image"]{inline-size:100%;block-size:auto;aspect-ratio:1;}
[data-slot="attachment-group"]{display:flex;min-inline-size:0;gap:var(--ui-attachment-gap);overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;}
[data-slot="attachment-group"]>[data-slot="attachment"]{flex:none;scroll-snap-align:start;}
"""
default = attachment()
group = (
    '<div data-slot="attachment-group" role="group" aria-label="Attached files">'
    + attachment("done", vertical=True, thumb=True, status=False)
    + attachment("idle", vertical=True, thumb=True, status=False)
    + "</div>"
)
stories = (
    [
        fixture("state-" + state, attachment(state), {"state": state})
        for state in ["idle", "uploading", "processing", "error", "done"]
    ]
    + [
        fixture("size-" + size, attachment(size=size), {"size": size})
        for size in ["sm", "xs"]
    ]
    + [
        fixture(
            "vertical-thumbnail",
            attachment("done", vertical=True, thumb=True),
            {"orientation": "vertical", "media": {"variant": "image"}},
        ),
        fixture("group", group),
        fixture("hovered", default, steps=[{"action": "hover", "part": "root"}]),
        fixture(
            "trigger-focus",
            default,
            steps=[{"action": "focus", "part": "trigger", "keyboard": True}],
        ),
    ]
)
author(
    "attachment",
    parts={
        name: part(decl, slot, desc)
        for name, decl, slot, desc in [
            (
                "root",
                "Attachment",
                "attachment",
                "Passive file/state surface with actual size and orientation.",
            ),
            (
                "media",
                "AttachmentMedia",
                "attachment-media",
                "Icon or image variant; caller supplies appropriate image alt.",
            ),
            (
                "content",
                "AttachmentContent",
                "attachment-content",
                "Flexible file metadata stack.",
            ),
            (
                "title",
                "AttachmentTitle",
                "attachment-title",
                "Complete filename in text; visual truncation never removes its accessible text.",
            ),
            (
                "description",
                "AttachmentDescription",
                "attachment-description",
                "File metadata or actionable error wording.",
            ),
            (
                "actions",
                "AttachmentActions",
                "attachment-actions",
                "Independent native actions above any whole-tile trigger.",
            ),
            (
                "action",
                "AttachmentAction",
                "attachment-action",
                "Actual delegated Button, ghost/icon-xs defaults.",
            ),
            (
                "trigger",
                "AttachmentTrigger",
                "attachment-trigger",
                "Actual useRender native button or explicit caller link; sibling to secondary actions.",
            ),
            (
                "group",
                "AttachmentGroup",
                "attachment-group",
                "Native overflow/snap layout, never selection state.",
            ),
        ]
    },
    css=css,
    stories=stories,
    default=default,
    layout="The source root state idle/uploading/processing/error/done is caller styling, not an upload engine. Native default radius18px/inset8px/gap8px and media40/32/28px (mapped to actual default/sm/xs) are reusable metrics. The selected vertical thumbnail recipe prefers native120px tiles and clamps to available width; horizontal file rows remain fluid, never fixed384px source examples. Vertical height is intrinsic, including independent actions, rather than clipping content to the native168px specimen height. Compact metadata12/16 is an explicit reference size decision; default14/20 uses native shared type roles. Media radius10px and default20px glyph are explicit native-aligned roles. All text remains in the DOM despite truncation. Secondary actions occupy a higher stacking layer than the actual whole-tile Trigger, so Retry and Open do not intercept one another. A caller status paragraph and filename-qualified labels provide concrete task meaning; disabled belongs to each native action, never a fabricated Attachment disabled API. Image thumbnail art is an independent fixture, not extracted file content.",
    variants={
        "state": ["idle", "uploading", "processing", "error", "done"],
        "size": ["default", "sm", "xs"],
        "orientation": ["horizontal", "vertical"],
        "media.variant": ["icon", "image"],
    },
    measurements=[
        dict(
            sourceNodeId=i,
            property=path,
            value=observed("attachment", i, path),
            semanticRole=role,
        )
        for i, path, role in [
            ("2376:1339", "cornerRadius.0", "radius"),
            ("2376:1339", "layout.padding.0", "padding"),
            ("2376:1160", "width", "media"),
            ("2376:1159", "width", "mediaSm"),
            ("2376:1158", "width", "mediaXs"),
            ("2376:1342", "width", "selected vertical tile width"),
        ]
    ],
)

# Trace is passive content with an explicitly delegated real Collapsible.
add_tokens(
    "trace",
    dict(
        gap=dim(
            observed("trace", "2731:3905", "layout.gap"), "Native trace stack gap."
        ),
        lineGap=dim(observed("trace", "2731:3546", "layout.gap"), "Native line gap."),
        iconSize=dim(16, "Native terminal/chevron glyph bounds."),
        descriptionOpacity=token(
            "number",
            0.7,
            "Native metadata opacity and source text-muted-foreground/70 utility.",
        ),
        pendingOpacity=token("number", 0.6, "Pinned pending status utility."),
        panelInset=dim(
            24, "Explicit alignment beneath16px leading icon plus8px line gap."
        ),
        motion=token(
            "duration",
            dict(value=150, unit="ms"),
            "Explicit reference panel transition; static artwork cannot establish timing.",
        ),
    ),
)


def trace(open=True, status="error", disabled=False):
    return (
        '<div data-slot="trace"><div data-slot="trace-collapsible"><button type="button" data-slot="trace-collapsible-trigger" aria-expanded="'
        + str(open).lower()
        + '"'
        + (' aria-controls="trace-panel"' if open else "")
        + (' disabled=""' if disabled else "")
        + '><span data-slot="trace-line"'
        + (' data-status="' + status + '"' if status else "")
        + '><span data-slot="trace-icon" aria-hidden="true">!</span><span data-slot="trace-title">Report generation '
        + (
            "failed"
            if status == "error"
            else (
                "running"
                if status == "running"
                else "pending" if status == "pending" else "finished"
            )
        )
        + '</span><span data-slot="trace-description">'
        + ("Connection unavailable" if status == "error" else "2 seconds")
        + '</span></span><span data-slot="trace-icon" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m9 6 6 6-6 6" fill="none" stroke="currentColor"/></svg></span></button>'
        + (
            '<div data-slot="trace-collapsible-content" id="trace-panel"><div data-slot="trace-collapsible-content-inner"><p>Check the connection, then retry from the report action.</p><button type="button">Trace detail action</button></div></div>'
            if open
            else ""
        )
        + "</div></div>"
    )


css = """[data-slot="trace"], [data-slot="trace-collapsible"]{display:flex;flex-direction:column;min-inline-size:0;inline-size:100%;gap:var(--ui-trace-gap);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="trace-line"]{display:flex;align-items:center;gap:var(--ui-trace-line-gap);inline-size:fit-content;max-inline-size:100%;min-inline-size:0;color:var(--ui-color-muted-foreground);}
[data-slot="trace-title"]{min-inline-size:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:var(--ui-font-weight-medium);}
[data-slot="trace-icon"]{display:flex;flex:none;align-items:center;justify-content:center;inline-size:var(--ui-trace-icon-size);block-size:var(--ui-trace-icon-size);}
[data-slot="trace-icon"] svg{inline-size:100%;block-size:100%;pointer-events:none;}
[data-slot="trace-description"]{flex-shrink:1;min-inline-size:0;overflow-wrap:anywhere;font-variant-numeric:tabular-nums;color:var(--ui-color-muted-foreground);opacity:var(--ui-trace-description-opacity);}
[data-slot="trace-line"][data-status="error"]{color:var(--ui-color-destructive);}
[data-slot="trace-line"][data-status="pending"]{opacity:var(--ui-trace-pending-opacity);}
[data-slot="trace-collapsible-trigger"]{display:flex;align-items:center;gap:var(--ui-trace-line-gap);inline-size:fit-content;max-inline-size:100%;min-inline-size:0;padding:0;border:0;background:transparent;color:var(--ui-color-muted-foreground);font:inherit;text-align:start;outline:none;cursor:pointer;}
[data-slot="trace-collapsible-trigger"]:hover [data-slot="trace-line"]:not([data-status="error"]){color:var(--ui-color-foreground);}
[data-slot="trace-collapsible-trigger"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="trace-collapsible-trigger"]:disabled{opacity:0.5;cursor:default;}
[data-slot="trace-collapsible-trigger"]>[data-slot="trace-icon"]:last-child{transition:transform var(--ui-trace-motion);}
[data-slot="trace-collapsible-trigger"][aria-expanded="true"]>[data-slot="trace-icon"]:last-child{transform:rotate(90deg);}
[data-slot="trace-collapsible-content"]{height:var(--collapsible-panel-height,auto);min-inline-size:0;overflow:hidden;transition:height var(--ui-trace-motion);}
[data-slot="trace-collapsible-content"][data-starting-style], [data-slot="trace-collapsible-content"][data-ending-style]{height:0;}
[data-slot="trace-collapsible-content-inner"]{min-inline-size:0;padding-inline-start:var(--ui-trace-panel-inset);color:var(--ui-color-muted-foreground);overflow-wrap:anywhere;}
[data-slot="trace-collapsible-content-inner"] p{margin:0;}
@media(prefers-reduced-motion:reduce){[data-slot="trace-collapsible-content"], [data-slot="trace-collapsible-trigger"]>[data-slot="trace-icon"]:last-child{transition:none;}}
"""
default = trace()
stories = [
    fixture(
        "status-" + (status or "default"),
        trace(status=status),
        {"line": {"status": status}},
    )
    for status in [None, "running", "error", "pending"]
] + [
    fixture("closed", trace(False), {"collapsible": {"open": False}}),
    fixture("disabled", trace(disabled=True), {"collapsible": {"disabled": True}}),
    fixture(
        "hovered", trace(status=None), steps=[{"action": "hover", "part": "trigger"}]
    ),
    fixture(
        "focused",
        default,
        steps=[{"action": "focus", "part": "trigger", "keyboard": True}],
    ),
]
for state in ["starting", "ending"]:
    story = fixture(
        state,
        default.replace(
            'data-slot="trace-collapsible-content"',
            'data-slot="trace-collapsible-content" data-' + state + '-style=""',
        ),
        state=state,
    )
    story["fixture"]["primitiveOutputState"] = state
    stories.append(story)
for story in stories:
    inputs = story["inputs"].setdefault("collapsible", {})
    inputs.pop("open", None)
    inputs["defaultOpen"] = (
        'data-slot="trace-collapsible-content"' in story["fixture"]["html"]
    )

author(
    "trace",
    parts={
        name: part(decl, slot, desc)
        for name, decl, slot, desc in [
            ("root", "Trace", "trace", "Passive trace stack, no automatic live log."),
            (
                "line",
                "TraceLine",
                "trace-line",
                "Actual optional running/error/pending presentation.",
            ),
            (
                "icon",
                "TraceIcon",
                "trace-icon",
                "Decorative leading and internal trailing glyph.",
            ),
            (
                "title",
                "TraceTitle",
                "trace-title",
                "Complete textual task/result despite optional truncation.",
            ),
            (
                "description",
                "TraceDescription",
                "trace-description",
                "Readable supporting detail/duration.",
            ),
            (
                "collapsible",
                "TraceCollapsible",
                "trace-collapsible",
                "Delegated actual Collapsible root; controlled open requires callback in source type.",
            ),
            (
                "trigger",
                "TraceCollapsibleTrigger",
                "trace-collapsible-trigger",
                "Real native disclosure button, with actual appended trailing icon.",
            ),
            (
                "content",
                "TraceCollapsibleContent",
                "trace-collapsible-content",
                "Primitive panel, distinct from its internal content wrapper.",
            ),
            (
                "content-inner",
                "TraceCollapsibleContent",
                "trace-collapsible-content-inner",
                "Actual source inner wrapper and padding alignment.",
            ),
        ]
    },
    css=css,
    default=default,
    stories=stories,
    layout="Trace owns passive14/20 content with native8px stack/line gaps and16px glyphs; running/error/pending are actual optional TraceLine statuses, not operation engines. Native default title Medium versus hover Regular conflicts are retained in evidence; this reference keeps Medium across states to avoid reflow. Error is explicit readable wording, not color alone; metadata retains native70% opacity and pending the pinned60% utility. Description may shrink/wrap to remain usable in narrow views, an explicit adaptation of the pinned shrink-0 utility. The delegated primitive owns open/focus/cancellation; native Enter/Space toggles the real trigger and the internal trailing glyph rotates once. The actual inner content wrapper aligns24px beneath the leading icon/gap. Panel height binds the real primitive --collapsible-panel-height, with explicit150ms reference motion and reduced-motion disablement. Running shimmer is not essential meaning; this bounded reference keeps stable readable text rather than inventing measured animation from static artwork.",
    runtime={
        "--collapsible-panel-height": dict(
            source="../../sources/shadcn/apps/v4/registry/bases/base/ui/trace.tsx.source#TraceCollapsibleContent",
            purpose="Actual underlying Collapsible measured panel height used by the pinned Trace wrapper.",
        )
    },
    measurements=[
        dict(
            sourceNodeId="2731:3546",
            property="layout.gap",
            value=observed("trace", "2731:3546", "layout.gap"),
            semanticRole="lineGap",
        ),
        dict(
            sourceNodeId="2731:3539",
            property="text",
            value=observed("trace", "2731:3539", "text"),
            semanticRole="native default title",
        ),
        dict(
            sourceNodeId="2731:3859",
            property="text",
            value=observed("trace", "2731:3859", "text"),
            semanticRole="native hover conflict",
        ),
    ],
)


# Code presentation uses the actual primitive-free pre/code/line structure.
# Highlight colors are explicit reference decisions where the kit is unbound.
def rgba(hex_value, description, alpha=1):
    v = hex_value.lstrip("#")
    return token(
        "color",
        dict(
            colorSpace="srgb",
            components=[int(v[i : i + 2], 16) / 255 for i in [0, 2, 4]],
            alpha=alpha,
        ),
        description,
    )


add_tokens(
    "code-block",
    dict(
        radius=dim(
            observed("code-block", "2718:635", "cornerRadius.0"),
            "Native code surface corner.",
        ),
        padding=dim(
            observed("code-block", "2718:665", "layout.padding.0"),
            "Native code content inset.",
        ),
        gap=dim(
            observed("code-block", "2716:518", "layout.gap"),
            "Native header/action spacing.",
        ),
        font=token(
            "fontFamily",
            "Geist Mono",
            "Native actual text runs and line numbers; pinned supplied Geist1.4.2 Medium face.",
        ),
        fontSize=dim(
            observed("code-block", "2717:567", "text.fontSize"),
            "Native mono line-number and actual text-run size.",
        ),
        lineHeight=dim(
            observed("code-block", "2717:567", "text.lineHeight"),
            "Native actual mono text20px line height, distinct from22.75px artwork row frame.",
        ),
        fontWeight=token("number", 500, "Native mono Medium text runs."),
        highlightLight=rgba(
            "E4E4E7", "Native unbound highlighted line surface at50% opacity.", 0.5
        ),
        highlightDark=rgba(
            "FAFAFA",
            "Explicit dark highlighted surface at10%, preserving readable foreground.",
            0.1,
        ),
        addedLight=rgba(
            "166534",
            "Explicit reference added-line foreground; textual plus/legend supplies meaning.",
        ),
        addedDark=rgba(
            "4ADE80",
            "Explicit dark added-line foreground, not an observed unbound native token.",
        ),
    ),
)


def code_block(
    *,
    size="default",
    variant="default",
    wrap=False,
    numbered=True,
    floating=False,
    copied=False,
    dark=False,
    darkSelf=False,
    disabled=False
):
    root = (
        '<div data-slot="code-block" data-size="'
        + size
        + '" data-variant="'
        + variant
        + '"'
        + (' data-theme="dark"' if darkSelf else "")
        + ">"
    )
    copy = (
        '<div data-slot="code-block-actions"><button type="button" data-slot="code-block-copy-button" class="cn-button cn-button-variant-ghost cn-button-size-icon-xs" aria-describedby="code-help" aria-label="'
        + ("Copied" if copied else "Copy")
        + '"'
        + (' data-copied="true"' if copied else "")
        + (' disabled=""' if disabled else "")
        + '><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M9 9h12v12H9zM3 15V3h12" fill="none" stroke="currentColor"/></svg></button><span class="sr-only" aria-live="polite">'
        + ("Copied" if copied else "")
        + "</span></div>"
    )
    root += (
        copy
        if floating
        else '<div data-slot="code-block-header"><div data-slot="code-block-title">report.js</div>'
        + copy
        + "</div>"
    )
    root += (
        '<pre data-slot="code-block-content" dir="ltr" tabindex="0" aria-labelledby="code-heading" aria-describedby="code-help"'
        + (' data-wrap="true"' if wrap else "")
        + (' data-numbered="true"' if numbered else "")
        + ' style="counter-reset:line 6"><code data-slot="code-block-code">'
    )
    for state, text in [
        ("default", 'const project = "Annual report";'),
        ("added", "+ const added = 1;"),
        ("removed", "- const removed = 0;"),
        ("highlighted", "console.log(project);"),
    ]:
        root += (
            '<span data-slot="code-block-line" data-variant="'
            + state
            + '"><span data-slot="code-block-line-content">'
            + text
            + "</span></span>"
        )
    root += '</code></pre><div data-slot="code-block-footer">JavaScript · + added; − removed</div></div>'
    result = (
        '<h2 id="code-heading">Report code example</h2>'
        + root
        + '<p id="code-help">Select the code and copy manually if clipboard copying is unavailable.</p>'
    )
    return '<div data-theme="dark">' + result + "</div>" if dark else result


css = """@import "../button/layout.css";
[data-slot="code-block"]{--reference-code-highlight:var(--ui-code-block-highlight-light);--reference-code-added:var(--ui-code-block-added-light);position:relative;display:flex;flex-direction:column;inline-size:100%;min-inline-size:0;overflow:hidden;border-radius:var(--ui-code-block-radius);background:var(--ui-color-muted);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-theme="dark"] [data-slot="code-block"], [data-slot="code-block"][data-theme="dark"]{--reference-code-highlight:var(--ui-code-block-highlight-dark);--reference-code-added:var(--ui-code-block-added-dark);}
[data-slot="code-block"][data-variant="destructive"]{box-shadow:inset 0 0 0 var(--ui-border-width) var(--ui-color-destructive);}
[data-slot="code-block-header"]{display:flex;align-items:center;min-inline-size:0;gap:var(--ui-code-block-gap);padding:var(--ui-code-block-padding) var(--ui-code-block-padding) 0;}
[data-slot="code-block-title"]{min-inline-size:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:var(--ui-font-weight-medium);}
[data-slot="code-block-actions"]{display:flex;flex:none;align-items:center;margin-inline-start:auto;gap:var(--ui-code-block-gap);}
[data-slot="code-block"]>[data-slot="code-block-actions"]{position:absolute;z-index:1;inset-block-start:8px;inset-inline-end:8px;opacity:0;}
[data-slot="code-block"]:hover>[data-slot="code-block-actions"], [data-slot="code-block"]:focus-within>[data-slot="code-block-actions"]{opacity:1;}
@media(pointer:coarse){[data-slot="code-block"]>[data-slot="code-block-actions"]{opacity:1;}}
[data-slot="code-block-copy-button"] svg{inline-size:16px;block-size:16px;}
[data-slot="code-block-actions"] .sr-only{position:absolute;inline-size:1px;block-size:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap;}
[data-slot="code-block-content"]{box-sizing:border-box;min-inline-size:0;min-block-size:0;max-block-size:28rem;margin:0;overflow:auto;padding:var(--ui-code-block-padding);font-family:var(--ui-code-block-font),ui-monospace,monospace;font-weight:var(--ui-code-block-font-weight);font-size:var(--ui-code-block-font-size);line-height:var(--ui-code-block-line-height);white-space:pre;text-align:start;outline:none;}
[data-slot="code-block-content"]:focus-visible{box-shadow:inset 0 0 0 var(--ui-border-width) var(--ui-color-ring);}
[data-slot="code-block-content"][data-wrap]{white-space:pre-wrap;overflow-wrap:anywhere;}
[data-slot="code-block-code"]{display:grid;min-block-size:1lh;min-inline-size:max-content;align-content:start;font:inherit;}
[data-slot="code-block-content"][data-wrap] [data-slot="code-block-code"]{min-inline-size:0;}
[data-slot="code-block-content"][data-numbered] [data-slot="code-block-code"]{grid-template-columns:auto 1fr;}
[data-slot="code-block-line"]{position:relative;display:block;min-block-size:1lh;}
[data-slot="code-block-line-content"]{min-inline-size:0;}
[data-slot="code-block-content"][data-numbered] [data-slot="code-block-line"]{grid-column:span 2;display:grid;grid-template-columns:subgrid;counter-increment:line;column-gap:16px;}
[data-slot="code-block-content"][data-numbered] [data-slot="code-block-line"]::before{content:counter(line) / "";user-select:none;text-align:end;color:var(--ui-color-muted-foreground);min-inline-size:24px;}
[data-slot="code-block-line"][data-variant="highlighted"]{background:var(--reference-code-highlight);}
[data-slot="code-block-line"][data-variant="added"]{color:var(--reference-code-added);}
[data-slot="code-block-line"][data-variant="removed"]{color:var(--ui-color-destructive);}
[data-slot="code-block-footer"]{display:flex;align-items:center;min-inline-size:0;padding:0 var(--ui-code-block-padding) var(--ui-code-block-padding);color:var(--ui-color-muted-foreground);font-size:12px;line-height:16px;overflow-wrap:anywhere;}
[data-slot="code-block"][data-size="sm"] [data-slot="code-block-content"]{font-size:12px;line-height:16px;}
"""
default = code_block()
stories = [
    fixture("numbered", default, {"content": {"lineNumbers": True, "startLine": 7}}),
    fixture("plain", code_block(numbered=False), {"content": {"lineNumbers": False}}),
    fixture("wrapped", code_block(wrap=True), {"content": {"wrap": True}}),
    fixture("small", code_block(size="sm"), {"size": "sm"}),
    fixture(
        "destructive", code_block(variant="destructive"), {"variant": "destructive"}
    ),
    fixture("copied", code_block(copied=True), state="copied"),
    fixture(
        "disabled-copy", code_block(disabled=True), {"copyButton": {"disabled": True}}
    ),
    fixture("floating-actions", code_block(floating=True)),
    fixture(
        "floating-hover",
        code_block(floating=True),
        steps=[{"action": "hover", "part": "root"}],
    ),
    fixture(
        "floating-focus",
        code_block(floating=True),
        steps=[{"action": "focus", "part": "copy", "keyboard": True}],
    ),
    fixture(
        "pre-focus",
        default,
        steps=[{"action": "focus", "part": "content", "keyboard": True}],
    ),
    fixture("dark-host", code_block(dark=True)),
    fixture("dark-root", code_block(darkSelf=True)),
]
for story in stories:
    story["inputs"].setdefault("copyButton", {}).setdefault(
        "value",
        'const project = "Annual report";\n+ const added = 1;\n- const removed = 0;\nconsole.log(project);',
    )
    if story["visualState"] == "copied":
        story["fixture"][
            "sourceOutputState"
        ] = "Successful clipboard promise sets the private copied state; no public copied prop."

author(
    "code-block",
    parts={
        name: part(decl, slot, desc)
        for name, decl, slot, desc in [
            (
                "root",
                "CodeBlock",
                "code-block",
                "Actual passive source surface with variant and size.",
            ),
            (
                "header",
                "CodeBlockHeader",
                "code-block-header",
                "Optional actual header wrapper.",
            ),
            (
                "title",
                "CodeBlockTitle",
                "code-block-title",
                "Actual source div, not an automatic heading; caller supplies code heading.",
            ),
            (
                "actions",
                "CodeBlockActions",
                "code-block-actions",
                "Actual independent actions; direct-root placement reveals on hover/focus/coarse pointer.",
            ),
            (
                "copy",
                "CodeBlockCopyButton",
                "code-block-copy-button",
                "Actual Button with required exact caller value and source success/promise rejection behavior.",
            ),
            (
                "content",
                "CodeBlockContent",
                "code-block-content",
                "Native focusable pre with source LTR/wrap/numbering behavior.",
            ),
            (
                "code",
                "CodeBlockContent",
                "code-block-code",
                "Actual internal code element, not an extra public export.",
            ),
            (
                "line",
                "CodeBlockLine",
                "code-block-line",
                "Actual source line and optional diff/highlight variant.",
            ),
            (
                "line-content",
                "CodeBlockLine",
                "code-block-line-content",
                "Actual internal span; empty source line preserves newline.",
            ),
            (
                "footer",
                "CodeBlockFooter",
                "code-block-footer",
                "Actual supporting metadata or legend.",
            ),
        ]
    },
    css=css,
    default=default,
    stories=stories,
    layout="The actual source pre/code/line hierarchy and public wrap/lineNumbers/startLine semantics lead the recipe. Native18px surface corners,16px section/content insets and8px header gap remain semantic metrics; source448px example widths are never fixed. Actual native text runs and line-number text specify Geist Mono Medium14/20, despite a22.75px artwork row frame; the pinned supplied font follows those text values. Compact12/16 and28rem maximum scroll height are explicit reference decisions. Native unbound highlighted zinc at50% is retained for light mode, with an explicit10% light foreground tint in dark mode for readable text; added-line colors and destructive inset stroke are explicit visual decisions because pinned wrapper classes define the variants without these scalar values. The visible +/− text and legend carry diff meaning independently of color. Code content remains LTR inside RTL hosts. Counter-only line numbers have empty speech alternative where supported, and Copy always uses the caller value rather than rendered numbers or diff DOM. Headerless actions reveal on hover, focus-within and coarse pointers; the real native Button remains independently reachable. Copy success,2000ms reset and swallowed rejection remain actual source behavior; persistent selection instructions provide the concrete fallback. Root never executes code or adds a syntax highlighter.",
    variants={
        "variant": ["default", "destructive"],
        "size": ["default", "sm"],
        "content": {"wrap": "boolean", "lineNumbers": "boolean", "startLine": "number"},
        "line.variant": ["default", "added", "removed", "highlighted"],
    },
    measurements=[
        dict(
            sourceNodeId=i,
            property=path,
            value=observed("code-block", i, path),
            semanticRole=role,
        )
        for i, path, role in [
            ("2718:635", "cornerRadius.0", "radius"),
            ("2718:665", "layout.padding.0", "padding"),
            ("2716:518", "layout.gap", "header gap"),
            ("2717:567", "text", "mono typography"),
            ("2718:576", "fills", "unbound highlight surface"),
        ]
    ],
)
if not selected or "code-block" in selected:
    f = LIB / "components/code-block"
    u = read(f / "ux.json")
    u["referenceDecision"] = (
        "Concrete selectable code, exact caller copy value, caller heading/selection instructions, explicit compact layout and diff color/text legend are reference composition. Clipboard rejection does not invent an onCopyError callback; the pinned source behavior remains visible. Supplied Geist Mono Medium matches observed native text runs."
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
