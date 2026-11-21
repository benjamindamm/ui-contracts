"""Local-date calendar and Popover recipe with real DayPicker identities."""

import calendar
from semantic_author import *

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


def part(decl, selector, description, ownership="actual Calendar/DayPicker output"):
    return dict(
        kind="element",
        declaration=decl,
        selector=selector,
        description=description,
        ownership=ownership,
    )


def story(name, html, steps=None):
    return dict(
        id=name,
        name=name.replace("-", " ").capitalize(),
        inputs={},
        visualState="default",
        fixture={"html": html},
        steps=steps or [],
        expectation="Finite actual DayPicker classes/attributes and local dates; real focus-ref repair and native selection are checked in the target separately.",
    )


ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14 6-6 6 6 6" fill="none" stroke="currentColor"/></svg>'
add_tokens(
    "calendar",
    dict(
        cellSize=dim(
            observed("calendar", "1906:2250", "width"),
            "Native default day38px; preferred finite recipe, not sample calendar width.",
        ),
        cellSm=dim(
            observed("calendar", "1901:1738", "width"), "Native compact day28px."
        ),
        cellLg=dim(
            observed("calendar", "1906:2298", "width"),
            "Native large day48px; caller may need horizontal space.",
        ),
        radius=dim(
            observed("calendar", "1901:1738", "cornerRadius.0"),
            "Native day10px corner.",
        ),
        navigationRadius=dim(
            observed("calendar", "1903:2299", "cornerRadius.0"),
            "Native calendar navigation6px corner.",
        ),
        inset=dim(
            8,
            "Chosen compact calendar inset consistent with native212px compact box and196px seven-day track.",
        ),
        gap=dim(8, "Explicit caption/grid rhythm; no fixed page height."),
        rowGap=dim(4, "Explicit readable week spacing."),
        weekdaySize=dim(12.8, "Pinned source weekday text0.8rem with16px root."),
        captionSize=dim(14, "Pinned label caption text-sm."),
        borderWidth=dim(
            0,
            "Calendar itself is unframed in Popover; caller can frame standalone instance.",
        ),
    ),
)


def calendar_html(
    size="default",
    mode="single",
    dropdown=False,
    week_numbers=False,
    hidden=False,
    noninteractive=False,
    rtl=False,
):
    rows = []
    for week in calendar.Calendar(6).monthdatescalendar(2026, 11):
        cells = []
        if week_numbers:
            cells.append(
                '<td class="rdp-week_number"><div>'
                + str(week[0].isocalendar().week)
                + "</div></td>"
            )
        for day in week:
            n = day.day
            outside = day.month != 11
            disabled = day.month == 11 and n == 13
            today = day.month == 11 and n == 21
            chosen = day.month == 11 and (
                n == 12 if mode == "single" else n in [14, 15, 16]
            )
            start = mode == "range" and n == 14 and not outside
            end = mode == "range" and n == 16 and not outside
            middle = mode == "range" and n == 15 and not outside
            classes = (
                ["rdp-day"]
                + (["rdp-outside"] if outside else [])
                + (["rdp-disabled"] if disabled else [])
                + (["rdp-today"] if today else [])
                + (["rdp-selected"] if chosen else [])
                + (["rdp-range_start"] if start else [])
                + (["rdp-range_end"] if end else [])
                + (["rdp-range_middle"] if middle else [])
                + (["rdp-hidden"] if hidden and n == 18 and not outside else [])
            )
            attrs = (' aria-selected="true"' if chosen else "") + (
                ' data-selected="true"' if chosen else ""
            )
            label = (
                day.strftime("%A, %B ")
                + str(n)
                + day.strftime(", %Y")
                + (", selected" if chosen else "")
            )
            button = (
                ("<span>" + str(n) + "</span>")
                if noninteractive
                else '<button type="button" data-slot="button" class="cn-calendar-day-button rdp-day" data-day="'
                + str(day.month)
                + "/"
                + str(n)
                + '/2026" data-selected-single="'
                + str(chosen and mode == "single").lower()
                + '" data-range-start="'
                + str(start).lower()
                + '" data-range-end="'
                + str(end).lower()
                + '" data-range-middle="'
                + str(middle).lower()
                + '" tabindex="'
                + ("0" if n == 12 and not outside else "-1")
                + '" aria-label="'
                + label
                + '"'
                + (" disabled" if disabled else "")
                + ">"
                + str(n)
                + "</button>"
            )
            cells.append(
                '<td role="gridcell" class="'
                + " ".join(classes)
                + '"'
                + attrs
                + ">"
                + button
                + "</td>"
            )
        rows.append('<tr class="rdp-week">' + "".join(cells) + "</tr>")
    weekdays = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    header = (
        '<tr class="rdp-weekdays">'
        + (
            '<th class="rdp-week_number_header" scope="col">Week</th>'
            if week_numbers
            else ""
        )
        + "".join(
            '<th class="rdp-weekday" scope="col">' + x + "</th>" for x in weekdays
        )
        + "</tr>"
    )
    caption = (
        (
            '<div class="rdp-dropdowns"><span class="rdp-dropdown_root"><select class="rdp-dropdown" aria-label="Choose the month"><option>November</option><option>December</option></select><span class="cn-calendar-caption-label" aria-hidden="true">Nov'
            + ICON
            + "</span></span></div>"
        )
        if dropdown
        else '<span class="cn-calendar-caption rdp-caption_label" aria-live="polite">November 2026</span>'
    )
    return (
        '<div data-slot="calendar" data-calendar-size="'
        + size
        + '" class="cn-calendar rdp-root" aria-label="Delivery date calendar" dir="'
        + ("rtl" if rtl else "ltr")
        + '"><div class="rdp-months"><nav class="rdp-nav" aria-label="Calendar navigation"><button type="button" class="rdp-button_previous" aria-label="Go to the Previous Month" aria-disabled="true" tabindex="-1">'
        + ICON
        + '</button><button type="button" class="rdp-button_next" aria-label="Go to the Next Month">'
        + ICON
        + '</button></nav><div class="rdp-month"><div class="rdp-month_caption">'
        + caption
        + '</div><table class="rdp-month_grid" role="grid" aria-label="November 2026"><thead>'
        + header
        + '</thead><tbody class="rdp-weeks">'
        + "".join(rows)
        + '</tbody></table></div></div><div class="rdp-footer" role="status" aria-live="polite">'
        + ("Choose a start and end date" if mode == "range" else "November 12th, 2026")
        + "</div></div>"
    )


parts = {
    k: part("Calendar", sel, desc)
    for k, sel, desc in [
        ("calendar", '[data-slot="calendar"]', "Named local-date calendar root"),
        ("months", ".rdp-months", "One or more month layout container"),
        ("month", ".rdp-month", "Independent displayed month"),
        ("navigation", ".rdp-nav", "Month navigation landmark"),
        ("previous", ".rdp-button_previous", "Native previous-month boundary control"),
        ("next", ".rdp-button_next", "Native next-month boundary control"),
        ("month-caption", ".rdp-month_caption", "Caption layout container"),
        ("caption-label", ".rdp-caption_label", "Live displayed-month label"),
        ("grid", ".rdp-month_grid", "Named native month table/grid"),
        ("weekday-row", ".rdp-weekdays", "Weekday header row"),
        ("weekday", ".rdp-weekday", "Column weekday heading"),
        ("weeks", ".rdp-weeks", "Month body"),
        ("week", ".rdp-week", "Seven-day row"),
        (
            "day-cell",
            "td.rdp-day",
            "Date gridcell with real selection/modifier classes",
        ),
        ("footer", ".rdp-footer", "Polite primitive status footer"),
        ("dropdowns", ".rdp-dropdowns", "Optional caption dropdown layout"),
        (
            "dropdown-root",
            ".rdp-dropdown_root",
            "Native select with visible label overlay",
        ),
        ("dropdown", ".rdp-dropdown", "Actual accessible month select"),
        (
            "dropdown-label",
            ".cn-calendar-caption-label",
            "Decorative select display label",
        ),
        (
            "week-number-header",
            ".rdp-week_number_header",
            "Optional week-number column header",
        ),
        ("week-number", ".rdp-week_number", "Optional week number cell"),
    ]
}
parts["day-button"] = part(
    "CalendarDayButton",
    ".cn-calendar-day-button",
    "Exported source Button with local-date label and modifiers; explicit attached-ref adapter repairs source focus omission",
)
css = """
@import url(../button/layout.css);
[data-slot="calendar"]{--cell-size:var(--ui-calendar-cell-size);--cell-radius:var(--ui-calendar-radius);box-sizing:border-box;inline-size:max-content;max-inline-size:100%;padding:var(--ui-calendar-inset);border:var(--ui-calendar-border-width) solid var(--ui-color-border);border-radius:var(--ui-calendar-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="calendar"][data-calendar-size="sm"]{--cell-size:var(--ui-calendar-cell-sm);}
[data-slot="calendar"][data-calendar-size="lg"]{--cell-size:var(--ui-calendar-cell-lg);}
.rdp-months{position:relative;display:flex;flex-wrap:wrap;gap:var(--ui-calendar-gap);}
.rdp-month{display:flex;flex-direction:column;gap:var(--ui-calendar-gap);min-inline-size:0;}
.rdp-nav{position:absolute;inset-inline:0;top:0;display:flex;justify-content:space-between;gap:4px;pointer-events:none;}
.rdp-button_previous,.rdp-button_next{box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;inline-size:var(--cell-size);block-size:var(--cell-size);min-block-size:0;padding:0;border:0;border-radius:var(--ui-calendar-navigation-radius);background:transparent;color:inherit;pointer-events:auto;}
.rdp-button_previous svg,.rdp-button_next svg{inline-size:16px;block-size:16px;}
[data-slot="calendar"][dir="rtl"] .rdp-button_previous svg,[data-slot="calendar"][dir="rtl"] .rdp-button_next svg{transform:rotate(180deg);}
.rdp-button_previous[aria-disabled="true"],.rdp-button_next[aria-disabled="true"]{opacity:.5;}
.rdp-month_caption{display:flex;align-items:center;justify-content:center;min-block-size:var(--cell-size);padding-inline:var(--cell-size);}
.rdp-caption_label,.rdp-dropdowns{font-size:var(--ui-calendar-caption-size);font-weight:var(--ui-font-weight-medium);}
.rdp-month_grid{table-layout:fixed;border-collapse:collapse;inline-size:calc(7*var(--cell-size));}
.rdp-weekday{block-size:20px;inline-size:var(--cell-size);padding:0;text-align:center;color:var(--ui-color-muted-foreground);font-size:var(--ui-calendar-weekday-size);font-weight:var(--ui-font-weight-normal);}
.rdp-week{height:calc(var(--cell-size) + var(--ui-calendar-row-gap));}
td.rdp-day{box-sizing:border-box;inline-size:var(--cell-size);block-size:var(--cell-size);padding:0;text-align:center;}
.cn-calendar-day-button{box-sizing:border-box;display:flex;align-items:center;justify-content:center;inline-size:var(--cell-size);block-size:var(--cell-size);min-inline-size:0;min-block-size:0;padding:0;border:0;border-radius:var(--cell-radius);background:transparent;color:inherit;font:inherit;font-weight:var(--ui-font-weight-normal);line-height:1;}
.cn-calendar-day-button:hover,.rdp-today>.cn-calendar-day-button{background:var(--ui-color-muted);}
.cn-calendar-day-button[data-selected-single="true"],.cn-calendar-day-button[data-range-start="true"],.cn-calendar-day-button[data-range-end="true"]{background:var(--ui-color-primary);color:var(--ui-color-primary-foreground);}
.rdp-range_middle,.rdp-range_start,.rdp-range_end{background:var(--ui-color-muted);}
.rdp-range_middle>.cn-calendar-day-button{border-radius:0;background:var(--ui-color-muted);}
.rdp-range_start{border-start-start-radius:var(--cell-radius);border-end-start-radius:var(--cell-radius);}
.rdp-range_end{border-start-end-radius:var(--cell-radius);border-end-end-radius:var(--cell-radius);}
.rdp-outside{color:var(--ui-color-muted-foreground);}
.rdp-disabled>.cn-calendar-day-button{opacity:.5;}
.rdp-hidden{visibility:hidden;}
.cn-calendar-day-button:focus-visible,.rdp-button_previous:focus-visible,.rdp-button_next:focus-visible,.rdp-dropdown:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);position:relative;z-index:1;}
.rdp-footer{margin-block-start:var(--ui-calendar-gap);max-inline-size:calc(7*var(--cell-size));overflow-wrap:anywhere;color:var(--ui-color-muted-foreground);}
.rdp-dropdowns{display:flex;align-items:center;justify-content:center;gap:6px;}
.rdp-dropdown_root{position:relative;border-radius:var(--cell-radius);}
.rdp-dropdown{position:absolute;inset:0;inline-size:100%;opacity:0;}
.cn-calendar-caption-label{display:flex;align-items:center;gap:4px;pointer-events:none;}
.cn-calendar-caption-label svg{inline-size:14px;block-size:14px;}
.rdp-week_number_header,.rdp-week_number{inline-size:var(--cell-size);text-align:center;color:var(--ui-color-muted-foreground);font-size:var(--ui-calendar-weekday-size);}
"""
author(
    "calendar",
    parts=parts,
    css=css,
    stories=[
        story("single-default", calendar_html()),
        story("compact", calendar_html("sm")),
        story(
            "one-month-bounds",
            calendar_html().replace(
                'class="rdp-button_next"',
                'class="rdp-button_next" aria-disabled="true" tabindex="-1"',
            ),
        ),
        story("large", calendar_html("lg")),
        story("range-start-middle-end", calendar_html(mode="range")),
        story("caption-dropdown", calendar_html(dropdown=True)),
        story("week-numbers", calendar_html(week_numbers=True)),
        story("hidden-date", calendar_html(hidden=True)),
        story("noninteractive", calendar_html(noninteractive=True)),
        story("rtl", calendar_html(rtl=True)),
        story(
            "day-keyboard-focus",
            calendar_html(),
            [{"action": "focus", "part": "day-button", "index": 11, "keyboard": True}],
        ),
        story(
            "day-hover",
            calendar_html(),
            [{"action": "hover", "part": "day-button", "index": 10}],
        ),
        story(
            "previous-keyboard-focus",
            calendar_html().replace(
                'aria-disabled="true" tabindex="-1"', 'aria-disabled="false"'
            ),
            [{"action": "focus", "part": "previous", "keyboard": True}],
        ),
        story(
            "next-keyboard-focus",
            calendar_html(),
            [{"action": "focus", "part": "next", "keyboard": True}],
        ),
        story(
            "dropdown-keyboard-focus",
            calendar_html(dropdown=True),
            [{"action": "focus", "part": "dropdown", "keyboard": True}],
        ),
    ],
    default=calendar_html(),
    runtime={},
    layout="Stable actual Calendar slot, exported DayButton and DayPicker classNames identify parts, never locale-formatted data-day values or native node IDs. Native38/28/48px day sizes and10px corners remain semantic role tokens; source6px calendar-navigation corner is retained. Default38px cells,8px root inset and explicit week/caption spacing make a reusable intrinsic calendar; compact28px is an explicit data-calendar-size caller attribute, not a new upstream size prop. Calendar Root is unframed by default; a surrounding Popover/Card owns its frame. Optional dropdowns/week numbers and noninteractive mode retain actual source DOM. Native range/today/outside/disabled/hidden/selected states use actual DayPicker modifier classes and exported Button data-range attributes. One roving native day tabstop and an attached-ref components.DayButton reference repair preserve source handlers while fixing the pinned wrapper omission; unchanged raw wrapper remains a negative runtime regression. Date selection, keyboard focus, displayed month and caller validation remain separate. Local dates and meaningful names are explicit reference usage. No fixed specimen dimensions or universal AT claim.",
    measurements=[
        {
            "sourceNodeId": "1906:2250",
            "observed": "Default38px day;1901:1738 compact28px/10px corner;1906:2298 large48px;1903:2299 navigation28px/6px corner.",
            "decision": "Day size and corner retained as semantic roles; intrinsic month width and chosen source-compatible layout replace page coordinates.",
        }
    ],
    variants={
        "density": {
            "attribute": "data-calendar-size",
            "values": ["sm", "default", "lg"],
            "origin": "explicit caller attribute through public rest props",
        },
        "selection": {
            "source": "DayPicker mode and modifiers",
            "values": ["single", "multiple", "range"],
        },
        "state": {
            "source": "DayPicker modifier classNames and native disabled",
            "values": [
                "selected",
                "today",
                "outside",
                "disabled",
                "hidden",
                "range_start",
                "range_middle",
                "range_end",
            ],
        },
    },
)

add_tokens(
    "date-picker",
    dict(
        triggerMin=dim(
            32, "Native date trigger32px minimum; long local date may wrap."
        ),
        gap=dim(8, "Explicit calendar-glyph/text gap."),
    ),
)


def picker_html(open=True, empty=False, disabled=False):
    trigger = (
        '<button data-part="date-picker-trigger" data-slot="button" class="cn-button cn-button-variant-outline" id="date-trigger" type="button" aria-haspopup="dialog" aria-expanded="'
        + str(open).lower()
        + '" aria-describedby="date-help"'
        + (' aria-controls="date-popup"' if open else "")
        + (" disabled" if disabled else "")
        + ">"
        + ("Pick a delivery date" if empty else "Delivery date: November 12th, 2026")
        + "</button>"
    )
    return (
        '<section data-part="date-picker"><p id="date-help">Choose a delivery date. November13 is unavailable. Selecting keeps the picker open.</p>'
        + trigger
        + (
            '<div data-slot="popover-content" data-date-picker-popup role="dialog" id="date-popup" aria-labelledby="date-trigger">'
            + calendar_html("sm")
            + "</div>"
            if open
            else ""
        )
        + "</section>"
    )


author(
    "date-picker",
    parts={
        "composition": part(
            "DatePickerReferenceComposition",
            '[data-part="date-picker"]',
            "Caller recipe boundary; no invented upstream DatePicker root",
            "explicit documented composition",
        ),
        "trigger": part(
            "DatePickerReferenceComposition",
            '[data-part="date-picker-trigger"]',
            "Native Button rendered by actual PopoverTrigger; selected local-date text",
        ),
        "popup": part(
            "DatePickerReferenceComposition",
            '[data-slot="popover-content"]',
            "Actual Popover dialog delegates surface/position/focus behavior",
        ),
        "calendar": part(
            "Calendar",
            '[data-slot="calendar"]',
            "Actual complete Calendar composition with explicit focus-ref repair",
        ),
    },
    css="""@import url(../button/layout.css);@import url(../popover/layout.css);@import url(../calendar/layout.css);
[data-part="date-picker"]{display:flex;flex-direction:column;align-items:flex-start;gap:var(--ui-date-picker-gap);min-inline-size:0;}
[data-part="date-picker-trigger"]{box-sizing:border-box;min-block-size:var(--ui-date-picker-trigger-min);max-inline-size:100%;white-space:normal;text-align:start;}
[data-part="date-picker"]>[data-slot="popover-content"],[data-slot="popover-content"][data-date-picker-popup]{inline-size:max-content;max-inline-size:calc(100vw - 16px);padding:0;}
""",
    stories=[
        story("open-single", picker_html()),
        story("closed-selected", picker_html(False)),
        story("closed-empty", picker_html(False, True)),
        story("disabled-trigger", picker_html(False, disabled=True)),
        story(
            "trigger-keyboard-focus",
            picker_html(False),
            [{"action": "focus", "part": "trigger", "keyboard": True}],
        ),
    ],
    default=picker_html(),
    layout="DatePicker is a documented caller composition, not an invented exported Root. Stable caller data-part marks the recipe and the Button rendered by PopoverTrigger; source Popover slot and Calendar slot delegate exact visual/behavioral parts to those complete contracts through explicit CSS imports. Native32px trigger minimum is retained but localized date text can wrap. Preferred intrinsic popup with zero wrapper padding lets Calendar own8px inset; explicit data-date-picker-popup marker applies the same surface rule to the actual portal. Compact native28px Calendar cells are chosen in this recipe to fit narrow viewports. Trigger text names the current date; persistent availability instructions and actual dialog labelledby retain semantic relationships. Selection does not implicitly close the official basic recipe, Escape restores trigger focus, and popup open authority remains separate from Date selection. No coordinate-based selector or fixed native preview box remains.",
    measurements=[
        {
            "sourceNodeId": "2231:3985",
            "observed": "Date picker trigger32px height/10px corner; native embedded Calendar212px compact examples.",
            "decision": "Compose actual Button/Popover/Calendar semantic rules; intrinsic popup and wrapping trigger replace fixed native instance width.",
        }
    ],
    variants={
        "open": {"source": "Popover controlled open", "attribute": "aria-expanded"},
        "empty": {
            "source": "caller selected Date|undefined",
            "behavior": "Meaningful Pick a delivery date text",
        },
        "disabled": {"source": "native Button disabled"},
    },
)
