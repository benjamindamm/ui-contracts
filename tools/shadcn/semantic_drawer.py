"""Translate pinned Drawer motion utilities into readable semantic adapter CSS.

Upstream variable names remain intact: they are real primitive runtime inputs,
not imported artwork identities. The owner/meaning is explicit in the contract.
"""

SOURCE = "../../sources/shadcn/apps/v4/registry/bases/base/ui/drawer.tsx.source"
DOCS = "../../sources/base-ui-1.9.0/docs/drawer.md.source#DrawerPopupCssVariables"

RUNTIME = {
    name: dict(source=DOCS, purpose=purpose)
    for name, purpose in {
        "--nested-drawers": "Primitive count of currently open nested drawers.",
        "--drawer-height": "Primitive measured popup height.",
        "--drawer-frontmost-height": "Primitive frontmost popup height in the nested stack.",
        "--drawer-swipe-movement-x": "Primitive gesture displacement on physical X axis.",
        "--drawer-swipe-movement-y": "Primitive gesture displacement on physical Y axis.",
        "--drawer-snap-point-offset": "Primitive active snap offset; not a static token.",
        "--drawer-swipe-strength": "Primitive release duration scalar between0.1 and1.",
        "--drawer-swipe-progress": "Primitive gesture progress for stack interpolation and backdrop fading.",
    }.items()
}

CSS = """
[data-slot="drawer-popup"] {
  --reference-drawer-height: var(--drawer-height,auto);
  --reference-drawer-stack-height: var(--drawer-frontmost-height,var(--drawer-height,0px));
  --reference-drawer-stack-progress: clamp(0,var(--drawer-swipe-progress,0),1);
  --reference-drawer-stack-scale-base: max(0,calc(1 - var(--nested-drawers,0)*0.05));
  --reference-drawer-stack-scale: clamp(0,calc(var(--reference-drawer-stack-scale-base) + 0.05*var(--reference-drawer-stack-progress)),1);
  --reference-drawer-stack-shrink: calc(1 - var(--reference-drawer-stack-scale));
  --reference-drawer-stack-peek: max(0px,calc((var(--nested-drawers,0) - var(--reference-drawer-stack-progress))*16px));
  --reference-drawer-x: 0px;
  --reference-drawer-y: 0px;
  block-size:var(--reference-drawer-height);
  transform:translate3d(var(--reference-drawer-x),var(--reference-drawer-y),0) scale(var(--reference-drawer-stack-scale));
  transition:transform 450ms cubic-bezier(0.22,1,0.36,1),height 450ms cubic-bezier(0.22,1,0.36,1),opacity 450ms,filter 450ms;
  will-change:transform;
  interpolate-size:allow-keywords;
}
[data-slot="drawer-popup"][data-swipe-axis="x"]{flex-direction:row;}
[data-slot="drawer-content"]{flex:1;min-inline-size:0;}
[data-slot="drawer-popup"][data-swipe-axis="x"] [data-slot="drawer-swipe-handle"]{inline-size:4px;block-size:40px;margin-inline:8px;margin-block:0;}
[data-slot="drawer-popup"][data-swipe-direction="up"] [data-slot="drawer-swipe-handle"], [data-slot="drawer-popup"][data-swipe-direction="left"] [data-slot="drawer-swipe-handle"]{order:1;}
[data-slot="drawer-popup"][data-swipe-axis="y"]{max-block-size:calc(100dvh - 96px);}
[data-slot="drawer-popup"][data-swipe-axis="y"][data-snap-points]{--reference-drawer-height:100dvh;}
[data-slot="drawer-popup"][data-swipe-direction="down"]{
  --reference-drawer-closed:translate3d(0,calc(100% + 2px),0);
  --reference-drawer-y:calc(var(--drawer-snap-point-offset,0px) + var(--drawer-swipe-movement-y,0px) - var(--reference-drawer-stack-peek) - var(--reference-drawer-stack-shrink)*var(--reference-drawer-stack-height));
  transform-origin:bottom;
}
[data-slot="drawer-popup"][data-swipe-direction="up"]{
  --reference-drawer-closed:translate3d(0,calc(-100% - 2px),0);
  --reference-drawer-y:calc(var(--drawer-snap-point-offset,0px) + var(--drawer-swipe-movement-y,0px) + var(--reference-drawer-stack-peek) + var(--reference-drawer-stack-shrink)*var(--reference-drawer-stack-height));
  transform-origin:top;
}
[data-slot="drawer-popup"][data-swipe-direction="left"]{
  --reference-drawer-closed:translate3d(calc(-100% - 2px),0,0);
  --reference-drawer-x:calc(var(--drawer-swipe-movement-x,0px) + var(--reference-drawer-stack-peek) + var(--reference-drawer-stack-shrink)*100%);
  transform-origin:left;
}
[data-slot="drawer-popup"][data-swipe-direction="right"]{
  --reference-drawer-closed:translate3d(calc(100% + 2px),0,0);
  --reference-drawer-x:calc(var(--drawer-swipe-movement-x,0px) - var(--reference-drawer-stack-peek) - var(--reference-drawer-stack-shrink)*100%);
  transform-origin:right;
}
[data-slot="drawer-popup"][data-starting-style], [data-slot="drawer-popup"][data-ending-style]{transform:var(--reference-drawer-closed);}
[data-slot="drawer-popup"][data-ending-style]{transition-duration:calc(var(--drawer-swipe-strength,1)*400ms);}
[data-slot="drawer-popup"][data-swiping], [data-slot="drawer-popup"][data-nested-drawer-swiping]{transition-duration:0ms;}
[data-slot="drawer-popup"][data-nested-drawer-open]{overflow:hidden;filter:brightness(0.95);}
[data-slot="drawer-popup"][data-swipe-axis="y"][data-nested-drawer-open]{block-size:var(--reference-drawer-stack-height);}
[data-slot="drawer-overlay"]{opacity:max(0,calc(1 - var(--drawer-swipe-progress,0)));transition:opacity 450ms cubic-bezier(0.32,0.72,0,1);}
[data-slot="drawer-overlay"][data-snap-points]{opacity:max(0.5,calc(1 - var(--drawer-swipe-progress,0)));}
[data-slot="drawer-overlay"][data-starting-style], [data-slot="drawer-overlay"][data-ending-style]{opacity:0;}
[data-slot="drawer-overlay"][data-ending-style]{pointer-events:none;transition-duration:calc(var(--drawer-swipe-strength,1)*400ms);}
[data-slot="drawer-popup"][data-nested-drawer-open] [data-slot="drawer-content"]{opacity:0;}
[data-slot="drawer-popup"][data-nested-drawer-swiping] [data-slot="drawer-content"]{opacity:1;}
@media(prefers-reduced-motion:reduce){[data-slot="drawer-popup"], [data-slot="drawer-overlay"]{transition:none;}}
"""


def state_fixture(html, attributes):
    """Static lifecycle/gesture specimen; actual primitive produces these attrs."""
    return html.replace(
        'data-slot="drawer-popup"', 'data-slot="drawer-popup" ' + attributes, 1
    ).replace(
        'data-slot="drawer-overlay"', 'data-slot="drawer-overlay" ' + attributes, 1
    )
