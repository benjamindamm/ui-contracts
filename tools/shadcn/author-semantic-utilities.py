"""Reusable source slots for bounded scrolling, OTP and Embla carousel."""

from semantic_author import *


def part(decl, selector, description, ownership="actual source wrapper"):
    return {
        "kind": "element",
        "declaration": decl,
        "selector": selector,
        "description": description,
        "ownership": ownership,
    }


def story(name, html, inputs=None, steps=None):
    return {
        "id": name,
        "name": name.replace("-", " ").capitalize(),
        "inputs": inputs or {},
        "visualState": "default",
        "fixture": {"html": html},
        "steps": steps or [],
        "expectation": "Finite semantic source composition; native input/scroll/snap behavior is checked separately in the actual adapter.",
    }


add_tokens(
    "scroll-area",
    {
        "radius": dim(
            observed("scroll-area", "2068:331", "cornerRadius.0"),
            "Native clipped scroll container corner.",
        ),
        "inset": dim(16, "Native scroll content inset."),
        "height": dim(
            288,
            "Native selected bounded viewport height; public caller can override with className/style.",
        ),
        "thumbWidth": dim(
            6,
            "Native thumb thickness; scrollbar includes1px source padding on each side.",
        ),
        "barWidth": dim(8, "Six pixel native thumb plus source1px padding twice."),
        "thumbMinimum": dim(
            16,
            "Chosen minimum draggable thumb size; actual length follows primitive measurements.",
        ),
    },
)


def scroll_html(overflow=True, horizontal=False, rtl=False):
    content = (
        "<ul>"
        + "".join(
            "<li>Report activity " + str(i + 1) + "</li>"
            for i in range(24 if overflow else 2)
        )
        + '</ul><a href="#activity-details">View activity details</a>'
    )
    horizontal_bar = (
        '<div data-slot="scroll-area-scrollbar" data-orientation="horizontal" aria-hidden="true" style="--scroll-area-thumb-width:100px"><div data-slot="scroll-area-thumb"></div></div>'
        if horizontal
        else ""
    )
    vertical_bar = (
        '<div data-slot="scroll-area-scrollbar" data-orientation="vertical" aria-hidden="true" style="--scroll-area-thumb-height:80px"><div data-slot="scroll-area-thumb"></div></div>'
        if overflow
        else ""
    )
    attributes = (
        ' data-has-overflow-y="" data-overflow-y-end=""' if overflow else ""
    ) + (' data-has-overflow-x=""' if horizontal else "")
    return (
        '<section aria-labelledby="activity-heading"><h2 id="activity-heading">Report activity</h2><p>Scroll for all activity; the final details link remains native.</p><div data-slot="scroll-area" role="presentation"'
        + attributes
        + (' dir="rtl"' if rtl else "")
        + '><div data-slot="scroll-area-viewport"'
        + attributes
        + ' tabindex="'
        + ("0" if overflow or horizontal else "-1")
        + '" style="overflow:'
        + ("scroll" if overflow or horizontal else "auto")
        + '"><div data-part="scroll-area-content"'
        + (' style="inline-size:640px"' if horizontal else "")
        + ">"
        + content
        + "</div>"
        + horizontal_bar
        + "</div>"
        + vertical_bar
        + '</div></section><section id="activity-details"><h2>Activity details</h2></section>'
    )


author(
    "scroll-area",
    parts={
        "root": part(
            "ScrollArea",
            '[data-slot="scroll-area"]',
            "Presentational source Root; constrained by chosen height, not a fake adjustable value.",
        ),
        "viewport": part(
            "ScrollArea",
            '[data-slot="scroll-area-viewport"]',
            "Actual private viewport, tabindex follows measured overflow; Root props are not forwarded here.",
        ),
        "scrollbar": part(
            "ScrollBar",
            '[data-slot="scroll-area-scrollbar"]',
            "Actual aria-hidden draggable source scrollbar; orientation vertical or horizontal.",
        ),
        "thumb": part(
            "ScrollBar",
            '[data-slot="scroll-area-thumb"]',
            "Actual private Thumb, dimensions/translation remain source-measured.",
        ),
        "content": part(
            "ScrollArea",
            '[data-part="scroll-area-content"]',
            "Chosen content padding/flow, not an exported Viewport API.",
            "caller children",
        ),
    },
    css="""[data-slot="scroll-area"]{box-sizing:border-box;position:relative;min-inline-size:0;max-inline-size:100%;block-size:var(--ui-scroll-area-height);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-scroll-area-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="scroll-area-viewport"]{box-sizing:border-box;inline-size:100%;block-size:100%;border-radius:inherit;outline:none;}
[data-slot="scroll-area-viewport"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-part="scroll-area-content"]{box-sizing:border-box;padding:var(--ui-scroll-area-inset);min-inline-size:0;}
[data-part="scroll-area-content"] ul{margin:0;padding-inline-start:20px;}
[data-slot="scroll-area-scrollbar"]{box-sizing:border-box;display:flex;touch-action:none;user-select:none;padding:1px;}
[data-slot="scroll-area-scrollbar"][data-orientation="vertical"]{inline-size:var(--ui-scroll-area-bar-width);}
[data-slot="scroll-area-scrollbar"][data-orientation="horizontal"]{block-size:var(--ui-scroll-area-bar-width);flex-direction:column;}
[data-slot="scroll-area-thumb"]{position:relative;flex:1;border-radius:9999px;background:var(--ui-color-border);}
[data-slot="scroll-area-scrollbar"][data-orientation="vertical"]>[data-slot="scroll-area-thumb"]{block-size:var(--scroll-area-thumb-height);min-block-size:var(--ui-scroll-area-thumb-minimum);}
[data-slot="scroll-area-scrollbar"][data-orientation="horizontal"]>[data-slot="scroll-area-thumb"]{inline-size:var(--scroll-area-thumb-width);min-inline-size:var(--ui-scroll-area-thumb-minimum);}
""",
    stories=[
        story("overflow", scroll_html()),
        story("fits-without-scroll", scroll_html(False)),
        story("both-axes", scroll_html(True, True)),
        story("rtl", scroll_html(True, False, True)),
        story(
            "viewport-focus",
            scroll_html(),
            steps=[{"action": "focus", "part": "viewport", "keyboard": True}],
        ),
    ],
    default=scroll_html(),
    runtime={
        "--scroll-area-thumb-height": {
            "source": "BaseUI Scrollbar inline measured thumbSize.height",
            "purpose": "Actual vertical thumb length; viewport/content measurements remain source-owned.",
        },
        "--scroll-area-thumb-width": {
            "source": "BaseUI Scrollbar inline measured thumbSize.width",
            "purpose": "Actual horizontal thumb length; no fixed native specimen length becomes behavior.",
        },
    },
    layout="The selected native scroll specimen supplies288px extent,8px corner,16px content inset and6px rounded thumb thickness. Width remains fluid. Source Scrollbar padding1px makes an8px total bar; actual primitive absolute placement, overflow, proportional thumb length/translation and Corner remain authoritative. Content padding is caller-owned because the wrapper exports no Viewport; Root props do not become Viewport callbacks or labels. The outer section supplies a real heading; Root stays presentational. Viewport becomes a native tab destination only when overflowing. Horizontal ScrollBar is explicitly added in caller children, which this wrapper places inside its Viewport; the wrapper vertical bar remains a Root sibling of that Viewport. Horizontal scrollbar uses column flex flow so flex-1 fills its thickness rather than overriding source-measured thumb width. Focus outline and native links remain meaningful without a draggable visual scrollbar; all text/list content is retained. No fake ARIA scrollbar or Root value/onValueChange is invented. Static thumb dimensions are finite illustrative runtime measurements, not copied node identities.",
    variants={
        "orientation": {
            "prop": "ScrollBar.orientation",
            "values": ["vertical", "horizontal"],
        },
        "overflow": {
            "source": "actual viewport/content geometry",
            "states": ["fits", "vertical", "both-axes"],
        },
    },
    measurements=[
        {
            "sourceNodeId": "2068:331",
            "observed": "288px constrained height,8px corner,16px inset;2072:253 thumb6px thickness.",
            "decision": "Fluid width, source-driven scrollbar length; native viewport keyboard keeps content accessible.",
        }
    ],
)

add_tokens(
    "input-otp",
    {
        "slotSize": dim(
            observed("input-otp", "2161:1826", "width"),
            "Native36px square connected slot.",
        ),
        "radius": dim(
            observed("input-otp", "2161:1826", "cornerRadius.0"),
            "Native10px external group corners.",
        ),
        "gap": dim(8, "Native group/separator gap."),
        "separatorWidth": dim(
            24, "Native six-slot256px specimen minus216px slots and16px gaps."
        ),
        "caretWidth": dim(
            1, "Chosen fine fake caret; actual input selection remains authoritative."
        ),
        "caretHeight": dim(
            16, "Chosen centered fake caret extent within native36px slots."
        ),
    },
)


def otp_html(value="", disabled=False, invalid=False, active=False, rtl=False):
    slots = ""
    for start in [0, 3]:
        if start:
            slots += '<div data-slot="input-otp-separator" role="separator" aria-hidden="true"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 12h12" stroke="currentColor"/></svg></div>'
        slots += '<div data-slot="input-otp-group" aria-hidden="true">'
        for i in range(start, start + 3):
            focused = active and i == min(len(value), 5)
            slots += (
                '<div data-slot="input-otp-slot" data-active="'
                + str(focused).lower()
                + '">'
                + (value[i] if i < len(value) else "")
                + (
                    '<div class="cn-input-otp-caret"><div class="cn-input-otp-caret-line"></div></div>'
                    if focused and i >= len(value)
                    else ""
                )
                + "</div>"
            )
        slots += "</div>"
    return (
        '<label for="verification-code">Verification code</label><p id="verification-help">Enter the six digit code.</p><div class="cn-input-otp" data-input-otp-container="true"'
        + (' dir="rtl"' if rtl else "")
        + ">"
        + slots
        + '<input data-slot="input-otp" class="cn-input-otp-input" id="verification-code" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="6" pattern="^\\d+$" value="'
        + value
        + '" aria-describedby="verification-help'
        + (" verification-error" if invalid else "")
        + '"'
        + (" disabled" if disabled else "")
        + (' aria-invalid="true"' if invalid else "")
        + "/></div>"
        + (
            '<p id="verification-error">The code expired. Request a new code.</p>'
            if invalid
            else ""
        )
    )


author(
    "input-otp",
    parts={
        "container": part(
            "InputOTP",
            ".cn-input-otp",
            "Actual OTPInput containerClassName receives source cn-input-otp class; not six real inputs.",
        ),
        "input": part(
            "InputOTP",
            'input[data-slot="input-otp"]',
            "Single actual native input owns value, name, focus, paste and completion.",
        ),
        "group": part(
            "InputOTPGroup",
            '[data-slot="input-otp-group"]',
            "Decorative connected slots; group is aria-hidden in this usage.",
        ),
        "slot": part(
            "InputOTPSlot",
            '[data-slot="input-otp-slot"]',
            "Actual context slot char/isActive, no per-slot textbox role.",
        ),
        "separator": part(
            "InputOTPSeparator",
            '[data-slot="input-otp-separator"]',
            "Actual source separator; caller aria-hidden because visual grouping is redundant.",
        ),
        "caret": part(
            "InputOTPSlot",
            ".cn-input-otp-caret",
            "Actual private optional fake caret wrapper.",
        ),
        "caret-line": part(
            "InputOTPSlot",
            ".cn-input-otp-caret-line",
            "Actual private optional fake caret line.",
        ),
    },
    css=""".cn-input-otp{position:relative;display:flex;align-items:center;gap:var(--ui-input-otp-gap);inline-size:fit-content;max-inline-size:100%;font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);color:var(--ui-color-foreground);direction:ltr;}
.cn-input-otp:has(input:disabled){opacity:0.5;}
input[data-slot="input-otp"]{position:absolute;inset:0;inline-size:100%;block-size:100%;border:0;background:transparent;color:transparent;caret-color:transparent;outline:none;}
input[data-slot="input-otp"]:disabled{cursor:not-allowed;}
[data-slot="input-otp-group"]{display:flex;align-items:center;}
[data-slot="input-otp-slot"]{box-sizing:border-box;position:relative;display:flex;align-items:center;justify-content:center;inline-size:var(--ui-input-otp-slot-size);block-size:var(--ui-input-otp-slot-size);border:var(--ui-border-width) solid var(--ui-color-border);background:var(--ui-color-background);font-variant-numeric:tabular-nums;}
[data-slot="input-otp-slot"]:not(:first-child){border-inline-start:0;}
[data-slot="input-otp-slot"]:first-child{border-start-start-radius:var(--ui-input-otp-radius);border-end-start-radius:var(--ui-input-otp-radius);}
[data-slot="input-otp-slot"]:last-child{border-start-end-radius:var(--ui-input-otp-radius);border-end-end-radius:var(--ui-input-otp-radius);}
[data-slot="input-otp-slot"][data-active="true"]{z-index:1;outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
.cn-input-otp:has(input[aria-invalid="true"]) [data-slot="input-otp-slot"]{border-color:var(--ui-color-destructive);}
[data-slot="input-otp-separator"]{display:flex;align-items:center;justify-content:center;inline-size:var(--ui-input-otp-separator-width);flex:none;}
[data-slot="input-otp-separator"] svg{inline-size:16px;block-size:16px;}
.cn-input-otp-caret{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none;}
.cn-input-otp-caret-line{inline-size:var(--ui-input-otp-caret-width);block-size:var(--ui-input-otp-caret-height);background:var(--ui-color-foreground);}
""",
    stories=[
        story("empty", otp_html()),
        story("partial-active", otp_html("12", active=True)),
        story("complete", otp_html("123456")),
        story("disabled", otp_html("123456", True)),
        story("expired-error", otp_html("123456", invalid=True)),
        story("rtl-host", otp_html("12", rtl=True)),
        story(
            "native-focus",
            otp_html(active=True),
            steps=[{"action": "focus", "part": "input", "keyboard": True}],
        ),
    ],
    default=otp_html(),
    layout="The native connected six-slot specimen supplies36px square slots,10px external group corners,1px joined borders and8px group gaps; separator24px makes the three-plus-three composition256px wide. Value text is a single real input-otp input, with decorative groups aria-hidden and redundant separator hidden. The source library owns its input overlay, selection/paste/caret logic; CSS keeps transparent native input above the visual slots without replacing it with six inputs. LTR code order is an explicit reference choice inside RTL hosts. Digit-only pattern, maxLength6, pasteTransformer stripping spaces/hyphens, one-time-code completion and help/error wording are caller choices. Target sets documented pushPasswordManagerStrategy=none to avoid width expansion for this fixed six-slot recipe; no claim about external password manager support. The source optional caret uses a static visible line in this no-motion reference, rather than inventing focus state or animation from Figma. Disabled opacity and real native disabled/cursor behavior remain source-specific. Readable error text accompanies invalid slot borders; native label/help/error relationships remain on the one input.",
    variants={
        "codePolicy": {
            "callerProps": [
                "maxLength",
                "pattern",
                "pasteTransformer",
                "pushPasswordManagerStrategy",
            ]
        },
        "active": {
            "source": "InputOTPContext.slots[index].isActive",
            "attribute": "data-active",
        },
        "disabled": {"prop": "disabled"},
        "invalid": {"nativeAttribute": "aria-invalid"},
    },
    measurements=[
        {
            "sourceNodeId": "2161:1826",
            "observed": "36×36 slot,10px external corner;2161:1847 composition256×36,8px gaps.",
            "decision": "Three-plus-three groups, fixed LTR code, native input overlay; runtime password-manager width strategy explicitlynone.",
        }
    ],
)

add_tokens(
    "carousel",
    {
        "gap": dim(16, "Native slide gutter, matching source pl-4/-ml-4 utilities."),
        "slideHeight": dim(
            165,
            "Native selected horizontal carousel example height; caller content has a chosen minimum.",
        ),
        "controlSize": dim(28, "Native rounded small icon navigation28px."),
        "controlInset": dim(
            40,
            "Chosen internal reserved control lane to contain arrows at320px; avoids source external48px offset.",
        ),
        "radius": dim(
            12,
            "Chosen slide Card corner; native carousel composes several Card families.",
        ),
        "verticalHeight": dim(
            240,
            "Chosen constrained vertical viewport extent; axis depends actual Embla options.",
        ),
    },
)


def carousel_html(vertical=False, rtl=False, last=False):
    button = (
        lambda slot, label, disabled: '<button type="button" data-slot="'
        + slot
        + '" class="cn-button cn-button-variant-outline cn-button-size-icon-sm"'
        + (" disabled" if disabled else "")
        + '><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 7l-5 5 5 5" fill="none" stroke="currentColor"/></svg><span class="sr-only">'
        + label
        + "</span></button>"
    )
    return (
        '<div data-slot="carousel" role="region" aria-roledescription="carousel" aria-label="Report previews" data-orientation="'
        + ("vertical" if vertical else "horizontal")
        + '" dir="'
        + ("rtl" if rtl else "ltr")
        + '"><div data-slot="carousel-content"><div>'
        + "".join(
            '<div data-slot="carousel-item" role="group" aria-roledescription="slide" aria-label="'
            + str(i + 1)
            + ' of 3"><article data-part="carousel-slide"><h3>'
            + title
            + " report preview</h3><p>"
            + title
            + " information</p></article></div>"
            for i, title in enumerate(["Summary", "Revenue", "Costs"])
        )
        + "</div></div>"
        + button("carousel-previous", "Previous slide", not last)
        + button("carousel-next", "Next slide", last).replace(
            "M14 7l-5 5 5 5", "M10 7l5 5-5 5"
        )
        + '</div><p data-part="carousel-status" role="status">Slide '
        + ("3" if last else "1")
        + " of 3</p>"
    )


author(
    "carousel",
    parts={
        "root": part(
            "Carousel",
            '[data-slot="carousel"]',
            "Named source region; orientation data attribute is an explicit caller visual binding.",
        ),
        "viewport": part(
            "CarouselContent",
            '[data-slot="carousel-content"]',
            "Actual overflow viewport receives carouselRef; className belongs inner track.",
        ),
        "track": part(
            "CarouselContent",
            '[data-slot="carousel-content"]>div',
            "Actual private Embla flex track; primitive inline transform remains authoritative.",
        ),
        "item": part(
            "CarouselItem",
            '[data-slot="carousel-item"]',
            "Actual slide group/roledescription; caller provides position/content labels.",
        ),
        "slide": part(
            "CarouselItem",
            '[data-part="carousel-slide"]',
            "Chosen content Card-like surface, intrinsic text and min extent.",
            "caller children",
        ),
        "previous": part(
            "CarouselPrevious",
            '[data-slot="carousel-previous"]',
            "Actual Button delegation, disabled at nonlooping previous boundary.",
        ),
        "next": part(
            "CarouselNext",
            '[data-slot="carousel-next"]',
            "Actual Button delegation, disabled at nonlooping next boundary.",
        ),
        "status": part(
            "Carousel",
            '[data-part="carousel-status"]',
            "External caller status from actual setApi select/reInit subscription.",
            "caller composition",
        ),
    },
    css="""@import url("../button/layout.css");
[data-slot="carousel"]{box-sizing:border-box;position:relative;min-inline-size:0;max-inline-size:100%;padding-inline:var(--ui-carousel-control-inset);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);color:var(--ui-color-foreground);}
[data-slot="carousel-content"]{overflow:hidden;}
[data-slot="carousel-content"]>div{display:flex;touch-action:pan-y pinch-zoom;margin-inline-start:calc(-1*var(--ui-carousel-gap));}
[data-slot="carousel-item"]{box-sizing:border-box;min-inline-size:0;flex:0 0 100%;padding-inline-start:var(--ui-carousel-gap);}
[data-part="carousel-slide"]{box-sizing:border-box;display:grid;align-content:center;gap:var(--ui-control-label-gap);min-block-size:var(--ui-carousel-slide-height);padding:var(--ui-carousel-gap);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-carousel-radius);background:var(--ui-color-background);}
[data-part="carousel-slide"] h3,[data-part="carousel-slide"] p{margin:0;}
[data-slot="carousel-previous"],[data-slot="carousel-next"]{position:absolute;top:50%;translate:0 -50%;inline-size:var(--ui-carousel-control-size);min-block-size:var(--ui-carousel-control-size);block-size:var(--ui-carousel-control-size);padding:0;border-radius:9999px;touch-action:manipulation;}
[data-slot="carousel-previous"]{inset-inline-start:0;}
[data-slot="carousel-next"]{inset-inline-end:0;}
[data-slot="carousel-next"] svg{rotate:0deg;}
[data-slot="carousel"][dir="rtl"] [data-slot="carousel-previous"] svg{rotate:180deg;}
[data-slot="carousel"][dir="rtl"] [data-slot="carousel-next"] svg{rotate:180deg;}
[data-slot="carousel"][data-orientation="vertical"]{padding-inline:0;padding-block:var(--ui-carousel-control-inset);}
[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-content"]{block-size:var(--ui-carousel-vertical-height);}
[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-content"]>div{flex-direction:column;block-size:100%;margin-inline-start:0;margin-block-start:calc(-1*var(--ui-carousel-gap));touch-action:pan-x pinch-zoom;}
[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-item"]{padding-inline-start:0;padding-block-start:var(--ui-carousel-gap);}
[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-previous"],[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-next"]{inset-inline-start:50%;inset-inline-end:auto;translate:-50% 0;}
[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-previous"]{top:0;}
[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-next"]{top:auto;bottom:0;}
[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-previous"] svg{rotate:90deg;}
[data-slot="carousel"][data-orientation="vertical"] [data-slot="carousel-next"] svg{rotate:90deg;}
[data-part="carousel-status"]{color:var(--ui-color-muted-foreground);font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
.sr-only{position:absolute;inline-size:1px;block-size:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0;}
""",
    stories=[
        story("horizontal", carousel_html()),
        story("last-boundary", carousel_html(last=True)),
        story("vertical", carousel_html(True)),
        story("rtl", carousel_html(rtl=True)),
        story(
            "native-next-focus",
            carousel_html(),
            steps=[{"action": "focus", "part": "next", "keyboard": True}],
        ),
    ],
    default=carousel_html(),
    layout="Actual source viewport/inner-track/slide identity remains distinct; Embla owns track transform and snap positions. Source16px slide gutters map to native selected horizontal specimen165px height and28px full-round controls. Reference chooses one complete slide per snap; native multi-card samples remain evidence, not forced runtime widths. Controls are placed in reserved40px internal lanes so320px views retain both navigation controls; this explicitly differs from source external48px offsets. Vertical reference uses240px constrained viewport and top/bottom control lanes; orientation is forwarded to Embla axis, while caller data-orientation binds visual CSS because wrapper emits no orientation attribute. Actual source capture still intercepts Left/Right in both orientations, not Up/Down, and does not exclude editable descendants; chosen slides contain no editable controls. RTL passes Embla opts.direction and HTML dir; Left still invokes scrollPrev and Right scrollNext per pinned wrapper, rather than invented physical-key reversal. Button source default outline/icon-sm is retained with native28px circle override. External status is caller setApi select/reInit state, not an upstream onIndexChange API. No autoplay, fake slide tabindex, automatic focus movement or undocumented pause behavior.",
    variants={
        "orientation": {
            "prop": "orientation",
            "callerAttribute": "data-orientation",
            "values": ["horizontal", "vertical"],
        },
        "direction": {"props": ["dir", "opts.direction"], "values": ["ltr", "rtl"]},
        "boundary": {
            "source": "Embla canScrollPrev/canScrollNext",
            "nativeAttribute": "disabled",
        },
    },
    measurements=[
        {
            "sourceNodeId": "1936:599",
            "observed": "165px example height;1936:600 rounded28px Button; native slide inset16px.",
            "decision": "Fluid single-snap slide, reserved40px internal control lane instead of source external offsets; chosen vertical240px.",
        }
    ],
)
