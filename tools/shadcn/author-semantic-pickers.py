"""Source-bound value pickers and cmdk actions; visual/state fixtures stay reusable."""

from semantic_author import *

selected = next((set(arg.split("=",1)[1].split(",")) for arg in sys.argv if arg.startswith("--only=")), set())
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
        "expectation": "Real source semantics/query/highlight/selected authority remain distinct. Static fixtures describe finite visual states; actual native keyboard and callbacks are checked separately.",
    }


ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4 10-10" fill="none" stroke="currentColor"/></svg>'
add_tokens(
    "select",
    {
        "height": dim(
            observed("select", "2270:2535", "height"),
            "Native selected default32px trigger; not copied192px width.",
        ),
        "heightSm": dim(
            28,
            "Explicit smaller reference variant for public size=sm; source emits data-size but no inline size.",
        ),
        "radius": dim(
            observed("select", "2270:2535", "cornerRadius.0"),
            "Native10px trigger and list corner.",
        ),
        "inset": dim(10, "Chosen balanced trigger text inset."),
        "gap": dim(8, "Chosen value/glyph gap."),
        "icon": dim(16, "Native small selector/check glyph role."),
        "itemHeight": dim(28, "Native list row minimum; localized labels may grow."),
    },
)


def select_html(
    open=True,
    disabled=False,
    readonly=False,
    size="default",
    multiple=False,
    long=False,
    rtl=False,
):
    ids = "select-list"
    value = "Apple"
    options = ["Apple", "Banana", "Cherry", "Unavailable fruit"] + (
        ["Fruit " + str(i) for i in range(20)] if long else []
    )
    trigger = (
        '<button data-slot="select-trigger" data-size="'
        + size
        + '" type="button" role="combobox" id="select-fruit" aria-haspopup="listbox" aria-expanded="'
        + str(open).lower()
        + '"'
        + (' aria-controls="' + ids + '"' if open else "")
        + (" disabled" if disabled else "")
        + (' aria-readonly="true"' if readonly else "")
        + ' aria-describedby="select-help"><span data-slot="select-value">'
        + value
        + "</span>"
        + ICON.replace("<svg ", '<svg class="cn-select-trigger-icon" ')
        + "</button>"
    )
    rows = "".join(
        '<div data-slot="select-item" role="option" tabindex="'
        + ("0" if i == 0 else "-1")
        + '" aria-selected="'
        + str(i == 0).lower()
        + '"'
        + (' aria-disabled="true"' if label == "Unavailable fruit" else "")
        + '><div class="cn-select-item-text">'
        + label
        + "</div>"
        + (
            '<span class="cn-select-item-indicator" aria-hidden="true">'
            + CHECK
            + "</span>"
            if i == 0
            else ""
        )
        + "</div>"
        for i, label in enumerate(options)
    )
    popup = (
        '<div data-slot="select-content" class="cn-menu-target" data-align-trigger="true" role="presentation" dir="'
        + ("rtl" if rtl else "ltr")
        + '" style="--available-width:320px;--available-height:400px"><div data-slot="select-scroll-up-button" aria-hidden="true">'
        + ICON
        + '</div><div role="listbox" id="'
        + ids
        + '"'
        + (' aria-multiselectable="true"' if multiple else "")
        + (' aria-readonly="true"' if readonly else "")
        + '><div data-slot="select-group" role="group" aria-labelledby="select-options-label"><div data-slot="select-label" id="select-options-label" aria-hidden="true">Fruit options</div>'
        + rows
        + '</div><div data-slot="select-separator" role="separator"></div></div><div data-slot="select-scroll-down-button" aria-hidden="true">'
        + ICON
        + "</div></div>"
        if open
        else ""
    )
    proxy = (
        '<input type="text" aria-hidden="true" tabindex="-1" style="position:absolute;inline-size:1px;block-size:1px;clip-path:inset(50%)"/><input type="hidden" name="fruit" value="Apple"/>'
        if multiple
        else '<input type="text" name="fruit" value="Apple" aria-hidden="true" tabindex="-1" style="position:absolute;inline-size:1px;block-size:1px;clip-path:inset(50%)"'
        + (" disabled" if disabled else "")
        + "/>"
    )
    return (
        '<div data-part="select-field"><label for="select-fruit">Fruit</label>'
        + trigger
        + '<p id="select-help">Choose an available fruit.</p>'
        + proxy
        + "</div>"
        + popup
    )


author(
    "select",
    parts={
        "root": controller(
            "Select",
            "Direct primitive Root alias owns selected/open and form control; no wrapper DOM.",
        ),
        "field": part(
            "Select",
            '[data-part="select-field"]',
            "Chosen wrapper for native label/help and actual hidden source form input.",
            "caller composition",
        ),
        "form-input": part(
            "Select",
            '[data-part="select-field"]>input[aria-hidden="true"]',
            "Actual Root validation/form input; visually hidden, tabindex=-1, value follows selected serialization.",
            "private primitive child",
        ),
        "trigger": part(
            "SelectTrigger",
            '[data-slot="select-trigger"]',
            "Real native Button role combobox; public data-size sm/default.",
        ),
        "form-values": part(
            "Select",
            '[data-part="select-field"]>input[type="hidden"][name]',
            "Actual multiple-mode repeated hidden values, distinct from unnamed validation proxy.",
            "private primitive child",
        ),
        "value": part(
            "SelectValue",
            '[data-slot="select-value"]',
            "Actual value label output, separate from the field label.",
        ),
        "trigger-icon": part(
            "SelectTrigger",
            ".cn-select-trigger-icon",
            "Actual private indicator render SVG itself, not a fabricated extra span wrapper.",
        ),
        "popup": part(
            "SelectContent",
            '[data-slot="select-content"]',
            "Actual Popup is presentation because this wrapper inserts List.",
        ),
        "list": part(
            "SelectContent",
            '[data-slot="select-content"]>[role="listbox"]',
            "Actual private List owns listbox semantics and trigger aria-controls target.",
            "private primitive child",
        ),
        "group": part(
            "SelectGroup",
            '[data-slot="select-group"]',
            "Source Group/GroupLabel relationship.",
        ),
        "label": part(
            "SelectLabel",
            '[data-slot="select-label"]',
            "Actual GroupLabel, not a field label.",
        ),
        "item": part(
            "SelectItem",
            '[data-slot="select-item"]',
            "Actual option; disabled remains focusable but cannot commit.",
        ),
        "item-text": part(
            "SelectItem", ".cn-select-item-text", "Actual private ItemText label."
        ),
        "indicator": part(
            "SelectItem",
            ".cn-select-item-indicator",
            "Actual private selected ItemIndicator.",
        ),
        "separator": part(
            "SelectSeparator",
            '[data-slot="select-separator"]',
            "Actual separator inside source List.",
        ),
        "scroll-up": part(
            "SelectScrollUpButton",
            '[data-slot="select-scroll-up-button"]',
            "Actual decorative pointer-scroll arrow; name does not promise native Button role.",
        ),
        "scroll-down": part(
            "SelectScrollDownButton",
            '[data-slot="select-scroll-down-button"]',
            "Actual decorative pointer-scroll arrow; rendered/placed by primitive overflow.",
        ),
    },
    css="""@import url("../dropdown-menu/layout.css");
[data-part="select-field"]{display:grid;gap:var(--ui-select-gap);min-inline-size:0;}
[data-slot="select-trigger"]{box-sizing:border-box;display:inline-flex;inline-size:fit-content;align-items:center;justify-content:space-between;gap:var(--ui-select-gap);min-inline-size:0;max-inline-size:100%;min-block-size:var(--ui-select-height);padding:0 var(--ui-select-inset);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-select-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);outline:none;}
[data-slot="select-trigger"][data-size="sm"]{min-block-size:var(--ui-select-height-sm);}
[data-slot="select-trigger"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="select-trigger"]:disabled{opacity:0.5;cursor:not-allowed;}
[data-slot="select-value"]{display:flex;min-inline-size:0;overflow:hidden;text-overflow:ellipsis;}
.cn-select-trigger-icon{display:flex;flex:none;inline-size:var(--ui-select-icon);block-size:var(--ui-select-icon);}
[data-slot="select-item"] svg{inline-size:var(--ui-select-icon);block-size:var(--ui-select-icon);}
[data-slot="select-content"]{border-radius:var(--ui-select-radius);}
[data-slot="select-content"]>[role="listbox"]{max-block-size:320px;overflow-y:auto;outline:none;}
[data-slot="select-item"]{box-sizing:border-box;position:relative;display:flex;align-items:center;gap:var(--ui-select-gap);min-block-size:var(--ui-select-item-height);padding:4px 8px;outline:none;cursor:default;user-select:none;}
[data-slot="select-item"][data-highlighted]{border-radius:4px;background:var(--ui-color-muted);}
[data-slot="select-item"][aria-disabled="true"]{opacity:0.5;pointer-events:none;}
.cn-select-item-text{min-inline-size:0;overflow-wrap:anywhere;}
.cn-select-item-indicator{display:flex;align-items:center;margin-inline-start:auto;flex:none;}
[data-slot="select-label"]{padding:4px 8px;color:var(--ui-color-muted-foreground);font-size:12px;line-height:16px;}
[data-slot="select-separator"]{block-size:var(--ui-border-width);margin-block:4px;background:var(--ui-color-border);}
[data-slot="select-scroll-up-button"],[data-slot="select-scroll-down-button"]{position:sticky;display:flex;align-items:center;justify-content:center;block-size:20px;background:var(--ui-color-background);}
[data-slot="select-scroll-up-button"]{top:0;}
[data-slot="select-scroll-up-button"] svg{rotate:180deg;}
[data-slot="select-scroll-down-button"]{bottom:0;}
""",
    stories=[
        story("open", select_html()),
        story("closed", select_html(False)),
        story("small", select_html(False, size="sm")),
        story("disabled", select_html(False, True)),
        story("readonly", select_html(readonly=True)),
        story("multiple", select_html(multiple=True)),
        story("long-list", select_html(long=True)),
        story("rtl", select_html(rtl=True)),
        story(
            "highlighted",
            select_html().replace(
                'aria-selected="true"', 'aria-selected="true" data-highlighted=""'
            ),
        ),
        story(
            "trigger-focus",
            select_html(False),
            steps=[{"action": "focus", "part": "trigger", "keyboard": True}],
        ),
    ],
    default=select_html(),
    layout="The source Trigger is a Button role combobox, with32px default/10px corner observed in the native outline Button and10px popup/4px inset list. Public sm uses an explicit28px smaller reference role; instance widths192/256px are not forced. Source Content always inserts a List, so Popup is presentational and the inner List is the actual listbox/aria-controls target; labels remain native field/GroupLabel identities. The Root actual hidden text input is a form/validation proxy, not a second accessible combobox or native select. Default alignItemWithTrigger=true, source collision/scroll-arrow geometry and closing-on-window-resize remain authoritative; fixed mock overlay coordinates are absent. Shared popup surface CSS is explicitly delegated to the common cn-menu-target rule, while option/value/trigger/indicator styles are Select-specific. Source scroll arrows remain decorative pointer affordances rather than invented Buttons. Text/selected arrays, readonly, disabled focusability and independent cancelable value/open transactions retain source behavior; no query input or filtering is invented. Portal direction and theme are supplied on the actual Content element in the adapter.",
    variants={
        "size": {"prop": "size", "attribute": "data-size", "values": ["sm", "default"]},
        "multiple": {"prop": "multiple", "valueShape": "array"},
        "readonly": {"prop": "readOnly"},
        "disabled": {"prop": "disabled"},
    },
    measurements=[
        {
            "sourceNodeId": "2270:2535",
            "observed": "32px native trigger/10px corners;2270:2536 list10px corners/4px inset.",
            "decision": "Fluid width and actual inner List ownership, smaller28px explicit role; source Positioner/scroll geometry retained.",
        }
    ],
)

add_tokens(
    "combobox",
    {
        "height": dim(
            observed("combobox", "2216:1864", "height"), "Native32px input group."
        ),
        "radius": dim(
            observed("combobox", "1962:1131", "cornerRadius.0"),
            "Native10px popup corner.",
        ),
        "chipHeight": dim(
            24, "Chosen chip height within native32px frame with4px insets."
        ),
        "chipGap": dim(4, "Chosen wrapping chip gap."),
        "chipRadius": dim(
            6, "Chosen compact token corner consistent with24px compact actions."
        ),
        "inputMinimum": dim(64, "Actual source min-w-16 for chip input."),
        "listHeight": dim(
            252,
            "Native large-list specimen bounded extent; available source collision space further constrains popup.",
        ),
    },
)


def combo_html(
    open=True,
    selected=False,
    empty=False,
    multiple=False,
    invalid=False,
    readonly=False,
    disabled=False,
    rtl=False,
):
    if multiple:
        control = (
            '<div data-slot="combobox-chips" role="toolbar" aria-label="Selected fruits"><div data-slot="combobox-chip" aria-label="Apple">Apple<button data-part="combobox-chip-remove" type="button" aria-label="Remove Apple" tabindex="0">Remove</button></div><input data-slot="combobox-chip-input" id="search-fruit" aria-labelledby="search-fruit-label" role="combobox" aria-autocomplete="list" aria-expanded="'
            + str(open).lower()
            + '"'
            + (' aria-controls="fruit-list"' if open else "")
            + ' value=""/></div>'
        )
    else:
        control = (
            '<div data-slot="input-group" class="cn-combobox-input" role="group"><input data-slot="input-group-control" class="cn-input-group-input" id="search-fruit" aria-labelledby="search-fruit-label" type="text" role="combobox" aria-autocomplete="list" aria-expanded="'
            + str(open).lower()
            + '"'
            + (' aria-controls="fruit-list"' if open else "")
            + (' aria-activedescendant="fruit-banana"' if open and not empty else "")
            + ' aria-describedby="fruit-help'
            + (" fruit-error" if invalid else "")
            + '"'
            + (' aria-invalid="true"' if invalid else "")
            + (" readonly" if readonly else "")
            + (" disabled" if disabled else "")
            + ' value="'
            + ("Apple" if selected else "")
            + '"/><div data-slot="input-group-addon" data-align="inline-end"></div><button data-slot="combobox-trigger" type="button" tabindex="0" aria-label="Show fruit options" aria-haspopup="listbox" aria-expanded="'
            + str(open).lower()
            + '"'
            + (' aria-controls="fruit-list"' if open else "")
            + ">Show options"
            + ICON
            + "</button>"
            + (
                '<button type="button" data-part="combobox-clear" tabindex="0" aria-label="Clear fruit selection">Clear</button>'
                if selected
                else ""
            )
            + "</div>"
        )
    listcontent = (
        ""
        if empty
        else '<div data-slot="combobox-group" role="group" aria-labelledby="fruit-group-label"><div data-slot="combobox-label" id="fruit-group-label" aria-hidden="true">Fruit options</div>'
        + "".join(
            '<div data-slot="combobox-item" role="option" id="fruit-'
            + v.lower()
            + '" aria-selected="'
            + str(selected and v == "Apple").lower()
            + '"'
            + (' data-highlighted=""' if v == "Banana" else "")
            + (' aria-disabled="true"' if v == "Unavailable" else "")
            + ">"
            + v
            + (
                '<span class="cn-combobox-item-indicator">' + CHECK + "</span>"
                if selected and v == "Apple"
                else ""
            )
            + "</div>"
            for v in ["Apple", "Banana", "Unavailable"]
        )
        + '</div><div data-slot="combobox-separator" role="presentation"></div>'
    )
    popup = (
        '<div data-slot="combobox-content" class="cn-menu-target" role="presentation" dir="'
        + ("rtl" if rtl else "ltr")
        + '" style="--available-width:320px;--available-height:400px;--anchor-width:256px"><div data-slot="combobox-list" role="listbox" aria-label="Fruit options" id="fruit-list"'
        + (' aria-multiselectable="true"' if multiple else "")
        + ">"
        + listcontent
        + "</div></div>"
        if open
        else ""
    )
    empty_status = (
        '<div data-slot="combobox-empty" role="status" aria-live="polite" aria-atomic="true">'
        + ("No fruits found." if empty else "")
        + "</div>"
    )
    popup = popup.replace(
        '><div data-slot="combobox-list"',
        ">" + empty_status + '<div data-slot="combobox-list"',
        1,
    )
    return (
        '<label id="search-fruit-label" for="search-fruit">'
        + ("Multiple fruits" if multiple else "Search fruit")
        + "</label>"
        + control
        + '<p id="fruit-help">Type to filter available fruits.</p>'
        + ('<p id="fruit-error">Choose a listed fruit.</p>' if invalid else "")
        + popup
    )


combo_parts = {
    "root": controller(
        "Combobox",
        "Direct Root alias owns value/query/highlight/open; it does not create a wrapper DOM.",
    ),
    "input-frame": part(
        "ComboboxInput",
        ".cn-combobox-input",
        "Actual InputGroup wrapper; not the native text input.",
    ),
    "input": part(
        "ComboboxInput",
        '.cn-combobox-input input[data-slot="input-group-control"]',
        "Actual primitive Input renders InputGroupInput; real slot belongs delegated InputGroup.",
    ),
    "trigger": part(
        "ComboboxTrigger",
        '[data-slot="combobox-trigger"]',
        "Explicit exported Trigger with chosen visible/accessible name; automatic icon trigger is not falsely renamed.",
    ),
    "clear": part(
        "ComboboxInput",
        '[data-part="combobox-clear"]',
        "Named BaseUI Primitive.Clear composition because private shadcn Clear wrapper is not exported.",
        "caller composition",
    ),
    "popup": part(
        "ComboboxContent",
        '[data-slot="combobox-content"]',
        "Actual Popup is presentation for outside-input usage; query focus remains input.",
    ),
    "list": part(
        "ComboboxList",
        '[data-slot="combobox-list"]',
        "Actual listbox/active-descendant context.",
    ),
    "item": part(
        "ComboboxItem",
        '[data-slot="combobox-item"]',
        "Actual option; highlight distinct from selected commit.",
    ),
    "indicator": part(
        "ComboboxItem",
        ".cn-combobox-item-indicator",
        "Actual private selected indicator.",
    ),
    "group": part(
        "ComboboxGroup", '[data-slot="combobox-group"]', "Actual source Group."
    ),
    "label": part(
        "ComboboxLabel",
        '[data-slot="combobox-label"]',
        "Actual GroupLabel, not input field label.",
    ),
    "empty": part(
        "ComboboxEmpty",
        '[data-slot="combobox-empty"]',
        "Actual polite no-results output.",
    ),
    "separator": part(
        "ComboboxSeparator",
        '[data-slot="combobox-separator"]',
        "Actual source separator.",
    ),
    "chips": part(
        "ComboboxChips",
        '[data-slot="combobox-chips"]',
        "Actual multiple-value wrapping container.",
    ),
    "chip": part(
        "ComboboxChip",
        '[data-slot="combobox-chip"]',
        "Actual selected token with source keyboard behavior.",
    ),
    "chip-input": part(
        "ComboboxChipsInput",
        '[data-slot="combobox-chip-input"]',
        "Actual second-instance native combobox input in multiple mode.",
    ),
    "chip-remove": part(
        "ComboboxChip",
        '[data-part="combobox-chip-remove"]',
        "Named BaseUI Primitive.ChipRemove composed with showRemove=false.",
        "caller composition",
    ),
    "value": controller(
        "ComboboxValue",
        "Context value renderer has no promised stable styled DOM; public value API remains source-bound.",
    ),
    "collection": controller(
        "ComboboxCollection",
        "Collection data renderer/context; no fabricated DOM collection part.",
    ),
    "anchor": controller(
        "useComboboxAnchor",
        "Exported React ref hook for a real chosen Positioner anchor; not a DOM part.",
    ),
}
author(
    "combobox",
    parts=combo_parts,
    css="""@import url("../dropdown-menu/layout.css");
@import url("../input-group/layout.css");
.cn-combobox-input{min-block-size:var(--ui-combobox-height);max-inline-size:100%;}
[data-slot="combobox-trigger"],[data-part="combobox-clear"],[data-part="combobox-chip-remove"]{box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;gap:4px;min-block-size:24px;padding:0 4px;border:0;border-radius:var(--ui-combobox-chip-radius);background:transparent;color:inherit;font-family:inherit;font-size:12px;line-height:16px;white-space:nowrap;}
[data-slot="combobox-trigger"] svg,[data-slot="combobox-item"] svg{inline-size:16px;block-size:16px;}
[data-slot="combobox-trigger"]:focus-visible,[data-part="combobox-clear"]:focus-visible,[data-part="combobox-chip-remove"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="combobox-content"]{border-radius:var(--ui-combobox-radius);min-inline-size:min(var(--anchor-width),var(--ui-menu-maximum-width),var(--available-width));}
[data-slot="combobox-list"]{max-block-size:var(--ui-combobox-list-height);overflow-y:auto;overscroll-behavior:contain;}
[data-slot="combobox-item"]{position:relative;display:flex;align-items:center;gap:8px;min-block-size:28px;padding:4px 8px;box-sizing:border-box;outline:none;overflow-wrap:anywhere;}
[data-slot="combobox-item"][data-highlighted]{border-radius:4px;background:var(--ui-color-muted);}
[data-slot="combobox-item"][aria-disabled="true"]{opacity:0.5;pointer-events:none;}
.cn-combobox-item-indicator{display:flex;align-items:center;margin-inline-start:auto;}
[data-slot="combobox-label"]{padding:4px 8px;color:var(--ui-color-muted-foreground);font-size:12px;line-height:16px;}
[data-slot="combobox-empty"]{padding:12px 8px;color:var(--ui-color-muted-foreground);}
[data-slot="combobox-empty"]:empty{padding:0;}
[data-slot="combobox-separator"]{block-size:var(--ui-border-width);margin-block:4px;background:var(--ui-color-border);}
[data-slot="combobox-chips"]{box-sizing:border-box;display:flex;flex-wrap:wrap;align-items:center;gap:var(--ui-combobox-chip-gap);min-block-size:var(--ui-combobox-height);max-inline-size:100%;padding:3px;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-combobox-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="combobox-chip"]{display:inline-flex;align-items:center;gap:var(--ui-combobox-chip-gap);min-block-size:var(--ui-combobox-chip-height);padding-inline:6px;border-radius:var(--ui-combobox-chip-radius);background:var(--ui-color-muted);}
[data-slot="combobox-chip-input"]{min-inline-size:var(--ui-combobox-input-minimum);inline-size:64px;flex:1;min-block-size:24px;padding:0 4px;border:0;background:transparent;color:inherit;font:inherit;outline:none;}
""",
    stories=[
        story("open-highlighted", combo_html()),
        story("selected-clear", combo_html(selected=True)),
        story("closed", combo_html(False)),
        story("empty", combo_html(empty=True)),
        story("multiple-chips", combo_html(multiple=True)),
        story("error", combo_html(invalid=True)),
        story("readonly", combo_html(readonly=True)),
        story("disabled", combo_html(False, disabled=True)),
        story("rtl", combo_html(rtl=True)),
        story(
            "named-trigger-focus",
            combo_html(),
            steps=[{"action": "focus", "part": "trigger", "keyboard": True}],
        ),
        story(
            "named-clear-focus",
            combo_html(selected=True),
            steps=[{"action": "focus", "part": "clear", "keyboard": True}],
        ),
        story(
            "named-remove-focus",
            combo_html(multiple=True),
            steps=[{"action": "focus", "part": "chip-remove", "keyboard": True}],
        ),
    ],
    default=combo_html(invalid=True),
    runtime={
        "--anchor-width": {
            "source": "BaseUI Combobox.Positioner measured chosen anchor",
            "purpose": "Minimum popup size follows actual field/chips anchor while available width bounds it.",
        },
        "--available-width": {
            "source": "BaseUI Combobox.Positioner collision geometry",
            "purpose": "Popup remains bounded in a narrow viewport.",
        },
    },
    layout="ComboboxInput wraps InputGroup; its actual native input slot is input-group-control, not an invented combobox-input. Source defaults showTrigger=true/showClear=false, but this reference deliberately composes named exported Trigger and named BaseUI Clear/ChipRemove with tabIndex0 and showTrigger/showClear/showRemove disabled, because private icon-only wrappers offer no instance label prop. These helpers are transparent caller compositions, not new shadcn exports. Native input/chips frames are32px with10px corners; source popup10px corner/4px inset, standard28px minimum rows. Chosen24px chips/6px corners/4px gaps wrap and remain usable at320px. Shared popup surface/InputGroup styles are explicit transitive dependencies; actual SourceList/option/chip/clear styles remain family-specific. Query highlight and selection/open callbacks stay distinct; source native editing, closed-Escape clear, source no-results and filtering rules are preserved. Open dismissal may reset query to the current selected label; only closed Escape performs the separate selected-value clear transaction. Static fixtures keep primitive roles/active-descendant IDs, with Root/Value/Collection/hook context ownership separate from DOM anatomy. Explicit aria-labelledby points to the real native label because source open-state outside hiding can otherwise remove the implicit HTML-label accessible name; a meaningful error text is linked to the input; The reference passes disabled to both Root and ComboboxInput because the wrapper default disabled=false is passed to its rendered InputGroupInput and can otherwise leave the native input enabled despite the Root lock; readOnly and selected arrays retain source behavior. Portal dir/theme and optional chips anchor belong the real Content/Positioner composition, never native specimen coordinates.",
    measurements=[
        {
            "sourceNodeId": "2216:1864",
            "observed": "32px input group/10px corners;1962:1131 popup10px/4px inset;2216:5335 chips32px.",
            "decision": "Fluid width, explicit named auxiliary actions, chosen wrapping24px tokens and actual input-group DOM slot.",
        }
    ],
    variants={
        "multiple": {"prop": "multiple", "valueShape": "array"},
        "query": {
            "source": "inputValue/onInputValueChange distinct from selected value"
        },
        "namedAuxiliaryActions": {
            "callerProps": [
                "showTrigger=false",
                "showClear=false",
                "showRemove=false",
                "tabIndex=0",
            ]
        },
    },
)

add_tokens(
    "command",
    {
        "radius": dim(
            observed("command", "2124:4454", "cornerRadius.0"),
            "Native14px command frame.",
        ),
        "inset": dim(4, "Native4px command frame inset."),
        "listHeight": dim(
            300,
            "Chosen scrollable command result maximum, not specimen dataset height.",
        ),
        "itemHeight": dim(28, "Native command-row role, content may grow."),
        "inputHeight": dim(
            36,
            "Chosen command search extent consistent with readable native command search.",
        ),
        "gap": dim(8, "Chosen command icon/text spacing."),
        "dialogWidth": dim(
            384,
            "Native command specimen width becomes maximum for the palette; viewport still bounds it.",
        ),
    },
)


def command_html(empty=False, dialog=False, highlighted="save", checked=False):
    input = (
        '<div data-slot="command-input-wrapper"><div data-slot="input-group" class="cn-command-input-group"><input data-slot="command-input" id="command-query" aria-labelledby="command-input-label" type="text" role="combobox" aria-autocomplete="list" aria-expanded="true" aria-controls="command-list"'
        + (' aria-activedescendant="command-' + highlighted + '"' if not empty else "")
        + ' aria-label="Report commands"/><div data-slot="input-group-addon" data-align="inline-start">'
        + ICON
        + "</div></div></div>"
    )
    rows = (
        '<div data-slot="command-empty"><span role="status">No commands found.</span></div>'
        if empty
        else '<div data-slot="command-group" role="presentation"><div cmdk-group-heading="" id="command-group-label">Report actions</div><div role="group" aria-labelledby="command-group-label">'
        + "".join(
            '<div data-slot="command-item" role="option" id="command-'
            + v
            + '" aria-selected="'
            + str(v == highlighted).lower()
            + '" data-selected="'
            + str(v == highlighted).lower()
            + '" aria-disabled="'
            + str(v == "unavailable").lower()
            + '" data-disabled="'
            + str(v == "unavailable").lower()
            + '"'
            + (' data-checked="true"' if checked and v == "export" else "")
            + ">"
            + label
            + (
                '<span data-slot="command-shortcut" aria-hidden="true">⌘S</span>'
                if v == "save"
                else ""
            )
            + '<svg class="cn-command-item-indicator" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4 10-10" fill="none" stroke="currentColor"/></svg></div>'
            for v, label in [
                ("save", "Save report"),
                ("export", "Export report"),
                ("unavailable", "Unavailable command"),
            ]
        )
        + '</div></div><div data-slot="command-separator" role="separator"></div>'
    )
    command = (
        '<div data-slot="command" cmdk-root="" tabindex="-1"><label cmdk-label="" id="command-input-label" for="command-query" style="position:absolute;inline-size:1px;block-size:1px;margin:-1px;overflow:hidden;clip:rect(0,0,0,0)">Report commands</label>'
        + input
        + '<div data-slot="command-list" role="listbox" id="command-list" aria-label="Suggestions">'
        + rows
        + "</div></div>"
    )
    if dialog:
        command = (
            '<div data-slot="dialog-overlay"></div><div data-slot="dialog-header" class="sr-only"><h2 data-slot="dialog-title" id="palette-title">Report command palette</h2><p data-slot="dialog-description" id="palette-help">Search for a report command.</p></div><div data-slot="dialog-content" class="cn-command-dialog" role="dialog" tabindex="-1" aria-labelledby="palette-title" aria-describedby="palette-help">'
            + command
            + '<button data-slot="dialog-close" class="cn-button cn-button-variant-ghost cn-button-size-icon-sm cn-dialog-close" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18" stroke="currentColor"/></svg><span class="sr-only">Close</span></button></div>'
        )
    return command


command_parts = {
    "root": part(
        "Command",
        '[data-slot="command"]',
        "Actual cmdk Root; value is active highlight, not execution.",
    ),
    "input-label": part(
        "Command",
        "[cmdk-label]",
        "Actual private cmdk visually hidden native label registered by Root label prop.",
        "private source child",
    ),
    "input-wrapper": part(
        "CommandInput",
        '[data-slot="command-input-wrapper"]',
        "Actual private search wrapper.",
    ),
    "input-group": part(
        "CommandInput",
        ".cn-command-input-group",
        "Actual delegated InputGroup; no invented standalone search DOM.",
    ),
    "input": part(
        "CommandInput",
        '[data-slot="command-input"]',
        "Actual native cmdk Input with virtual active descendant.",
    ),
    "list": part(
        "CommandList", '[data-slot="command-list"]', "Actual List role listbox."
    ),
    "group": part(
        "CommandGroup",
        '[data-slot="command-group"]',
        "Actual cmdk Group outer presentation wrapper.",
    ),
    "group-heading": part(
        "CommandGroup",
        "[cmdk-group-heading]",
        "Actual private cmdk heading, not an exported shadcn part.",
        "private source child",
    ),
    "item": part(
        "CommandItem",
        '[data-slot="command-item"]',
        "Actual command option; onSelect is action invocation.",
    ),
    "indicator": part(
        "CommandItem",
        ".cn-command-item-indicator",
        "Actual private Check glyph; data-checked is optional caller indication, distinct from active highlight.",
    ),
    "empty": part(
        "CommandEmpty",
        '[data-slot="command-empty"]',
        "Actual empty wrapper; chosen status child announces no results.",
    ),
    "separator": part(
        "CommandSeparator",
        '[data-slot="command-separator"]',
        "Actual source separator.",
    ),
    "shortcut": part(
        "CommandShortcut",
        '[data-slot="command-shortcut"]',
        "Displayed hint only; no keyboard registration.",
    ),
    "dialog": controller(
        "CommandDialog",
        "Source composes BaseUI Dialog Root, title/description siblings and actual DialogContent; own modal API is delegated.",
    ),
    "dialog-popup": part(
        "CommandDialog",
        '[data-slot="dialog-content"].cn-command-dialog',
        "Actual DialogContent with caller source command-specific className.",
    ),
    "dialog-header": part(
        "CommandDialog",
        '[data-slot="dialog-header"].sr-only',
        "Source visually hidden title/description siblings outside Popup; actual registered IDs supply name/help.",
        "private delegated Dialog parts",
    ),
}
author(
    "command",
    parts=command_parts,
    css="""@import url("../dialog/layout.css");
@import url("../input-group/layout.css");
[data-slot="command"]{box-sizing:border-box;display:flex;flex-direction:column;min-inline-size:0;max-inline-size:100%;overflow:hidden;padding:var(--ui-command-inset);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-command-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="command-input-wrapper"]{padding:4px;}
.cn-command-input-group{min-block-size:var(--ui-command-input-height);flex-wrap:nowrap;}
[data-slot="command-input"]{box-sizing:border-box;flex:1;inline-size:0;min-inline-size:0;min-block-size:calc(var(--ui-command-input-height) - 2*var(--ui-border-width));padding:0 8px;border:0;background:transparent;color:inherit;font:inherit;outline:none;}
[data-slot="command-list"]{min-block-size:0;max-block-size:var(--ui-command-list-height);overflow-x:hidden;overflow-y:auto;}
[data-slot="command-item"]{box-sizing:border-box;display:flex;align-items:center;gap:var(--ui-command-gap);min-block-size:var(--ui-command-item-height);padding:4px 8px;border-radius:4px;outline:none;cursor:default;user-select:none;}
[data-slot="command-item"][data-selected="true"]{background:var(--ui-color-muted);}
[data-slot="command-item"][data-disabled="true"]{opacity:0.5;pointer-events:none;}
[data-slot="command-group"] [cmdk-group-heading]{padding:4px 8px;color:var(--ui-color-muted-foreground);font-size:12px;line-height:16px;}
[data-slot="command-empty"]{padding:24px 8px;text-align:center;color:var(--ui-color-muted-foreground);}
[data-slot="command-separator"]{block-size:var(--ui-border-width);margin-block:4px;background:var(--ui-color-border);}
[data-slot="command-shortcut"]{margin-inline-start:auto;color:var(--ui-color-muted-foreground);font-size:12px;line-height:16px;}
.cn-command-item-indicator{inline-size:16px;block-size:16px;margin-inline-start:auto;opacity:0;}
[data-slot="command-item"][data-checked="true"] .cn-command-item-indicator{opacity:1;}
[data-slot="command-item"]:has([data-slot="command-shortcut"]) .cn-command-item-indicator{display:none;}
[data-slot="dialog-content"].cn-command-dialog{inset-block-start:33.333%;inset-inline-start:auto;left:50%;transform:translate(-50%,0);max-inline-size:var(--ui-command-dialog-width);padding:0;gap:0;}
[data-slot="dialog-content"].cn-command-dialog>[data-slot="command"]{border:0;}
[data-slot="dialog-content"].cn-command-dialog [data-slot="command-input"]{padding-right:40px;}
[data-slot="dialog-header"].sr-only{position:absolute;inline-size:1px;block-size:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0;}
""",
    stories=[
        story("inline", command_html()),
        story("export-highlight", command_html(highlighted="export")),
        story("empty", command_html(empty=True)),
        story("optional-checked-indicator", command_html(checked=True)),
        story("dialog-palette", command_html(dialog=True)),
        story(
            "input-keyboard-focus",
            command_html(),
            steps=[{"action": "focus", "part": "input", "keyboard": True}],
        ),
    ],
    default=command_html(),
    layout="Command is cmdk, not a Menu or selected-value picker: Input query, active option highlight and Item onSelect execution remain distinct. Native command frame14px corners/4px inset are retained with explicit28px minimum row,36px search role,300px scroll maximum and384px palette maximum. Actual Input wraps InputGroup and addon; its command-input slot needs explicit flex:1 and nowrap on that delegated group, because generic InputGroup control-slot rules do not target cmdk Input. This preserves the chosen36px search row rather than wrapping the glyph onto a second row. List is listbox, Item is option, and cmdk Group heading selector is a stable upstream DOM attribute rather than a source-node identity. Highlight uses actual data-selected; optional caller data-checked check glyph is separate and source shortcut presence hides the glyph. No keyboard binding is created by shortcut text. The source CommandDialog places registered title/description siblings before Popup; this reference mounts on opening/unmounts after close completion, hides only that header visually and preserves its actual naming IDs. Modal focus/close/cancellation remain delegated to Dialog; command-specific popup has zero inset and one-third physical centered placement, with narrow viewport bounded by Dialog. The explicitly enabled Close button retains its delegated physical-right placement, so the search input reserves40px physical-right padding in both text directions. Theme and direction are application document context in this adapter because CommandDialog exposes className but no Popup dir/data-theme prop; leading CSS remains component-owned and source-independent. No fake aria-modal attribute or invented Root disabled/value veto is added. No-results text is an explicit readable status, and caller chooses to close palette after execution.",
    variants={
        "query": {"source": "CommandInput value/onValueChange"},
        "highlight": {"source": "Command value/onValueChange"},
        "invocation": {"source": "CommandItem onSelect"},
        "palette": {"source": "CommandDialog delegates Dialog open lifecycle"},
    },
    measurements=[
        {
            "sourceNodeId": "2124:4454",
            "observed": "384px native command specimen width,14px corners,4px inset.",
            "decision": "Width becomes responsive palette maximum; source cmdk semantics and real delegated Dialog placement/focus, explicit row/search/scroll extents.",
        }
    ],
)
