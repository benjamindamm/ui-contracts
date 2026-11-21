"""Navigation disclosure, responsive Sidebar and source-driven Toast stack."""

from semantic_author import *
from semantic_toast import css as toast_css

selected = next(
    (set(a.split("=", 1)[1].split(",")) for a in sys.argv if a.startswith("--only=")),
    set(),
)
source_author, source_add_tokens = author, add_tokens


def author(slug, **kwargs):
    if not selected or slug in selected:
        source_author(slug, **kwargs)


def add_tokens(slug, definitions):
    if not selected or slug in selected:
        source_add_tokens(slug, definitions)


def part(decl, selector, description, ownership="actual source wrapper"):
    return {
        "kind": "element",
        "declaration": decl,
        "selector": selector,
        "description": description,
        "ownership": ownership,
    }


def controller(decl, description):
    return {
        "kind": "controller",
        "declaration": decl,
        "source": description,
        "description": description,
    }


def story(name, html, inputs=None, steps=None):
    return {
        "id": name,
        "name": name.replace("-", " ").capitalize(),
        "inputs": inputs or {},
        "visualState": "default",
        "fixture": {"html": html},
        "steps": steps or [],
        "expectation": "Source-native role/state ownership and semantic component geometry; actual focus, lifecycle and viewport interactions are separately browser checked.",
    }


ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor"/></svg>'
CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18" fill="none" stroke="currentColor"/></svg>'
PANEL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2" fill="none" stroke="currentColor"/><path d="M9 3v18" stroke="currentColor"/></svg>'
REPORT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h10l4 4v14H5zM9 11h6M9 15h6" fill="none" stroke="currentColor"/></svg>'
STATUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor"/><path d="m8 12 3 3 5-6" fill="none" stroke="currentColor"/></svg>'


add_tokens(
    "navigation-menu",
    {
        "triggerHeight": dim(
            observed("navigation-menu", "2112:7220", "height"), "Native36px trigger."
        ),
        "triggerRadius": dim(
            observed("navigation-menu", "2112:7220", "cornerRadius.0"),
            "Native10px trigger.",
        ),
        "itemRadius": dim(
            observed("navigation-menu", "2111:6526", "cornerRadius.0"),
            "Native8px link-card corner.",
        ),
        "itemBlockInset": dim(8, "Native8px link-card block inset."),
        "itemInlineInset": dim(16, "Native16px link-card inline inset."),
        "itemGap": dim(4, "Native4px title/description gap."),
        "itemWidth": dim(
            290,
            "Native link-card width becomes a preferred maximum, not a sample-instance fixed width.",
        ),
        "popupRadius": dim(
            12,
            "Explicit reference popup surface corner; the native content-card corner is separately8px.",
        ),
    },
)


def nav_html(open=True, rtl=False, disabled=False, indicator=False):
    trigger = (
        '<button data-slot="navigation-menu-trigger" id="nav-reports" type="button" aria-expanded="'
        + str(open).lower()
        + '"'
        + (' aria-controls="nav-popup"' if open else "")
        + (' aria-disabled="true"' if disabled else "")
        + ">Reports "
        + ICON.replace("<svg ", '<svg class="cn-navigation-menu-trigger-icon" ')
        + "</button>"
    )
    root = (
        '<nav data-slot="navigation-menu" aria-label="Report sections" dir="'
        + ("rtl" if rtl else "ltr")
        + '"><ul data-slot="navigation-menu-list"><li data-slot="navigation-menu-item">'
        + trigger
        + '</li><li data-slot="navigation-menu-item"><a data-slot="navigation-menu-link" href="#home" aria-current="page" data-active="">Home</a></li></ul></nav>'
    )
    popup = (
        '<div class="cn-navigation-menu-positioner" style="--positioner-width:298px;--positioner-height:136px;--popup-width:298px;--popup-height:136px;--available-width:320px;--transform-origin:top left"><nav class="cn-navigation-menu-popup" id="nav-popup"><div><div data-slot="navigation-menu-content">'
        + "".join(
            '<a data-slot="navigation-menu-link" href="#'
            + key
            + '"><span data-part="navigation-link-title">'
            + title
            + '</span><span data-part="navigation-link-description">'
            + description
            + "</span></a>"
            for key, title, description in [
                ("analytics", "Analytics report", "View visitor and revenue trends."),
                ("costs", "Costs report", "Review operating costs."),
            ]
        )
        + "</div></div></nav></div>"
        if open
        else ""
    )
    if indicator:
        root = root.replace(
            "</button>",
            '</button><span data-slot="navigation-menu-indicator" aria-hidden="true"><div class="cn-navigation-menu-indicator-arrow"></div></span>',
            1,
        )
    return (
        root
        + popup
        + '<section id="home"><h2>Home</h2></section><section id="analytics"><h2>Analytics report</h2></section><section id="costs"><h2>Costs report</h2></section>'
    )


nav_parts = {
    name: part(decl, selector, description, owner)
    for name, decl, selector, description, owner in [
        (
            "root",
            "NavigationMenu",
            '[data-slot="navigation-menu"]',
            "Actual named native nav, not a menu role.",
            "actual source wrapper",
        ),
        (
            "list",
            "NavigationMenuList",
            '[data-slot="navigation-menu-list"]',
            "Actual ul composite list.",
            "actual source wrapper",
        ),
        (
            "item",
            "NavigationMenuItem",
            '[data-slot="navigation-menu-item"]',
            "Actual li item context.",
            "actual source wrapper",
        ),
        (
            "trigger",
            "NavigationMenuTrigger",
            '[data-slot="navigation-menu-trigger"]',
            "Actual native disclosure button; aria-controls points to the private native nav Popup, not Content.",
            "actual source wrapper",
        ),
        (
            "trigger-icon",
            "NavigationMenuTrigger",
            ".cn-navigation-menu-trigger-icon",
            "Actual private decorative SVG.",
            "private source child",
        ),
        (
            "content",
            "NavigationMenuContent",
            '[data-slot="navigation-menu-content"]',
            "Actual selected content reparented into popup viewport.",
            "actual source wrapper",
        ),
        (
            "positioner",
            "NavigationMenuPositioner",
            ".cn-navigation-menu-positioner",
            "One built-in auto-appended source positioner; no second default instance.",
            "actual source wrapper",
        ),
        (
            "popup",
            "NavigationMenuPositioner",
            ".cn-navigation-menu-popup",
            "Actual private native nav popup, no exposed label prop.",
            "private source child",
        ),
        (
            "viewport",
            "NavigationMenuPositioner",
            ".cn-navigation-menu-popup>div",
            "Actual private viewport, not a fabricated export.",
            "private source child",
        ),
        (
            "link",
            "NavigationMenuLink",
            '[data-slot="navigation-menu-link"]',
            "Actual destination/current-page link, distinct from open item.",
            "actual source wrapper",
        ),
        (
            "link-title",
            "NavigationMenuLink",
            '[data-part="navigation-link-title"]',
            "Caller title content.",
            "caller children",
        ),
        (
            "link-description",
            "NavigationMenuLink",
            '[data-part="navigation-link-description"]',
            "Caller persistent description content.",
            "caller children",
        ),
        (
            "indicator",
            "NavigationMenuIndicator",
            '[data-slot="navigation-menu-indicator"]',
            "Actual optional primitive Icon, decorative.",
            "actual source wrapper",
        ),
        (
            "indicator-arrow",
            "NavigationMenuIndicator",
            ".cn-navigation-menu-indicator-arrow",
            "Actual private rotated square.",
            "private source child",
        ),
    ]
}
author(
    "navigation-menu",
    parts=nav_parts,
    css="""[data-slot="navigation-menu"]{position:relative;display:flex;align-items:center;justify-content:center;inline-size:fit-content;max-inline-size:100%;font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);color:var(--ui-color-foreground);}
[data-slot="navigation-menu-list"]{display:flex;flex-wrap:wrap;align-items:center;gap:4px;list-style:none;margin:0;padding:0;}
[data-slot="navigation-menu-item"]{position:relative;}
[data-slot="navigation-menu-trigger"],[data-slot="navigation-menu-list"] [data-slot="navigation-menu-link"]{box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;gap:4px;min-block-size:var(--ui-navigation-menu-trigger-height);padding:0 10px;border:0;border-radius:var(--ui-navigation-menu-trigger-radius);background:transparent;color:inherit;font:inherit;font-weight:var(--ui-font-weight-medium);text-decoration:none;outline:none;}
[data-slot="navigation-menu-trigger"][aria-expanded="true"],[data-slot="navigation-menu-link"][data-active]{background:var(--ui-color-muted);}
[data-slot="navigation-menu-trigger"][aria-disabled="true"]{opacity:0.5;pointer-events:none;}
[data-slot="navigation-menu-trigger"]:focus-visible,[data-slot="navigation-menu-link"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
.cn-navigation-menu-trigger-icon{inline-size:16px;block-size:16px;transition:rotate 150ms;}
[data-slot="navigation-menu-trigger"][aria-expanded="true"] .cn-navigation-menu-trigger-icon{rotate:180deg;}
.cn-navigation-menu-positioner{z-index:50;transition:top 350ms,left 350ms,right 350ms,bottom 350ms;inline-size:var(--positioner-width);block-size:var(--positioner-height);max-inline-size:var(--available-width);}
.cn-navigation-menu-popup{box-sizing:border-box;position:relative;inline-size:var(--popup-width);block-size:var(--popup-height);max-inline-size:var(--available-width);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-navigation-menu-popup-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);transform-origin:var(--transform-origin);overflow:hidden;transition:opacity 350ms,transform 350ms,width 350ms,height 350ms,scale 350ms,translate 350ms;}
.cn-navigation-menu-popup>div{position:relative;inline-size:100%;block-size:100%;overflow:hidden;}
[data-slot="navigation-menu-content"]{box-sizing:border-box;display:grid;gap:4px;inline-size:min(var(--ui-navigation-menu-item-width),var(--available-width));padding:4px;transition:opacity 350ms,transform 350ms,translate 350ms;}
[data-slot="navigation-menu-content"][data-starting-style],[data-slot="navigation-menu-content"][data-ending-style]{opacity:0;}
[data-slot="navigation-menu-content"] [data-slot="navigation-menu-link"]{box-sizing:border-box;display:grid;gap:var(--ui-navigation-menu-item-gap);min-inline-size:0;padding:var(--ui-navigation-menu-item-block-inset) var(--ui-navigation-menu-item-inline-inset);border-radius:var(--ui-navigation-menu-item-radius);color:var(--ui-color-foreground);text-decoration:none;font-weight:var(--ui-font-weight-medium);}
[data-slot="navigation-menu-content"] [data-slot="navigation-menu-link"]:hover{background:var(--ui-color-muted);}
[data-part="navigation-link-description"]{color:var(--ui-color-muted-foreground);}
[data-slot="navigation-menu-indicator"]{display:flex;align-items:flex-end;justify-content:center;block-size:6px;overflow:hidden;}
.cn-navigation-menu-indicator-arrow{position:relative;top:60%;inline-size:8px;block-size:8px;rotate:45deg;background:var(--ui-color-border);}
@media(prefers-reduced-motion:reduce){.cn-navigation-menu-trigger-icon,.cn-navigation-menu-positioner,.cn-navigation-menu-popup,[data-slot="navigation-menu-content"]{transition-duration:0.01ms;}}
""",
    stories=[
        story("open", nav_html()),
        story("closed", nav_html(False)),
        story(
            "opening-content",
            nav_html().replace(
                'data-slot="navigation-menu-content"',
                'data-slot="navigation-menu-content" data-starting-style=""',
            ),
        ),
        story(
            "closing-content",
            nav_html().replace(
                'data-slot="navigation-menu-content"',
                'data-slot="navigation-menu-content" data-ending-style=""',
            ),
        ),
        story("disabled", nav_html(False, disabled=True)),
        story("rtl", nav_html(rtl=True)),
        story("optional-indicator", nav_html(indicator=True)),
        story(
            "content-link-hover",
            nav_html(),
            steps=[{"action": "hover", "part": "link", "index": 1}],
        ),
        story(
            "trigger-keyboard-focus",
            nav_html(False),
            steps=[{"action": "focus", "part": "trigger", "keyboard": True}],
        ),
        story(
            "link-keyboard-focus",
            nav_html(),
            steps=[{"action": "focus", "part": "link", "index": 1, "keyboard": True}],
        ),
    ],
    default=nav_html(),
    runtime={
        k: {
            "source": "BaseUI NavigationMenu Positioner/Popup measured CSS geometry",
            "purpose": purpose,
        }
        for k, purpose in {
            "--positioner-width": "Actual selected content inline extent.",
            "--positioner-height": "Actual selected content block extent.",
            "--popup-width": "Actual popup measured width.",
            "--popup-height": "Actual popup measured height.",
            "--available-width": "Collision-constrained viewport width.",
            "--transform-origin": "Actual disclosure origin; no source coordinate baked into CSS.",
        }.items()
    },
    layout="Native triggers are36px with10px corners; content cards use8px corners,8/16px inset,4px gap and14/20 Medium title/description. The native description text field says Medium despite its Regular style label, so this reference explicitly keeps the observed Medium field and muted role. Native290px card width becomes a preferred maximum. Popup12px corner/1px border/4px content pad are explicit reference surface choices; source350ms position/size/content opacity timing is retained with reduced-motion duration0.01ms; source Positioner/Popup width/height/origin variables remain actual measured geometry. Root automatically appends one Positioner; no extra default instance is added. Source Root and private Popup are native navigation landmarks, not menu roles; the private popup has no invented label prop. Active/current-page link and open disclosure value remain distinct. Destination links choose closeOnClick=true in target, while the source default remains false. Root/Trigger keyboard, disabled focusability, hover delay and controlled cancellation retain pinned primitive rules. Theme/dir are document context because the built-in private Popup cannot receive arbitrary Root data-theme props. Trigger aria-controls identifies the actual private nav Popup, not its Content child. No page/frame/node selectors or fixed source sample positions survive.",
    measurements=[
        {
            "sourceNodeId": "2112:7220",
            "observed": "Trigger36px/10px;2111:6526 link-card8px corner,8/16px insets,4px gap,14/20 Medium actual text fields.",
            "decision": "Fluid preferred290px content card, explicit popup surface and actual primitive measurements.",
        }
    ],
)

# Sidebar uses public runtime style overrides to bind its source variables to DTCG.
add_tokens(
    "sidebar",
    {
        "width": token(
            "dimension",
            {"value": 16, "unit": "rem"},
            "Actual source nominal desktop width; native inner255px plus border matches256px at16px root font.",
        ),
        "iconWidth": token(
            "dimension",
            {"value": 3, "unit": "rem"},
            "Actual source collapsed width, matching native48px specimen.",
        ),
        "mobileWidth": token(
            "dimension",
            {"value": 18, "unit": "rem"},
            "Actual source mobile preferred width; viewport cap remains required.",
        ),
        "gap": dim(8, "Chosen compact sidebar group/menu spacing."),
        "inset": dim(8, "Chosen sidebar structural inset."),
        "itemHeight": dim(
            32,
            "Chosen standard source menu button role; smaller28 and larger48 remain public variants.",
        ),
        "radius": dim(8, "Native sidebar menu8px corner role."),
        "groupLabelHeight": dim(28, "Chosen group caption extent."),
        "mobileInset": dim(16, "Chosen mobile viewport clearance cap."),
    },
)


def sidebar_html(
    collapsed=False, mobile=False, side="left", offcanvas=False, variants=False
):
    button = (
        lambda text, slot="sidebar-menu-button", attrs="": '<button type="button" data-slot="'
        + slot
        + '" '
        + attrs
        + (' aria-label="' + text + '"' if "aria-label=" not in attrs else "")
        + ">"
        + REPORT
        + (
            ""
            if slot in ["sidebar-group-action", "sidebar-menu-action"]
            else "<span>" + text + "</span>"
        )
        + "</button>"
    )
    menu = (
        '<nav id="primary-navigation" aria-label="Report sections"><div data-slot="sidebar-group"><div data-slot="sidebar-group-label">Reports</div>'
        + button("Add report", "sidebar-group-action", 'aria-label="Add report"')
        + '<div data-slot="sidebar-group-content"><ul data-slot="sidebar-menu"><li data-slot="sidebar-menu-item"><a data-slot="sidebar-menu-button" data-size="default" data-active="true" href="#overview" aria-current="page" aria-label="Overview">'
        + ICON
        + '<span>Overview</span></a><div data-slot="sidebar-menu-badge">12</div>'
        + button("Report options", "sidebar-menu-action", 'aria-label="Report options"')
        + '<ul data-slot="sidebar-menu-sub"><li data-slot="sidebar-menu-sub-item"><a data-slot="sidebar-menu-sub-button" data-size="md" href="#revenue">Revenue</a></li></ul></li><li data-slot="sidebar-menu-item">'
        + button("Unavailable report", attrs='disabled data-size="default"')
        + "</li></ul></div></div></nav>"
    )
    if variants:
        menu += (
            '<div data-slot="sidebar-menu-skeleton" aria-hidden="true"><div data-slot="skeleton" class="cn-sidebar-menu-skeleton-icon"></div><div data-slot="skeleton" class="cn-sidebar-menu-skeleton-text" style="--skeleton-width:70%"></div></div>'
            + button(
                "Small report",
                attrs='data-size="sm" class="cn-sidebar-menu-button-variant-outline"',
            )
            + button("Large report", attrs='data-size="lg"')
        )
    inner = (
        '<div data-slot="sidebar-header"><h2>Reports</h2><input data-slot="sidebar-input" aria-label="Find report" type="text"/></div><div data-slot="sidebar-separator" role="separator"></div><div data-slot="sidebar-content">'
        + menu
        + (
            '</div><button type="button" data-slot="sheet-close">Close navigation</button>'
            if mobile
            else "</div>"
        )
        + '<div data-slot="sidebar-footer">Account navigation</div>'
    )
    root = (
        '<div data-slot="sidebar" data-mobile="true" data-side="'
        + side
        + '" role="dialog" tabindex="-1" aria-labelledby="sidebar-title" aria-describedby="sidebar-help"><div data-slot="sheet-header" class="sr-only"><h2 id="sidebar-title">Sidebar</h2><p id="sidebar-help">Displays the mobile sidebar.</p></div><div>'
        + inner
        + '</div><button type="button" data-slot="sheet-close" class="cn-button cn-button-variant-ghost cn-button-size-icon-sm cn-sheet-close" aria-label="Close">'
        + CLOSE
        + "</button></div>"
        if mobile
        else '<div data-slot="sidebar" data-state="'
        + ("collapsed" if collapsed else "expanded")
        + '" data-collapsible="'
        + (("offcanvas" if offcanvas else "icon") if collapsed else "")
        + '" data-variant="sidebar" data-side="'
        + side
        + '"><div data-slot="sidebar-gap"></div><div data-slot="sidebar-container" data-side="'
        + side
        + '"><div data-slot="sidebar-inner">'
        + inner
        + '<button data-slot="sidebar-rail" type="button" aria-label="Toggle Sidebar" tabindex="-1"></button></div></div></div>'
    )
    return (
        '<div data-slot="sidebar-wrapper" style="--sidebar-width:var(--ui-sidebar-width);--sidebar-width-icon:var(--ui-sidebar-icon-width)">'
        + root
        + '<main data-slot="sidebar-inset"><h1 id="overview">Report overview</h1><button data-slot="sidebar-trigger" class="cn-button cn-button-variant-ghost cn-button-size-icon-sm" type="button" aria-label="Toggle report navigation" aria-expanded="'
        + str(not collapsed).lower()
        + '" aria-controls="primary-navigation">'
        + ICON
        + '</button><section id="revenue"><h2>Revenue</h2></section></main></div>'
    )


sidebar_parts = {}
for decl, slot in [
    ("SidebarProvider", "sidebar-wrapper"),
    ("Sidebar", "sidebar"),
    ("SidebarTrigger", "sidebar-trigger"),
    ("SidebarRail", "sidebar-rail"),
    ("SidebarInset", "sidebar-inset"),
    ("SidebarInput", "sidebar-input"),
    ("SidebarHeader", "sidebar-header"),
    ("SidebarFooter", "sidebar-footer"),
    ("SidebarSeparator", "sidebar-separator"),
    ("SidebarContent", "sidebar-content"),
    ("SidebarGroup", "sidebar-group"),
    ("SidebarGroupLabel", "sidebar-group-label"),
    ("SidebarGroupAction", "sidebar-group-action"),
    ("SidebarGroupContent", "sidebar-group-content"),
    ("SidebarMenu", "sidebar-menu"),
    ("SidebarMenuItem", "sidebar-menu-item"),
    ("SidebarMenuButton", "sidebar-menu-button"),
    ("SidebarMenuAction", "sidebar-menu-action"),
    ("SidebarMenuBadge", "sidebar-menu-badge"),
    ("SidebarMenuSkeleton", "sidebar-menu-skeleton"),
    ("SidebarMenuSub", "sidebar-menu-sub"),
    ("SidebarMenuSubItem", "sidebar-menu-sub-item"),
    ("SidebarMenuSubButton", "sidebar-menu-sub-button"),
]:
    sidebar_parts[slot.removeprefix("sidebar-")] = part(
        decl,
        '[data-slot="' + slot + '"]',
        "Actual source "
        + slot
        + " element; rendered tags/selection/native labels retain caller/source ownership.",
    )
for name, selector in [
    ("gap", '[data-slot="sidebar-gap"]'),
    ("container", '[data-slot="sidebar-container"]'),
    ("inner", '[data-slot="sidebar-inner"]'),
    ("skeleton-icon", ".cn-sidebar-menu-skeleton-icon"),
    ("skeleton-text", ".cn-sidebar-menu-skeleton-text"),
]:
    sidebar_parts[name] = part(
        "SidebarMenuSkeleton" if name.startswith("skeleton") else "Sidebar",
        selector,
        "Actual private structural child; no new public export.",
        "private source child",
    )
sidebar_parts["mobile-header"] = part(
    "Sidebar",
    '[data-slot="sidebar"][data-mobile="true"]>[data-slot="sheet-header"]',
    "Actual delegated Sheet registered title/description wrapper, visually hidden by source sidebar usage.",
    "private delegated Sheet parts",
)
sidebar_parts["mobile-default-close"] = part(
    "Sidebar",
    '[data-slot="sidebar"][data-mobile="true"]>[data-slot="sheet-close"]',
    "Actual default Sheet Close hidden by source sidebar; reference supplies another visible native SheetClose.",
    "private delegated Sheet parts",
)
sidebar_parts["context"] = controller(
    "useSidebar",
    "Actual provider context hook; desktop open and mobile open are separate source state.",
)
author(
    "sidebar",
    parts=sidebar_parts,
    css="""@import url("../button/layout.css");
@import url("../sheet/layout.css");
@import url("../input/layout.css");
@import url("../skeleton/layout.css");
[data-slot="sidebar-wrapper"]{--sidebar-width:var(--ui-sidebar-width);--sidebar-width-icon:var(--ui-sidebar-icon-width);display:flex;inline-size:100%;min-inline-size:0;min-block-size:100dvh;background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="sidebar-gap"]{inline-size:var(--sidebar-width);transition:width 200ms linear;}
[data-slot="sidebar-container"]{position:fixed;top:0;bottom:0;z-index:10;display:flex;inline-size:var(--sidebar-width);block-size:100dvh;transition:width 200ms linear,left 200ms linear,right 200ms linear;}
[data-slot="sidebar-container"][data-side="left"]{left:0;}
[data-slot="sidebar-container"][data-side="right"]{right:0;}
[data-slot="sidebar-inner"]{box-sizing:border-box;display:flex;flex-direction:column;inline-size:100%;block-size:100%;border-inline-end:var(--ui-border-width) solid var(--ui-color-border);background:var(--ui-color-muted);}
[data-slot="sidebar"][data-side="right"] [data-slot="sidebar-inner"]{border-inline-end:0;border-inline-start:var(--ui-border-width) solid var(--ui-color-border);}
[data-slot="sidebar"][data-collapsible="icon"]>[data-slot="sidebar-gap"],[data-slot="sidebar"][data-collapsible="icon"]>[data-slot="sidebar-container"]{inline-size:var(--sidebar-width-icon);}
[data-slot="sidebar"][data-collapsible="offcanvas"]>[data-slot="sidebar-gap"]{inline-size:0;}
[data-slot="sidebar"][data-collapsible="offcanvas"]>[data-slot="sidebar-container"][data-side="left"]{left:calc(-1*var(--sidebar-width));}
[data-slot="sidebar"][data-collapsible="offcanvas"]>[data-slot="sidebar-container"][data-side="right"]{right:calc(-1*var(--sidebar-width));}
[data-slot="sidebar-inset"]{box-sizing:border-box;position:relative;display:flex;flex:1;flex-direction:column;gap:var(--ui-sidebar-gap);min-inline-size:0;margin:0;padding:24px;}
[data-slot="sidebar-header"],[data-slot="sidebar-footer"]{display:flex;flex-direction:column;gap:var(--ui-sidebar-gap);padding:var(--ui-sidebar-inset);}
[data-slot="sidebar-header"] h2{margin:0;font:inherit;font-weight:var(--ui-font-weight-medium);}
[data-slot="sidebar-content"]{display:flex;flex:1;flex-direction:column;min-block-size:0;overflow:auto;padding:var(--ui-sidebar-inset);}
[data-slot="sidebar-input"]{box-sizing:border-box;inline-size:100%;min-inline-size:0;min-block-size:32px;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-sidebar-radius);background:var(--ui-color-background);color:inherit;font:inherit;}
[data-slot="sidebar-separator"]{block-size:var(--ui-border-width);background:var(--ui-color-border);margin-inline:var(--ui-sidebar-inset);}
[data-slot="sidebar-group"]{position:relative;display:flex;flex-direction:column;gap:4px;min-inline-size:0;}
[data-slot="sidebar-group-label"]{display:flex;align-items:center;min-block-size:var(--ui-sidebar-group-label-height);padding-inline:8px;color:var(--ui-color-muted-foreground);font-size:12px;line-height:16px;}
[data-slot="sidebar-group-action"],[data-slot="sidebar-menu-action"]{position:absolute;inset-inline-end:4px;top:4px;display:flex;align-items:center;justify-content:center;inline-size:24px;block-size:24px;padding:0;border:0;border-radius:6px;background:transparent;color:inherit;font:inherit;}
[data-slot="sidebar-group-content"]{inline-size:100%;min-inline-size:0;}
[data-slot="sidebar-menu"],[data-slot="sidebar-menu-sub"]{display:flex;flex-direction:column;gap:4px;list-style:none;margin:0;padding:0;}
[data-slot="sidebar-menu-item"],[data-slot="sidebar-menu-sub-item"]{position:relative;}
[data-slot="sidebar-menu-button"],[data-slot="sidebar-menu-sub-button"]{box-sizing:border-box;display:flex;align-items:center;gap:8px;min-inline-size:0;inline-size:100%;min-block-size:var(--ui-sidebar-item-height);padding:4px 8px;overflow:hidden;border:0;border-radius:var(--ui-sidebar-radius);background:transparent;color:inherit;text-decoration:none;font:inherit;outline:none;}
[data-slot="sidebar-menu-button"] svg{inline-size:16px;block-size:16px;flex:none;}
[data-slot="sidebar-menu-button"]>span:last-child{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
[data-slot="sidebar-menu-button"][data-active="true"],[data-slot="sidebar-menu-sub-button"][data-active="true"]{background:var(--ui-color-background);font-weight:var(--ui-font-weight-medium);}
[data-slot="sidebar-menu-button"][data-size="sm"]{min-block-size:28px;font-size:12px;line-height:16px;}
[data-slot="sidebar-menu-button"][data-size="lg"]{min-block-size:48px;}
.cn-sidebar-menu-button-variant-outline{box-shadow:0 0 0 var(--ui-border-width) var(--ui-color-border);}
[data-slot="sidebar-menu-button"]:disabled{opacity:0.5;pointer-events:none;}
[data-slot="sidebar-menu-button"]:focus-visible,[data-slot="sidebar-menu-sub-button"]:focus-visible,[data-slot="sidebar-group-action"]:focus-visible,[data-slot="sidebar-menu-action"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="sidebar-menu-badge"]{position:absolute;inset-inline-end:8px;top:6px;font-size:12px;line-height:16px;}
[data-slot="sidebar-menu-sub"]{margin-inline-start:16px;padding-inline-start:8px;border-inline-start:var(--ui-border-width) solid var(--ui-color-border);}
[data-slot="sidebar-menu-skeleton"]{display:flex;align-items:center;gap:8px;min-block-size:32px;padding:8px;}
.cn-sidebar-menu-skeleton-icon{inline-size:16px;block-size:16px;flex:none;}
.cn-sidebar-menu-skeleton-text{flex:1;block-size:16px;max-inline-size:var(--skeleton-width);}
[data-slot="sidebar"][data-side="right"] [data-slot="sidebar-rail"]{right:auto;left:-8px;}
[data-slot="sidebar-rail"]{position:absolute;top:0;bottom:0;right:-8px;z-index:20;inline-size:16px;padding:0;border:0;background:transparent;cursor:ew-resize;}
[data-slot="sidebar"][data-collapsible="icon"] [data-slot="sidebar-header"],[data-slot="sidebar"][data-collapsible="icon"] [data-slot="sidebar-footer"],[data-slot="sidebar"][data-collapsible="icon"] [data-slot="sidebar-group-label"],[data-slot="sidebar"][data-collapsible="icon"] [data-slot="sidebar-group-action"],[data-slot="sidebar"][data-collapsible="icon"] [data-slot="sidebar-menu-action"],[data-slot="sidebar"][data-collapsible="icon"] [data-slot="sidebar-menu-badge"],[data-slot="sidebar"][data-collapsible="icon"] [data-slot="sidebar-menu-sub"]{display:none;}
[data-slot="sidebar"][data-collapsible="icon"] [data-slot="sidebar-menu-button"]>span{display:none;}
[data-slot="sidebar"][data-mobile="true"]{box-sizing:border-box;position:fixed;top:0;bottom:0;z-index:51;display:flex;flex-direction:column;inline-size:min(var(--ui-sidebar-mobile-width),calc(100vw - var(--ui-sidebar-mobile-inset)));block-size:100dvh;max-block-size:100dvh;border:var(--ui-border-width) solid var(--ui-color-border);background:var(--ui-color-muted);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);outline:none;}
[data-slot="sidebar"][data-mobile="true"][data-side="left"]{left:0;}
[data-slot="sidebar"][data-mobile="true"][data-side="right"]{right:0;}
[data-slot="sidebar"][data-mobile="true"]>div:last-of-type{display:flex;flex:1;flex-direction:column;min-block-size:0;}
[data-slot="sidebar"][data-mobile="true"]>[data-slot="sheet-header"].sr-only{position:absolute;inline-size:1px;block-size:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0;}
[data-slot="sidebar"][data-mobile="true"]>[data-slot="sheet-close"]{display:none;}
@media(prefers-reduced-motion:reduce){[data-slot="sidebar-gap"],[data-slot="sidebar-container"]{transition:none;}}
""",
    stories=[
        story("desktop-expanded", sidebar_html()),
        story("desktop-icon-collapsed", sidebar_html(True)),
        story("desktop-offcanvas", sidebar_html(True, offcanvas=True)),
        story("right-side", sidebar_html(side="right")),
        story("right-offcanvas", sidebar_html(True, side="right", offcanvas=True)),
        story(
            "mobile-sheet",
            sidebar_html(mobile=True),
            {"hostViewport": 320, "observedMobileOpen": True},
        ),
        story(
            "mobile-right-sheet",
            sidebar_html(mobile=True, side="right"),
            {
                "hostViewport": 320,
                "Sidebar": {"side": "right"},
                "observedMobileOpen": True,
            },
        ),
        story("parts-and-sizes", sidebar_html(variants=True)),
        story(
            "subroute-active",
            sidebar_html().replace(
                'data-slot="sidebar-menu-sub-button"',
                'data-slot="sidebar-menu-sub-button" data-active="true"',
            ),
        ),
        story(
            "menu-keyboard-focus",
            sidebar_html(),
            steps=[
                {"action": "focus", "part": "menu-button", "index": 0, "keyboard": True}
            ],
        ),
        story(
            "sub-link-keyboard-focus",
            sidebar_html(),
            steps=[{"action": "focus", "part": "menu-sub-button", "keyboard": True}],
        ),
        story(
            "group-action-keyboard-focus",
            sidebar_html(),
            steps=[{"action": "focus", "part": "group-action", "keyboard": True}],
        ),
        story(
            "menu-action-keyboard-focus",
            sidebar_html(),
            steps=[{"action": "focus", "part": "menu-action", "keyboard": True}],
        ),
    ],
    default=sidebar_html(),
    runtime={
        "--sidebar-width": {
            "source": "SidebarProvider style default16rem, public style override",
            "purpose": "Adapter binds this actual source runtime width to semantic sidebar.width.",
        },
        "--sidebar-width-icon": {
            "source": "SidebarProvider style default3rem, public style override",
            "purpose": "Adapter binds collapsed width to semantic sidebar.iconWidth.",
        },
        "--skeleton-width": {
            "source": "SidebarMenuSkeleton initial random50..89% width inline on Skeleton",
            "purpose": "Actual source per-instance loading text width; static fixture70% is an example, not a fixed identity.",
        },
    },
    layout="SidebarProvider has a real wrapper and separate desktop/mobile state; useSidebar is context, not DOM. Desktop source widths16rem/3rem are bound through the public style override to semantic tokens; native255px inner+border and48px collapsed examples remain evidence. Mobile uses source18rem preferred Sheet width capped to viewport clearance; its data-slot is sidebar, so generic SheetContent slot rules alone do not style it. Source hardcoded hidden default Close is retained and target supplies a real visible SheetClose inside navigation content. Desktop physical left/right container, gap, icon/offcanvas state and mobile modal ownership remain distinct. Pinned Sidebar consumes dir but forwards it only to mobile SheetContent; the reference keeps the provider layout LTR for physical gap order and explicitly sets dir on Header/Content/Footer/Inset text regions. Right desktop inner border faces content. Native menu8px corner role is retained;32/28/48 button sizes, group inset/captions, badges/actions/submenus and skeleton geometry are explicit bounded reference roles. Collapsed labels may be visually hidden only when each icon link has a persistent aria-label; optional Tooltip is supplementary, not sole naming. The reference composes Rail only on desktop; mobile has real Trigger/Close controls. Source Shortcut Ctrl/Meta+B still intercepts even editable descendants; preventDefault on SidebarTrigger callback does not cancel its subsequent internal toggle. Controlled desktop callback can be ignored while source cookie still records the requested state; no new cancellable event is invented. Mobile open state is independent, and the source767px breakpoint is retained. Source variants/API stay in CEM/UX; no fixed native page height/position or source-id anatomy remains.",
    measurements=[
        {
            "sourceNodeId": "2031:509",
            "observed": "255px native inner container;2030:508 collapsed48px.2018:346 menu8px corner.",
            "decision": "Source16rem nominal desktop incl border and3rem icon width,18rem mobile; public style-to-DTCG bridge and explicit mobile popup slot adaptation.",
        }
    ],
    variants={
        "state": {"source": "useSidebar state", "attribute": "data-state"},
        "collapsible": {"prop": "collapsible", "values": ["none", "icon", "offcanvas"]},
        "side": {"prop": "side", "values": ["left", "right"]},
        "size": {"prop": "SidebarMenuButton.size", "values": ["sm", "default", "lg"]},
    },
)

add_tokens(
    "toast",
    {
        "radius": dim(
            observed("toast", "2011:2331", "cornerRadius.0"),
            "Native18px toast surface corner.",
        ),
        "inset": dim(16, "Native16px toast content inset."),
        "gap": dim(12, "Native12px content gap and pinned source0.75rem stack gap."),
        "peek": dim(12, "Pinned source0.75rem stack peek."),
        "maxWidth": dim(
            observed("toast", "2011:2331", "width"),
            "Native382px specimen becomes preferred maximum, bounded by viewport.",
        ),
        "shadowColor": token(
            "color",
            {"colorSpace": "srgb", "components": [0, 0, 0], "alpha": 0.1},
            "Native double shadow color; offsets/blur/spread retained in leading CSS.",
        ),
    },
)


def toast_html(
    stack=False,
    expanded=False,
    limited=False,
    ending=False,
    swipe=None,
    icon=False,
    disabled=False,
    starting=False,
):
    roots = ""
    for index in range(3 if stack else 1):
        attrs = (
            (' data-starting-style=""' if starting else "")
            + (' data-expanded=""' if expanded else "")
            + (' data-limited="" inert=""' if limited and index == 2 else "")
            + (' data-ending-style=""' if ending else "")
            + (' data-swipe-direction="' + swipe + '"' if swipe else "")
        )
        roots += (
            '<div data-slot="toast" role="dialog" aria-modal="false" tabindex="0" aria-labelledby="toast-title-'
            + str(index)
            + '" aria-describedby="toast-description-'
            + str(index)
            + '"'
            + attrs
            + ' style="--toast-index:'
            + str(index)
            + ";--toast-offset-y:"
            + str(index * 118)
            + 'px;--toast-height:118px;--toast-frontmost-height:118px;--toast-swipe-movement-x:0px;--toast-swipe-movement-y:0px"><div data-slot="toast-content"'
            + (' data-behind=""' if index and not expanded else "")
            + (' data-expanded=""' if expanded else "")
            + ">"
            + ('<span data-slot="toast-icon">' + STATUS + "</span>" if icon else "")
            + '<div><h2 data-slot="toast-title" id="toast-title-'
            + str(index)
            + '">Report saved</h2><p data-slot="toast-description" id="toast-description-'
            + str(index)
            + '">Changes remain available in the saved report.</p></div><button data-slot="toast-action" class="cn-button cn-button-variant-outline cn-button-size-sm" type="button"'
            + (" disabled" if disabled else "")
            + '>Undo report change</button><button data-slot="toast-close" class="cn-button cn-button-variant-ghost cn-button-size-icon-sm" type="button" aria-hidden="'
            + str(not expanded).lower()
            + '" aria-label="Close toast">'
            + CLOSE
            + "</button></div></div>"
        )
    return (
        '<div data-slot="toast-viewport" role="region" aria-label="Notifications" aria-live="polite" aria-atomic="false" aria-relevant="additions text">'
        + roots
        + "</div><p>Report changes remain available in the saved report.</p>"
    )


toast_parts = {
    "provider": controller(
        "ToastProvider", "Actual provider/event manager context; no fabricated DOM."
    ),
    "toaster": controller(
        "Toaster",
        "Actual Provider/Portal/Viewport/private List composition; manager event emitter requires mounted provider.",
    ),
    "portal": controller(
        "ToastPortal",
        "Actual source portal context; document theme/dir reaches its viewport.",
    ),
    "manager": controller(
        "createToastManager",
        "Actual event-emitter manager factory; add/update/close/promise remain distinct typed operations.",
    ),
    "manager-context": controller(
        "useToastManager", "Actual manager/provider hook; not an adjustable Root value."
    ),
}
for name, decl, slot in [
    ("viewport", "ToastViewport", "toast-viewport"),
    ("root", "Toast", "toast"),
    ("content", "ToastContent", "toast-content"),
    ("title", "ToastTitle", "toast-title"),
    ("description", "ToastDescription", "toast-description"),
    ("action", "ToastAction", "toast-action"),
    ("close", "ToastClose", "toast-close"),
]:
    toast_parts[name] = part(
        decl,
        '[data-slot="' + slot + '"]',
        "Actual source "
        + slot
        + "; low-priority dialog/live announcement/lifecycle remain primitive-owned.",
    )
toast_parts["icon"] = part(
    "Toaster",
    '[data-slot="toast-icon"]',
    "Private ToastIcon chosen by source type; not a new public export.",
    "private source child",
)
source_vars = {
    "--toast-index": "Actual visible/dom stack index.",
    "--toast-offset-y": "Actual measured cumulative expanded offset.",
    "--toast-height": "Actual Root natural-height measurement.",
    "--toast-frontmost-height": "Actual viewport/frontmost measured height.",
    "--toast-swipe-movement-x": "Actual native pointer horizontal displacement.",
    "--toast-swipe-movement-y": "Actual native pointer vertical displacement.",
}
stories = (
    [
        story("persistent", toast_html()),
        story("stack-collapsed", toast_html(stack=True)),
        story("stack-expanded", toast_html(stack=True, expanded=True)),
        story("limited", toast_html(stack=True, limited=True)),
        story("typed-icon", toast_html(icon=True)),
        story("disabled-action", toast_html(disabled=True)),
        story("opening", toast_html(starting=True)),
        story("closing", toast_html(ending=True)),
    ]
    + [
        story("swipe-" + d, toast_html(ending=True, swipe=d))
        for d in ["down", "left", "right", "up"]
    ]
    + [
        story(
            "root-keyboard-focus",
            toast_html(expanded=True),
            steps=[{"action": "focus", "part": "root", "keyboard": True}],
        )
    ]
)
author(
    "toast",
    parts=toast_parts,
    css='@import url("../button/layout.css");\n' + toast_css(),
    stories=stories,
    default=toast_html(expanded=True),
    runtime={
        k: {
            "source": "BaseUI Toast Root/Viewport inline measured runtime property; pinned source toast.tsx consumes it",
            "purpose": v,
        }
        for k, v in source_vars.items()
    },
    layout="Native toast18px corners,16px inset,12px gap and double10% black shadow offsets are retained.382px native width is a preferred maximum rather than a fixed sample box; viewport margin16px bounds narrow screens. The pinned source collapsed/expanded stack is translated into readable component rules: measured height/offset/index,12px peek,0.1 index scale step, native pointer swipe movement and source500ms transform/opacity,150ms height and250ms content opacity. Source limited objects stay inert/transparent, source behind content is hidden until expanded, and close/removal remain distinct after actual CSS transition. Reduced motion chooses0.01ms finite transition rather than waiting on invisible500ms motion. Native natural-height measurement temporarily sets Root height auto, preserving longer text/actions without fixed72px clipping. Source Close is aria-hidden while the stack is collapsed and Close itself lacks focus; actual F6 viewport focus expands the stack and exposes its name. The canonical default is the expanded low-priority state; collapsed fixtures retain that source distinction. Static118px heights/offsets illustrate the measured default recipe at382px width; actual source measurement grows with wrapping. Source Toaster private content/text wrapper and type Icon are mapped explicitly; Button source styles apply to Action/Close, with meaningful names and no fabricated onOpenChange. Default low-priority Toast Root is genuinely nonmodal role dialog/aria-modal=false, with labelled/described title and polite viewport; higher urgency remains separately documented source behavior. Document theme/dir is caller context for source private portal; actions and timeout0 persistent task feedback retain actual manager semantics. No page/node coordinate or arbitrary per-notification CSS identity is used.",
    measurements=[
        {
            "sourceNodeId": "2011:2331",
            "observed": "382×72 specimen,18px corners,16px inset,12px gap; shadows0/4/6/-4 and0/10/15/-3 at10% black.",
            "decision": "Width is responsive maximum, height source-measured, source stack/swipe transforms preserved and reduced-motion lifecycle explicit.",
        }
    ],
    variants={
        "type": {
            "source": "ToastObject.type",
            "values": ["success", "info", "warning", "error", "loading"],
        },
        "stack": {"source": "actual expanded/limited/behind/index/height state"},
        "priority": {"source": "ToastObject.priority", "values": ["low", "high"]},
    },
)
