"""Source Menu/ContextMenu/Menubar identity, native sizes and complete item fixtures."""

from semantic_author import *

add_tokens(
    "menu",
    {
        "radius": dim(
            10, "Native Dropdown/Menubar popup corner; ContextMenu overrides8px."
        ),
        "inset": dim(4, "Native padded menu specimen inset."),
        "itemHeight": dim(
            28, "Native standard item row; content may grow instead of clipping."
        ),
        "itemInset": dim(8, "Chosen readable inline inset within native28px row."),
        "gap": dim(8, "Chosen icon/text/shortcut gap matching menu content rhythm."),
        "indicatorLane": dim(
            24, "Chosen check/radio lane; text is aligned with inset labels."
        ),
        "minimumWidth": dim(
            128, "Native small menu minimum; longer command text grows fluidly."
        ),
        "maximumWidth": dim(
            320,
            "Chosen readable popup maximum constrained further by source available width.",
        ),
        "iconSize": dim(16, "Native menu glyph role."),
        "separatorGap": dim(4, "Native padded separator rhythm."),
        "shadowColor": token(
            "color",
            {"colorSpace": "srgb", "components": [0, 0, 0], "alpha": 0.1},
            "Chosen supplementary popup elevation color; offset/blur remain explicit leading CSS reference choices.",
        ),
    },
)

COMMON = """.cn-menu-target{box-sizing:border-box;min-inline-size:var(--ui-menu-minimum-width);inline-size:max-content;max-inline-size:min(var(--ui-menu-maximum-width),var(--available-width));max-block-size:var(--available-height);overflow-x:hidden;overflow-y:auto;padding:var(--ui-menu-inset);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--menu-corner,var(--ui-menu-radius));background:var(--ui-color-background);color:var(--ui-color-foreground);box-shadow:0 4px 12px var(--ui-menu-shadow-color);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);outline:none;}
.cn-menu-target [role="menuitem"],.cn-menu-target [role="menuitemcheckbox"],.cn-menu-target [role="menuitemradio"]{box-sizing:border-box;position:relative;display:flex;align-items:center;gap:var(--ui-menu-gap);min-block-size:var(--ui-menu-item-height);padding:4px var(--ui-menu-item-inset);border-radius:4px;outline:none;cursor:default;user-select:none;overflow-wrap:anywhere;}
.cn-menu-target [role="menuitem"][data-highlighted],.cn-menu-target [role="menuitemcheckbox"][data-highlighted],.cn-menu-target [role="menuitemradio"][data-highlighted]{background:var(--ui-color-muted);color:var(--ui-color-foreground);}
.cn-menu-target [aria-disabled="true"]{opacity:0.5;pointer-events:none;}
.cn-menu-target [data-variant="destructive"]{color:var(--ui-color-destructive);}
.cn-menu-target [role="menuitemcheckbox"],.cn-menu-target [role="menuitemradio"],.cn-menu-target [data-inset="true"]{padding-inline-start:var(--ui-menu-indicator-lane);}
.cn-menu-target [role="menuitemcheckbox"]>span:first-child,.cn-menu-target [role="menuitemradio"]>span:first-child{position:absolute;inset-inline-start:4px;display:flex;align-items:center;justify-content:center;inline-size:var(--ui-menu-icon-size);block-size:var(--ui-menu-icon-size);pointer-events:none;}
.cn-menu-target svg{inline-size:var(--ui-menu-icon-size);block-size:var(--ui-menu-icon-size);flex:none;pointer-events:none;}
.cn-menu-target [aria-haspopup="menu"]>svg:last-child{margin-inline-start:auto;}
.cn-menu-target:dir(rtl) [aria-haspopup="menu"]>svg:last-child{rotate:180deg;}
.cn-menu-target [role="separator"]{block-size:var(--ui-border-width);margin:var(--ui-menu-separator-gap) calc(-1*var(--ui-menu-inset));background:var(--ui-color-border);}
.cn-menu-target [data-menu-label]{padding:4px var(--ui-menu-item-inset);font-weight:var(--ui-font-weight-medium);}
.cn-menu-target [data-menu-shortcut]{margin-inline-start:auto;color:var(--ui-color-muted-foreground);font-size:12px;line-height:16px;}
[data-slot="dropdown-menu-trigger"]{box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;min-block-size:32px;padding:0 12px;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-menu-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);font-weight:var(--ui-font-weight-medium);}
[data-slot="dropdown-menu-trigger"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
"""
# :dir is actual browser semantics. Canonical fixtures include both directions;
# static gate's selector model must not substitute a source coordinate for direction.
COMMON = COMMON.replace(".cn-menu-target:dir(rtl)", '.cn-menu-target[dir="rtl"]')


def icon():
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 6 6 6-6 6" fill="none" stroke="currentColor"/></svg>'


def fixture(
    slug,
    checked=False,
    selected="compact",
    submenu=False,
    variant=False,
    rtl=False,
    closed=False,
    highlighted=False,
    inset=False,
):
    prefix = {
        "dropdown-menu": "DropdownMenu",
        "context-menu": "ContextMenu",
        "menubar": "Menubar",
    }[slug]
    slot = slug
    trigger = (
        '<section data-slot="context-menu-trigger" aria-label="Report preview"><h2>Report preview</h2><p>Right click for context actions; the visible Report actions button provides a keyboard equivalent.</p></section>'
        if slug == "context-menu"
        else '<button data-slot="'
        + slot
        + '-trigger" type="button" id="'
        + slug
        + '-trigger"'
        + (' role="menuitem"' if slug == "menubar" else "")
        + ' aria-haspopup="menu" aria-expanded="'
        + str(not closed).lower()
        + '"'
        + (' aria-controls="' + slug + '-popup"' if not closed else "")
        + ">"
        + ("File" if slug == "menubar" else "Report actions")
        + "</button>"
    )
    if slug == "menubar" and not closed:
        trigger = trigger.replace(
            'aria-expanded="true"', 'aria-expanded="true" data-popup-open=""'
        )
    if slug == "menubar":
        trigger = (
            '<div data-slot="menubar" role="menubar" aria-label="Report application">'
            + trigger
            + '<button data-slot="menubar-trigger" type="button" role="menuitem" aria-haspopup="menu" aria-expanded="false">Edit</button></div>'
        )
    if slug == "context-menu":
        trigger += '<button type="button" data-part="context-actions" data-slot="dropdown-menu-trigger" aria-haspopup="menu" aria-expanded="false">Report actions</button>'
    if closed:
        return trigger
    indicator = (
        lambda name, isChecked=None: "<span"
        + (
            ' data-slot="' + slot + "-" + name + '-item-indicator"'
            if slug == "dropdown-menu"
            else ' class="cn-'
            + slot
            + "-"
            + ("item" if slug == "context-menu" else name + "-item")
            + '-indicator"'
        )
        + ">"
        + (
            '<span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4 10-10" fill="none" stroke="currentColor"/></svg></span>'
            if (checked if name == "checkbox" else isChecked)
            else ""
        )
        + "</span>"
    )
    popup = (
        '<div class="cn-menu-target cn-'
        + slot
        + '-content" data-slot="'
        + slot
        + '-content" role="menu" id="'
        + slug
        + '-popup" aria-label="Report actions" dir="'
        + ("rtl" if rtl else "ltr")
        + '" style="--available-width:320px;--available-height:500px"><div data-slot="'
        + slot
        + '-group" role="group" aria-labelledby="'
        + slug
        + '-label"><div data-slot="'
        + slot
        + '-label" id="'
        + slug
        + '-label"'
        + (' data-inset="true"' if inset else "")
        + ' data-menu-label>Report</div><div data-slot="'
        + slot
        + '-item" role="menuitem" tabindex="0"'
        + (
            ' data-highlighted=""'
            if highlighted is True or highlighted == "item"
            else ""
        )
        + '>Save report<span data-slot="'
        + slot
        + '-shortcut" data-menu-shortcut aria-hidden="true">⌘S</span></div><div data-slot="'
        + slot
        + '-item" role="menuitem" tabindex="-1" aria-disabled="true">Unavailable command</div><div data-slot="'
        + slot
        + '-item" role="menuitem" tabindex="-1" data-variant="'
        + ("destructive" if variant else "default")
        + '">Delete report</div></div><div data-slot="'
        + slot
        + '-separator" role="separator"></div><div data-slot="'
        + slot
        + '-checkbox-item" role="menuitemcheckbox" tabindex="-1" aria-checked="'
        + str(checked).lower()
        + '"'
        + (' data-highlighted=""' if highlighted == "checkbox" else "")
        + ">"
        + indicator("checkbox")
        + 'Show grid</div><div data-slot="'
        + slot
        + '-radio-group" role="group" aria-label="Report view">'
        + "".join(
            '<div data-slot="'
            + slot
            + '-radio-item" role="menuitemradio" tabindex="-1" aria-checked="'
            + str(v == selected).lower()
            + '"'
            + (
                ' data-highlighted=""'
                if highlighted == "radio" and v == selected
                else ""
            )
            + ">"
            + indicator("radio", v == selected)
            + v.capitalize()
            + "</div>"
            for v in ["compact", "comfortable"]
        )
        + '</div><div data-slot="'
        + slot
        + '-sub-trigger" role="menuitem" tabindex="-1" aria-haspopup="menu" aria-expanded="'
        + str(submenu).lower()
        + '"'
        + (' aria-controls="' + slug + '-sub-popup"' if submenu else "")
        + ">Export formats"
        + icon()
        + "</div></div>"
    )
    sub = (
        '<div class="cn-menu-target" data-slot="'
        + slot
        + '-sub-content" id="'
        + slug
        + '-sub-popup" role="menu" aria-label="Export formats" dir="'
        + ("rtl" if rtl else "ltr")
        + '" style="--available-width:320px;--available-height:500px"><div data-slot="'
        + slot
        + '-item" role="menuitem" tabindex="0">PDF export</div></div>'
        if submenu
        else ""
    )
    return trigger + popup + sub


for slug in ["dropdown-menu", "context-menu", "menubar"]:
    prefix = {
        "dropdown-menu": "DropdownMenu",
        "context-menu": "ContextMenu",
        "menubar": "Menubar",
    }[slug]
    root = prefix + "Menu" if slug == "menubar" else prefix
    parts = {
        "root": {
            "kind": "controller",
            "declaration": root,
            "source": "Actual context-only Root; data-slot prop does not create a DOM element.",
            "description": "Controlled/uncontrolled menu ownership and cancellable requests; not a CSS root.",
        },
        "portal": {
            "kind": "controller",
            "declaration": prefix + "Portal",
            "source": "Actual Portal container ownership; not a stable styled source element.",
            "description": "Portal mounting context; positioner and popup remain source-owned.",
        },
    }
    for name, suffix, decl in [
        ("trigger", "trigger", "Trigger"),
        ("popup", "content", "Content"),
        ("group", "group", "Group"),
        ("label", "label", "Label"),
        ("item", "item", "Item"),
        ("checkbox", "checkbox-item", "CheckboxItem"),
        ("radio-group", "radio-group", "RadioGroup"),
        ("radio", "radio-item", "RadioItem"),
        ("separator", "separator", "Separator"),
        ("shortcut", "shortcut", "Shortcut"),
        ("submenu-trigger", "sub-trigger", "SubTrigger"),
        ("submenu-popup", "sub-content", "SubContent"),
    ]:
        parts[name] = {
            "kind": "element",
            "declaration": prefix + decl,
            "selector": '[data-slot="' + slug + "-" + suffix + '"]',
            "ownership": "actual source wrapper",
            "description": name.replace("-", " ").capitalize()
            + " uses actual source slot; caller label/shortcut helper attributes only style these same actual elements.",
        }
    if slug == "menubar":
        parts["bar"] = {
            "kind": "element",
            "declaration": "Menubar",
            "selector": '[data-slot="menubar"]',
            "ownership": "actual source wrapper",
            "description": "Real native Menubar composite with separate menu owners.",
        }
    if slug == "context-menu":
        parts["keyboard-actions"] = {
            "kind": "element",
            "declaration": "ContextMenuTrigger",
            "selector": '[data-part="context-actions"]',
            "ownership": "caller composition using DropdownMenu",
            "description": "Visible keyboard equivalent; its actual target is the separate DropdownMenu contract, not a fabricated ContextMenuTrigger keyboard feature.",
        }
    indicator_selector = (
        '[data-slot="dropdown-menu-checkbox-item-indicator"], [data-slot="dropdown-menu-radio-item-indicator"]'
        if slug == "dropdown-menu"
        else (
            ".cn-" + slug + "-item-indicator"
            if slug == "context-menu"
            else ".cn-menubar-checkbox-item-indicator"
        )
    )
    # Separate base selectors avoid union identities and retain the actual private wrapper differences.
    for name, decl, selector in [
        (
            "checkbox-indicator",
            "CheckboxItem",
            (
                '[data-slot="dropdown-menu-checkbox-item-indicator"]'
                if slug == "dropdown-menu"
                else (
                    '[data-slot="context-menu-checkbox-item"]>.cn-context-menu-item-indicator'
                    if slug == "context-menu"
                    else ".cn-menubar-checkbox-item-indicator"
                )
            ),
        ),
        (
            "radio-indicator",
            "RadioItem",
            (
                '[data-slot="dropdown-menu-radio-item-indicator"]'
                if slug == "dropdown-menu"
                else (
                    '[data-slot="context-menu-radio-item"]>.cn-context-menu-item-indicator'
                    if slug == "context-menu"
                    else ".cn-menubar-radio-item-indicator"
                )
            ),
        ),
    ]:
        parts[name] = {
            "kind": "element",
            "declaration": prefix + decl,
            "selector": selector,
            "ownership": "private source child",
            "description": "Actual non-exported indicator wrapper; checked glyph is primitive-owned.",
        }
    css = (
        COMMON
        if slug == "dropdown-menu"
        else '@import url("../dropdown-menu/layout.css");\n'
    )
    if slug == "context-menu":
        add_tokens(
            slug,
            {
                "radius": dim(
                    observed(slug, "2128:2309", "cornerRadius.0"),
                    "Native context popup8px corner.",
                )
            },
        )
        css += """[data-slot="context-menu-content"],[data-slot="context-menu-sub-content"]{--menu-corner:var(--ui-context-menu-radius);}
[data-slot="context-menu-trigger"]{box-sizing:border-box;min-block-size:120px;max-inline-size:100%;padding:16px;border:var(--ui-border-width) dashed var(--ui-color-border);border-radius:var(--ui-context-menu-radius);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;}
[data-part="context-actions"]{min-block-size:32px;max-inline-size:100%;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-context-menu-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);}
"""
    if slug == "menubar":
        add_tokens(
            slug,
            {
                "height": dim(
                    observed(slug, "2163:1692", "height"),
                    "Native32px bar including1px border and3px insets.",
                ),
                "radius": dim(
                    observed(slug, "2163:1692", "cornerRadius.0"),
                    "Native10px bar/popup corner.",
                ),
                "gap": dim(2, "Native bar trigger gap."),
                "inset": dim(3, "Native bar inset."),
            },
        )
        css += """[data-slot="menubar"]{box-sizing:border-box;display:flex;align-items:center;gap:var(--ui-menubar-gap);min-block-size:var(--ui-menubar-height);inline-size:fit-content;max-inline-size:100%;padding:var(--ui-menubar-inset);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-menubar-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;}
[data-slot="menubar-trigger"]{display:flex;align-items:center;justify-content:center;min-block-size:24px;padding:0 8px;border:0;border-radius:6px;background:transparent;color:inherit;font-family:inherit;font-weight:var(--ui-font-weight-medium);font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);outline:none;}
[data-slot="menubar-trigger"][data-popup-open],[data-slot="menubar-trigger"]:focus-visible{background:var(--ui-color-muted);}
"""
    stories = []
    for name, kwargs in [
        ("open", {}),
        ("closed", {"closed": True}),
        ("inset-label", {"inset": True}),
        ("highlighted", {"highlighted": "item"}),
        ("highlighted-checkbox", {"highlighted": "checkbox"}),
        ("highlighted-radio", {"highlighted": "radio"}),
        ("checked-comfortable", {"checked": True, "selected": "comfortable"}),
        ("submenu-open", {"submenu": True}),
        ("destructive", {"variant": True}),
        ("rtl-submenu", {"submenu": True, "rtl": True}),
    ]:
        stories.append(
            {
                "id": name,
                "name": name.replace("-", " ").capitalize(),
                "inputs": {"referenceState": name},
                "visualState": "default",
                "fixture": {"html": fixture(slug, **kwargs)},
                "steps": [],
                "expectation": "Source-native menu roles/selection/disabled/highlight relations; actual native keyboard and cancellation checks are separate. Shortcut is a visual hint, not an implemented command binding.",
            }
        )
    if slug == "dropdown-menu":
        stories.append(
            {
                "id": "trigger-keyboard-focus",
                "name": "Trigger keyboard focus",
                "inputs": {},
                "visualState": "focus-visible",
                "fixture": {"html": fixture(slug, closed=True)},
                "steps": [{"action": "focus", "part": "trigger", "keyboard": True}],
                "expectation": "Actual native trigger has visible keyboard focus.",
            }
        )
    if slug == "menubar":
        stories.append(
            {
                "id": "bar-trigger-keyboard-focus",
                "name": "Bar trigger keyboard focus",
                "inputs": {},
                "visualState": "focus-visible",
                "fixture": {"html": fixture(slug, closed=True)},
                "steps": [
                    {"action": "focus", "part": "trigger", "index": 0, "keyboard": True}
                ],
                "expectation": "Actual composite trigger keyboard focus receives highlighted surface.",
            }
        )
    author(
        slug,
        parts=parts,
        css=css,
        stories=stories,
        default=fixture(slug),
        runtime=(
            {
                "--available-width": {
                    "source": "BaseUI Menu.Positioner CSS geometry",
                    "purpose": "Current collision-constrained inline popup space.",
                },
                "--available-height": {
                    "source": "BaseUI Menu.Positioner CSS geometry",
                    "purpose": "Current collision-constrained popup block space.",
                },
                "--menu-corner": {
                    "source": "Reference ContextMenu popup override in its leading CSS",
                    "purpose": "Shared menu surface default10px can be explicitly overridden by native context8px corner.",
                },
            }
            if slug == "dropdown-menu"
            else {}
        ),
        layout="Menu Root/Sub/Portal are context controllers, not fabricated DOM anatomy. Popup, trigger, item roles, public variants and actual private indicator wrappers remain source-bound. Common surface/item rules are deliberately delegated to the shared source menu class cn-menu-target; independent ContextMenu8px and Dropdown/Menubar10px corners retain native measurements. Standard rows have a28px minimum,14/20 text and source-backed4px popup inset; content width is intrinsic with128px minimum/320px chosen maximum further constrained by actual Positioner available width/height. Native specimen widths are not forced on long localized commands. Source highlight/disabled/checked attributes style real states; destructive text is accompanied by an explicit Delete command name. Label/shortcut helper attributes are caller additions on actual slots, with shortcut hidden from accessible name and not an invented keyboard handler. Positioner owns collision, submenu placement and available space. Portals receive direction and theme explicitly in the target; no inherited main-only styling assumption. Checkbox and radio semantics remain genuine menuitems, and indicator ownership differs between Dropdown slots and private Context/Menubar classes. Source closing/focus/cancellation authority remains in existing SCXML/API; controls are not reduced to CSS transitions. Context trigger is a passive pointer region with a real visible DropdownMenu keyboard equivalent; no unsupported ShiftF10 claim. No menu/modal/tooltip ARIA is added beyond actual primitive semantics.",
        variants={
            "itemVariant": {"prop": "variant", "values": ["default", "destructive"]},
            "inset": {"prop": "inset", "attribute": "data-inset"},
            "highlighted": {
                "source": "BaseUI composite highlight",
                "attribute": "data-highlighted",
            },
            "checked": {
                "source": "actual CheckboxItem/RadioItem",
                "nativeAttribute": "aria-checked",
            },
        },
        measurements=[
            {
                "sourceNodeId": {
                    "dropdown-menu": "2145:2236",
                    "context-menu": "2128:2309",
                    "menubar": "2163:1697",
                }[slug],
                "observed": "Native popup corner10/8/10px,4px padded examples and28px menu rows; Menubar2163:1692 is32px high/3px inset/2px gap.",
                "decision": "Semantic source parts with fluid content/collision-constrained popup; independent pointer/keyboard equivalent for context usage.",
            }
        ],
    )
