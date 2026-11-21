"""Final three source-specific compound contracts and reusable state fixtures."""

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


def part(decl, selector, description, ownership="actual source output"):
    return dict(
        kind="element",
        declaration=decl,
        selector=selector,
        description=description,
        ownership=ownership,
    )


def controller(decl, description):
    return dict(
        kind="controller", declaration=decl, source=description, description=description
    )


def story(name, html, steps=None):
    return dict(
        id=name,
        name=name.replace("-", " ").capitalize(),
        inputs={},
        visualState="default",
        fixture={"html": html},
        steps=steps or [],
        expectation="Explicit source state/part fixture; actual native feature/form/scroll behavior is verified in the pinned React target, not simulated by this markup.",
    )


add_tokens(
    "data-table",
    dict(
        gap=dim(
            12,
            "Chosen readable recipe toolbar/table/page spacing; not native558px specimen width.",
        ),
        filterWidth=dim(
            320, "Official guide max-w-sm adapted to preferred bounded20rem filter."
        ),
        selectionSize=dim(
            16,
            "Native compact checkbox affordance; actual native input remains authoritative.",
        ),
    ),
)


def table_html(
    empty=False, selected=False, error=False, hidden_status=False, sort="none"
):
    heads = (
        '<th data-slot="table-head" scope="col">Select</th><th data-slot="table-head" scope="col" aria-sort="'
        + sort
        + '"><button data-part="data-table-sort" data-slot="button" class="cn-button cn-button-variant-ghost" type="button">Sort email</button></th>'
        + (
            ""
            if hidden_status
            else '<th data-slot="table-head" scope="col">Status</th>'
        )
        + '<th data-slot="table-head" scope="col">Amount</th>'
    )
    rows = (
        '<tr data-slot="table-row"><td data-slot="table-cell" data-part="data-table-empty" colspan="'
        + ("3" if hidden_status else "4")
        + '">No results.</td></tr>'
        if empty
        else '<tr data-slot="table-row"'
        + (' data-state="selected"' if selected else "")
        + '><td data-slot="table-cell"><input data-part="data-table-selection" type="checkbox" aria-label="Select payment 728ed52f"'
        + (" checked" if selected else "")
        + '></td><td data-slot="table-cell">m@example.com</td>'
        + ("" if hidden_status else '<td data-slot="table-cell">pending</td>')
        + '<td data-slot="table-cell">$100.00</td></tr>'
    )
    return (
        '<section data-part="data-table"><div data-part="data-table-toolbar"><label>Filter email<input data-part="data-table-filter" data-slot="input" aria-label="Filter email"></label><label><input type="checkbox"'
        + ("" if hidden_status else " checked")
        + ">Show status column</label></div>"
        + (
            '<p data-part="data-table-error" role="alert">Payment data unavailable. Retry local data.</p>'
            if error
            else ""
        )
        + '<div data-slot="table-container"><table data-slot="table"><caption data-slot="table-caption">Recent payment records in US dollars</caption><thead data-slot="table-header"><tr data-slot="table-row">'
        + heads
        + '</tr></thead><tbody data-slot="table-body">'
        + rows
        + '</tbody></table></div><nav data-part="data-table-pages" aria-label="Payment pages"><button data-slot="button" class="cn-button cn-button-variant-outline" type="button" disabled>Previous page</button><button data-slot="button" class="cn-button cn-button-variant-outline" type="button"'
        + (" disabled" if empty else "")
        + '>Next page</button></nav><p data-part="data-table-status" role="status">'
        + ("0" if empty else "1")
        + " matching payments.</p></section>"
    )


author(
    "data-table",
    parts={
        "recipe": part(
            "DataTableRecipe",
            '[data-part="data-table"]',
            "Caller Table/TanStack composition boundary",
            "explicit documented guide recipe",
        ),
        "toolbar": part(
            "DataTableRecipe",
            '[data-part="data-table-toolbar"]',
            "Named native filter/visibility controls",
        ),
        "filter": part(
            "DataTableRecipe",
            '[data-part="data-table-filter"]',
            "Controlled native email filter input",
        ),
        "table": part(
            "DataTableRecipe",
            '[data-slot="table"]',
            "Native Table delegates all table head/body/row/cell/caption geometry",
        ),
        "sort": part(
            "DataTableRecipe",
            '[data-part="data-table-sort"]',
            "Native column action, separate from aria-sort on header",
        ),
        "selection": part(
            "DataTableRecipe",
            '[data-part="data-table-selection"]',
            "Native named row selection checkbox keyed by stable payment ID",
        ),
        "empty": part(
            "DataTableRecipe",
            '[data-part="data-table-empty"]',
            "Real empty cell spans visible columns",
        ),
        "pages": part(
            "DataTableRecipe",
            '[data-part="data-table-pages"]',
            "Named native page actions with actual boundary disabled",
        ),
        "status": part(
            "DataTableRecipe",
            '[data-part="data-table-status"]',
            "Polite derived filtered count",
        ),
        "error": part(
            "DataTableRecipe",
            '[data-part="data-table-error"]',
            "Caller data failure feedback, separate from empty model",
        ),
        "dashboard-block": controller(
            "DashboardDataTableBlock",
            "Frozen dashboard-01 application block, source inventory retained; no generic extra DataTable widget or implicit drag/detail requirement.",
        ),
    },
    css="""@import url(../table/layout.css);@import url(../button/layout.css);@import url(../input/layout.css);
[data-part="data-table"]{display:flex;flex-direction:column;gap:var(--ui-data-table-gap);min-inline-size:0;max-inline-size:100%;font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;color:var(--ui-color-foreground);}
[data-part="data-table-toolbar"]{display:flex;flex-wrap:wrap;align-items:center;gap:var(--ui-data-table-gap);min-inline-size:0;}
[data-part="data-table-filter"]{inline-size:var(--ui-data-table-filter-width);max-inline-size:100%;}
[data-part="data-table-toolbar"]>label{min-inline-size:0;max-inline-size:100%;}
[data-part="data-table-selection"]{inline-size:var(--ui-data-table-selection-size);block-size:var(--ui-data-table-selection-size);accent-color:var(--ui-color-primary);}
[data-part="data-table-empty"]{block-size:96px;text-align:center;color:var(--ui-color-muted-foreground);}
[data-part="data-table-pages"]{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:var(--ui-data-table-gap);}
[data-part="data-table-status"]{margin:0;color:var(--ui-color-muted-foreground);}
[data-part="data-table-error"]{margin:0;color:var(--ui-color-destructive);}
[data-part="data-table-sort"]{white-space:normal;text-align:start;}
""",
    stories=[
        story("payments", table_html()),
        story("selected-stable-row", table_html(selected=True)),
        story("sort-ascending", table_html(sort="ascending")),
        story("sort-descending", table_html(sort="descending")),
        story("empty-filtered", table_html(empty=True)),
        story("hidden-column-empty", table_html(empty=True, hidden_status=True)),
        story("data-error", table_html(empty=True, error=True)),
        story(
            "sort-keyboard-focus",
            table_html(),
            [{"action": "focus", "part": "sort", "keyboard": True}],
        ),
        story("row-hover", table_html(), [{"action": "hover", "part": "table"}]),
    ],
    default=table_html(),
    layout="DataTable is the official Table+TanStack guide recipe, not an invented exported widget root. Caller semantic data-part marks only recipe-owned toolbar, filter, selection, sort action, empty/error/count and page navigation. Complete Table CSS explicitly owns all native table row/cell/head/caption geometry; Button/Input CSS own those actual source controls. The recipe retains native compact16px selection affordance and uses bounded readable spacing/filter width decisions instead of558px native specimen width. Actual selected row data-state and native checkbox are independent from sorting/filtering/paging/visibility states. Stable getRowId binds checkbox names and state to records; current aria-sort belongs to real scoped header. Empty colSpan follows visible column count. Error is caller feedback and does not erase controlled feature state. DashboardDataTableBlock is explicitly a separate frozen application composition, not rendered extra anatomy. Native table semantics stay native; no fictitious ARIA grid navigation, record schema or backend lifecycle.",
    measurements=[
        {
            "sourceNodeId": "2132:2222",
            "observed": "Native558px×349px table sample with compact controls.",
            "decision": "Native Table component visual roles delegate through explicit imports; intrinsic responsive width replaces fixed sample width, selected/empty/error fixtures cover actual feature state.",
        }
    ],
    variants={
        "sorting": {
            "source": "TanStack sorting",
            "attribute": "aria-sort on actual th",
        },
        "selected": {"source": "row.getIsSelected", "attribute": "data-state=selected"},
        "empty": {"source": "visible derived row model"},
        "visibility": {"source": "controlled columnVisibility"},
    },
)

add_tokens(
    "questionnaire",
    dict(
        width=dim(
            448,
            "Native Questionnaire example preferred448px; intrinsic max bound, not page width.",
        ),
        choiceMin=dim(
            observed("questionnaire", "2486:1541", "height"),
            "Native64px choice minimum; multiline descriptions may grow.",
        ),
        radius=dim(
            observed("questionnaire", "2486:1541", "cornerRadius.0"),
            "Native10px answer-card corner.",
        ),
        indicator=dim(
            observed("questionnaire", "2492:12896", "width"),
            "Native16px answer indicator.",
        ),
        dot=dim(
            observed("questionnaire", "2492:12940", "width"),
            "Native8px radio selected dot.",
        ),
        shortcut=dim(
            observed("questionnaire", "2484:1521", "width"),
            "Native20px keyboard shortcut badge.",
        ),
        shortcutRadius=dim(8, "Native shortcut8px corner."),
        gap=dim(12, "Chosen answer/section rhythm."),
        inset=dim(12, "Chosen card inset keeps native64px minimum without truncation."),
        titleSize=dim(20, "Explicit question heading role."),
        titleWeight=token("fontWeight", 600, "Explicit semibold question legend role."),
        titleLine=dim(28, "Explicit question heading line height."),
    ),
)
CHECK = '<svg data-slot="questionnaire-choice-indicator-check" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4 10-10" fill="none" stroke="currentColor"/></svg>'


def choice(
    value,
    label,
    checked=False,
    multiple=False,
    disabled=False,
    description=False,
    shortcut=True,
):
    kind = "checkbox" if multiple else "radio"
    state = "data-checked" if checked else "data-unchecked"
    return (
        '<label data-slot="questionnaire-choice" data-type="'
        + kind
        + '" '
        + state
        + (" data-disabled" if disabled else "")
        + (' data-shortcut="A"' if shortcut else "")
        + '><input data-slot="questionnaire-choice-input" type="'
        + kind
        + '" name="plan" value="'
        + value
        + '"'
        + (" checked" if checked else "")
        + (" disabled" if disabled else "")
        + '><span data-slot="questionnaire-choice-indicator" aria-hidden="true"><span data-slot="questionnaire-choice-indicator-dot"></span>'
        + CHECK
        + '</span><span data-slot="questionnaire-choice-label">'
        + label
        + (
            '<span data-slot="questionnaire-choice-description">Detailed optional answer description.</span>'
            if description
            else ""
        )
        + '</span><span data-slot="questionnaire-choice-shortcut" aria-hidden="true"'
        + ("" if shortcut else " hidden")
        + ">A</span></label>"
    )


def questionnaire_active_html(
    mode="single", invalid=False, checked=False, inactive=False
):
    text = mode == "input"
    multi = mode == "multiple"
    choices = (
        (
            '<div data-slot="questionnaire-input-wrapper"><input data-slot="questionnaire-input" type="email" name="contact" aria-label="Contact email" aria-describedby="q-help"'
            + (' aria-invalid="true"' if invalid else "")
            + "></div>"
        )
        if text
        else '<div data-slot="questionnaire-choices">'
        + choice("plus", "Plus", checked, multi, description=True)
        + choice("pro", "Pro", False, multi)
        + choice("enterprise", "Enterprise", False, multi, True, shortcut=False)
        + "</div>"
    )
    return (
        '<form data-slot="questionnaire" aria-label="Report preferences" novalidate><div data-slot="questionnaire-progress" role="progressbar" aria-label="Questionnaire progress" aria-live="polite" aria-valuemin="1" aria-valuemax="3" aria-valuenow="1" aria-valuetext="Question1 of3">Question1 of3</div><fieldset data-slot="questionnaire-item" tabindex="-1" aria-describedby="q-help'
        + (" q-error" if invalid else "")
        + '"'
        + (" hidden inert" if inactive else " data-active")
        + (' aria-invalid="true"' if invalid else "")
        + '><legend data-slot="questionnaire-title">'
        + ("Contact address" if text else "Choose a plan")
        + '</legend><p data-slot="questionnaire-description" id="q-help">'
        + (
            "Enter an email address for the report."
            if text
            else "Enterprise is unavailable. Choose Plus or Pro."
        )
        + "</p>"
        + choices
        + '<p data-slot="questionnaire-error" id="q-error"'
        + (' role="alert" data-invalid' if invalid else " hidden")
        + '>Choose an answer before continuing.</p></fieldset><div data-slot="questionnaire-actions"><button data-slot="questionnaire-previous" class="cn-button cn-button-variant-outline" type="button" data-hidden hidden inert tabindex="-1">Previous</button><button data-slot="questionnaire-skip" class="cn-button cn-button-variant-outline" type="button"'
        + (
            ' data-hidden hidden inert tabindex="-1"'
            if mode == "single"
            else " data-visible"
        )
        + '>Skip</button><button data-slot="questionnaire-next" class="cn-button cn-button-variant-default" type="button"'
        + (' data-hidden hidden inert tabindex="-1"' if text else " data-visible")
        + '>Next</button><button data-slot="questionnaire-submit" class="cn-button cn-button-variant-default" type="submit"'
        + (" data-visible" if text else ' data-hidden hidden inert tabindex="-1"')
        + ">Submit</button></div></form>"
    )


def questionnaire_html(mode="single", invalid=False, checked=False, inactive=False):
    """Complete form collection keeps inactive native answers mounted."""
    import re

    active_key = (
        "contact" if mode == "input" else "signals" if mode == "multiple" else "plan"
    )
    outer = questionnaire_active_html(mode, invalid, checked, inactive)
    items = []
    for key, item_mode in [
        ("plan", "single"),
        ("signals", "multiple"),
        ("contact", "input"),
    ]:
        source = questionnaire_active_html(
            item_mode,
            invalid if key == active_key else False,
            checked if key == active_key else False,
        )
        fieldset = re.search(r"<fieldset.*?</fieldset>", source, re.S).group()
        if key == "signals":
            fieldset = (
                fieldset.replace("Choose a plan", "Choose report signals")
                .replace(
                    "Enterprise is unavailable. Choose Plus or Pro.",
                    "Select any signals, or explicitly skip.",
                )
                .replace('name="plan"', 'name="signals"')
                .replace('value="plus"', 'value="progress"')
                .replace('value="pro"', 'value="risks"')
                .replace("Plus", "Progress")
                .replace("Pro</span>", "Risks</span>")
            )
            fieldset = re.sub(
                r'<label data-slot="questionnaire-choice"[^>]*data-disabled.*?</label>',
                "",
                fieldset,
                flags=re.S,
            )
        fieldset = fieldset.replace("q-help", "q-help-" + key).replace(
            "q-error", "q-error-" + key
        )
        if key != active_key or inactive:
            fieldset = fieldset.replace(" data-active", "").replace(
                "<fieldset ", "<fieldset hidden inert "
            )
        items.append(fieldset)
    outer = re.sub(r"<fieldset.*?</fieldset>", "".join(items), outer, flags=re.S)
    outer = outer.replace(
        'aria-label="Report preferences" novalidate', 'aria-labelledby="q-title"'
    )
    outer = outer.replace(
        '<div data-slot="questionnaire-progress"',
        '<h2 id="q-title">Report preferences</h2><div data-slot="questionnaire-progress"',
        1,
    )
    number = {"plan": 1, "signals": 2, "contact": 3}[active_key]
    outer = outer.replace(
        'aria-valuenow="1"', 'aria-valuenow="' + str(number) + '"'
    ).replace("Question1 of3", "Question " + str(number) + " of 3")
    if active_key != "plan":
        outer = outer.replace(
            'data-slot="questionnaire-previous" class="cn-button cn-button-variant-outline" type="button" data-hidden hidden inert tabindex="-1"',
            'data-slot="questionnaire-previous" class="cn-button cn-button-variant-outline" type="button" data-visible',
        )
    if active_key == "contact":
        outer = outer.replace(
            'data-slot="questionnaire-skip" class="cn-button cn-button-variant-outline" type="button" data-visible',
            'data-slot="questionnaire-skip" class="cn-button cn-button-variant-outline" type="button" data-hidden hidden inert tabindex="-1"',
        )
    return outer


qparts = {
    name: part(decl, '[data-slot="' + slot + '"]', desc)
    for name, decl, slot, desc in [
        (
            "form",
            "Questionnaire",
            "questionnaire",
            "Native form with independent active-question and answer state",
        ),
        (
            "progress",
            "QuestionnaireProgress",
            "questionnaire-progress",
            "Actual labelled polite progressbar",
        ),
        (
            "item",
            "QuestionnaireItem",
            "questionnaire-item",
            "Native fieldset, hidden/inert when inactive",
        ),
        (
            "title",
            "QuestionnaireTitle",
            "questionnaire-title",
            "Native question legend",
        ),
        (
            "description",
            "QuestionnaireDescription",
            "questionnaire-description",
            "Registered persistent description",
        ),
        (
            "choices",
            "QuestionnaireChoices",
            "questionnaire-choices",
            "Answer collection",
        ),
        (
            "choice",
            "QuestionnaireChoice",
            "questionnaire-choice",
            "Actual label containing native radio/checkbox",
        ),
        (
            "choice-input",
            "QuestionnaireChoice",
            "questionnaire-choice-input",
            "Native answer input; private compound wrapper output",
        ),
        (
            "choice-indicator",
            "QuestionnaireChoice",
            "questionnaire-choice-indicator",
            "Decorative checked/radio/checkbox indicator",
        ),
        (
            "choice-dot",
            "QuestionnaireChoice",
            "questionnaire-choice-indicator-dot",
            "Decorative selected radio dot",
        ),
        (
            "choice-check",
            "QuestionnaireChoice",
            "questionnaire-choice-indicator-check",
            "Decorative selected checkbox glyph",
        ),
        (
            "choice-label",
            "QuestionnaireChoice",
            "questionnaire-choice-label",
            "Native answer label text",
        ),
        (
            "choice-shortcut",
            "QuestionnaireChoice",
            "questionnaire-choice-shortcut",
            "Source shortcut badge, hidden when absent",
        ),
        (
            "choice-description",
            "QuestionnaireChoiceDescription",
            "questionnaire-choice-description",
            "Optional readable choice detail",
        ),
        (
            "input-wrapper",
            "QuestionnaireInput",
            "questionnaire-input-wrapper",
            "Private native input positioning wrapper",
        ),
        (
            "input",
            "QuestionnaireInput",
            "questionnaire-input",
            "Native text/email answer",
        ),
        (
            "error",
            "QuestionnaireError",
            "questionnaire-error",
            "Actual hidden or announced item error",
        ),
        (
            "actions",
            "QuestionnaireActions",
            "questionnaire-actions",
            "Question navigation controls",
        ),
        (
            "previous",
            "QuestionnairePrevious",
            "questionnaire-previous",
            "Native previous question button",
        ),
        (
            "skip",
            "QuestionnaireSkip",
            "questionnaire-skip",
            "Native optional skip button",
        ),
        (
            "next",
            "QuestionnaireNext",
            "questionnaire-next",
            "Validating native next button",
        ),
        (
            "submit",
            "QuestionnaireSubmit",
            "questionnaire-submit",
            "Actual native form submit control",
        ),
    ]
}
qcss = """@import url(../button/layout.css);
[data-slot="questionnaire"]{display:flex;flex-direction:column;gap:var(--ui-questionnaire-gap);inline-size:100%;max-inline-size:var(--ui-questionnaire-width);min-inline-size:0;color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="questionnaire-progress"]{min-block-size:1lh;min-inline-size:14ch;font-weight:var(--ui-font-weight-medium);color:var(--ui-color-muted-foreground);font-variant-numeric:tabular-nums;}
[data-slot="questionnaire-item"]{min-inline-size:0;border:0;padding:0;margin:0;outline:none;}
[data-slot="questionnaire-item"][hidden]{display:none;}
[data-slot="questionnaire-title"]{padding:0;font-size:var(--ui-questionnaire-title-size);line-height:var(--ui-questionnaire-title-line);font-weight:var(--ui-questionnaire-title-weight);overflow-wrap:anywhere;}
[data-slot="questionnaire-description"]{margin:8px 0;color:var(--ui-color-muted-foreground);overflow-wrap:anywhere;}
[data-slot="questionnaire-choices"]{display:grid;gap:var(--ui-questionnaire-gap);min-inline-size:0;}
[data-slot="questionnaire-choice"]{box-sizing:border-box;position:relative;display:flex;align-items:center;gap:var(--ui-questionnaire-gap);min-block-size:var(--ui-questionnaire-choice-min);padding:var(--ui-questionnaire-inset);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-questionnaire-radius);background:var(--ui-color-background);color:inherit;text-align:start;cursor:pointer;}
[data-slot="questionnaire-choice-input"]{position:absolute;inset:0;z-index:1;inline-size:100%;block-size:100%;margin:0;opacity:0;cursor:inherit;}
[data-slot="questionnaire-choice"]:hover,[data-slot="questionnaire-choice"][data-checked]{background:var(--ui-color-muted);}
[data-slot="questionnaire-choice"][data-disabled]{opacity:.5;pointer-events:none;cursor:not-allowed;}
[data-slot="questionnaire-choice"]:has([data-slot="questionnaire-choice-input"]:focus-visible){outline:var(--ui-border-width) solid var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="questionnaire-choice-indicator"]{box-sizing:border-box;position:relative;display:flex;flex:none;align-items:center;justify-content:center;inline-size:var(--ui-questionnaire-indicator);block-size:var(--ui-questionnaire-indicator);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:4px;}
[data-slot="questionnaire-choice"][data-type="radio"] [data-slot="questionnaire-choice-indicator"]{border-radius:50%;}
[data-slot="questionnaire-choice-indicator-dot"]{display:none;inline-size:var(--ui-questionnaire-dot);block-size:var(--ui-questionnaire-dot);border-radius:50%;background:var(--ui-color-foreground);}
[data-slot="questionnaire-choice-indicator-check"]{display:none;inline-size:12px;block-size:12px;}
[data-slot="questionnaire-choice"][data-type="radio"][data-checked] [data-slot="questionnaire-choice-indicator-dot"],[data-slot="questionnaire-choice"][data-type="checkbox"][data-checked] [data-slot="questionnaire-choice-indicator-check"]{display:block;}
[data-slot="questionnaire-choice-label"]{display:flex;flex:1;flex-direction:column;min-inline-size:0;overflow-wrap:anywhere;}
[data-slot="questionnaire-choice-description"]{font-size:12px;line-height:16px;color:var(--ui-color-muted-foreground);}
[data-slot="questionnaire-choice-shortcut"]{box-sizing:border-box;display:inline-flex;flex:none;align-items:center;justify-content:center;inline-size:var(--ui-questionnaire-shortcut);block-size:var(--ui-questionnaire-shortcut);margin-inline-start:auto;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-questionnaire-shortcut-radius);font-size:12px;line-height:16px;color:var(--ui-color-muted-foreground);}
[data-slot="questionnaire-choice-shortcut"][hidden]{display:none;}
[data-slot="questionnaire-input-wrapper"]{min-inline-size:0;}
[data-slot="questionnaire-input"]{box-sizing:border-box;inline-size:100%;min-inline-size:0;min-block-size:44px;padding:10px 12px;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-questionnaire-radius);background:var(--ui-color-background);color:inherit;font:inherit;outline:none;}
[data-slot="questionnaire-input"]:focus-visible{border-color:var(--ui-color-ring);box-shadow:0 0 0 var(--ui-focus-spread) var(--ui-focus-shadow);}
[data-slot="questionnaire-input"][aria-invalid="true"]{border-color:var(--ui-color-destructive);}
[data-slot="questionnaire-error"]{margin:8px 0;color:var(--ui-color-destructive);}
[data-slot="questionnaire-error"][hidden]{display:none;}
[data-slot="questionnaire-actions"]{display:grid;grid-template-columns:minmax(0,1fr) auto auto;align-items:center;gap:8px;min-block-size:44px;}
[data-slot="questionnaire-previous"]{grid-column:1;grid-row:1;justify-self:start;}
[data-slot="questionnaire-skip"]{grid-column:2;grid-row:1;justify-self:end;}
[data-slot="questionnaire-next"],[data-slot="questionnaire-submit"]{grid-column:3;grid-row:1;justify-self:end;}
[data-slot="questionnaire-actions"] button{min-block-size:44px;}
[data-slot="questionnaire-actions"] button[hidden]{display:none;}
"""
author(
    "questionnaire",
    parts=qparts,
    css=qcss,
    stories=[
        story("required-plan", questionnaire_html()),
        story("selected-radio", questionnaire_html(checked=True)),
        story("selected-checkbox", questionnaire_html("multiple", checked=True)),
        story("invalid-plan", questionnaire_html(invalid=True)),
        story("contact-input", questionnaire_html("input")),
        story("invalid-contact", questionnaire_html("input", invalid=True)),
        story("inactive-item", questionnaire_html(inactive=True)),
        story(
            "choice-hover",
            questionnaire_html(),
            [{"action": "hover", "part": "choice", "index": 0}],
        ),
        story(
            "choice-keyboard-focus",
            questionnaire_html(),
            [{"action": "focus", "part": "choice-input", "index": 0, "keyboard": True}],
        ),
        story(
            "input-keyboard-focus",
            questionnaire_html("input"),
            [{"action": "focus", "part": "input", "keyboard": True}],
        ),
    ],
    default=questionnaire_html(),
    layout="Every actual exported form wrapper and private native Choice subpart has stable slot identity. Native64px minimum answer card,10px corner,16px indicator/8px dot and20px shortcut role remain semantic tokens; preferred448px form width is capped by its parent and answers grow for longer text. Radio/checkbox decoration follows actual data-type/data-checked; invisible native input still owns focus, labels, selection and FormData. Focus-visible is projected on the actual containing label, not an invented role. Inactive Item and inapplicable action hidden/inert states remain hidden despite flex/grid layout; errors use actual registered alert/description semantics. Source-independent fixtures include required/optional, single/multiple, text/error and focus. Source active item, native answers, skip participation and submission validity are separate authorities. Source Ctrl/Meta+Enter and optional letter shortcuts remain real primitive behavior, never generic value transitions. Preferred spacing/type sizes and44px form actions are explicit readable reference decisions. No page coordinates, source ID anatomy or hidden native answer replacement.",
    measurements=[
        {
            "sourceNodeId": "2486:1541",
            "observed": "Native446×64px choice,10px corner;2492:12896 indicator16px;2492:12940 dot8px;2484:1521 shortcut20px/8px corner.",
            "decision": "Retain minimum/card/detail role sizes, allow parent width/text growth and real radio/checkbox semantics.",
        }
    ],
    variants={
        "type": {
            "source": "QuestionnaireItem.multiple",
            "attribute": "data-type=radio|checkbox",
        },
        "answer": {
            "source": "native answer state",
            "attributes": ["data-checked", "data-unchecked", "data-disabled"],
        },
        "active": {
            "source": "item context",
            "attributes": ["data-active", "hidden", "inert"],
        },
        "invalid": {"source": "source validation", "attribute": "aria-invalid"},
    },
)

add_tokens(
    "message-scroller",
    dict(
        height=dim(
            320,
            "Chosen bounded conversation viewport; native examples are caller Card compositions with varying heights.",
        ),
        maxWidth=dim(
            observed("message-scroller", "2395:6101", "width"),
            "Native384px preferred conversation card width; responsive max, not page identity.",
        ),
        radius=dim(
            observed("message-scroller", "2395:6101", "cornerRadius.0"),
            "Native14px conversation surface corner.",
        ),
        inset=dim(16, "Chosen readable transcript inset and edge-button clearance."),
        itemMin=dim(
            72,
            "Explicit local fixture row minimum to exercise real overflow, not an upstream source default.",
        ),
        gap=dim(8, "Chosen message separation."),
        buttonInset=dim(16, "Pinned source top/bottom4 edge-button inset."),
    ),
)


def scroller_html(pending=False, active="start", anchor=False, empty=False):
    messages = (
        ""
        if empty
        else "".join(
            '<div data-slot="message-scroller-item" data-message-id="m'
            + str(i)
            + '" data-scroll-anchor="'
            + str(anchor and i == 8).lower()
            + '"><p><strong>'
            + ("Alex" if i % 2 else "Sam")
            + ": </strong>Report message "
            + str(i)
            + "</p></div>"
            for i in range(14)
        )
    )
    buttons = "".join(
        '<button data-slot="message-scroller-button" data-slot-button="source-adapter" class="cn-button cn-button-variant-secondary" type="button" data-direction="'
        + direction
        + '" data-size="icon-sm" data-active="'
        + str(active == direction).lower()
        + '"'
        + (' inert tabindex="-1"' if active != direction else "")
        + '><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor"/></svg><span class="sr-only">Scroll to '
        + direction
        + "</span></button>"
        for direction in ["start", "end"]
    )
    return (
        '<div data-slot="message-scroller"><div data-slot="message-scroller-viewport" role="region" aria-label="Report discussion messages" tabindex="0"'
        + (" data-pending-scroll" if pending else "")
        + '><div data-slot="message-scroller-content" role="log" aria-relevant="additions" aria-label="Report transcript">'
        + messages
        + '<div data-message-scroller-spacer aria-hidden="true"'
        + (' style="height:120px"' if anchor else " hidden")
        + "></div></div></div>"
        + buttons
        + "</div>"
    )


mParts = {
    "provider": controller(
        "MessageScrollerProvider",
        "Headless primitive context/observers; no fake provider DOM.",
    ),
    "commands": controller(
        "useMessageScroller",
        "Real native scroll command hook; no output element or fabricated callback.",
    ),
    "scrollable": controller(
        "useMessageScrollerScrollable", "Source start/end edge snapshot subscription."
    ),
    "visibility": controller(
        "useMessageScrollerVisibility",
        "Source currentAnchorId/visibleMessageIds observer snapshot.",
    ),
    "root": part(
        "MessageScroller",
        '[data-slot="message-scroller"]',
        "Bounded relative scroll region container",
    ),
    "viewport": part(
        "MessageScrollerViewport",
        '[data-slot="message-scroller-viewport"]',
        "Native focusable named scroll viewport",
    ),
    "content": part(
        "MessageScrollerContent",
        '[data-slot="message-scroller-content"]',
        "Actual named log content",
    ),
    "item": part(
        "MessageScrollerItem",
        '[data-slot="message-scroller-item"]',
        "Stable messageId row; optional turn anchor",
    ),
    "spacer": part(
        "MessageScrollerContent",
        "[data-message-scroller-spacer]",
        "Private accessibility-hidden primitive measured anchor spacer",
    ),
    "button-label": part(
        "MessageScrollerButton",
        '[data-slot="message-scroller-button"]>.sr-only',
        "Visually hidden source button name; standalone component owns the hiding rule",
    ),
    "button": part(
        "MessageScrollerButton",
        '[data-slot="message-scroller-button"]',
        "Native active/inert command button; source Button rendered adapter",
    ),
}
author(
    "message-scroller",
    parts=mParts,
    css="""@import url(../button/layout.css);
[data-slot="message-scroller"]{box-sizing:border-box;position:relative;display:flex;flex-direction:column;inline-size:100%;max-inline-size:var(--ui-message-scroller-max-width);block-size:var(--ui-message-scroller-height);min-block-size:0;overflow:hidden;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-message-scroller-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-slot="message-scroller-viewport"]{box-sizing:border-box;inline-size:100%;block-size:100%;min-inline-size:0;min-block-size:0;overflow-y:auto;overscroll-behavior:contain;scrollbar-gutter:stable;contain:content;outline:none;}
[data-slot="message-scroller-viewport"][data-pending-scroll]{visibility:hidden;}
[data-slot="message-scroller-viewport"]:focus-visible{outline:var(--ui-border-width) solid var(--ui-color-ring);outline-offset:-3px;}
[data-slot="message-scroller-content"]{box-sizing:border-box;display:flex;flex-direction:column;gap:var(--ui-message-scroller-gap);min-block-size:100%;block-size:max-content;padding:var(--ui-message-scroller-inset);}
[data-slot="message-scroller-item"]{min-inline-size:0;min-block-size:var(--ui-message-scroller-item-min);flex-shrink:0;content-visibility:auto;contain-intrinsic-size:auto 72px;overflow-wrap:anywhere;}
[data-slot="message-scroller-item"] p{margin:0;}
[data-message-scroller-spacer]{flex:none;}
[data-message-scroller-spacer][hidden]{display:none;}
[data-slot="message-scroller-button"]{position:absolute;inset-inline-start:50%;transform:translateX(-50%);z-index:2;display:inline-flex;align-items:center;justify-content:center;inline-size:28px;block-size:28px;padding:0;border:var(--ui-border-width) solid var(--ui-color-border);border-radius:999px;background:var(--ui-color-background);color:var(--ui-color-foreground);transition:opacity200ms,translate200ms,scale200ms;}
[data-slot="message-scroller-button"][data-direction="start"]{top:var(--ui-message-scroller-button-inset);}
[data-slot="message-scroller-button"][data-direction="end"]{bottom:var(--ui-message-scroller-button-inset);}
[data-slot="message-scroller-button"][data-direction="start"] svg{transform:rotate(180deg);}
[data-slot="message-scroller-button"] svg{inline-size:16px;block-size:16px;}
[data-slot="message-scroller-button"]>.sr-only{position:absolute;inline-size:1px;block-size:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0;}
[dir="rtl"] [data-slot="message-scroller-button"]{transform:translateX(50%);}
[data-slot="message-scroller-button"][data-active="false"]{opacity:0;pointer-events:none;scale:.95;}
[data-slot="message-scroller-button"][data-active="true"]{opacity:1;scale:1;}
[data-slot="message-scroller-button"][data-direction="start"][data-active="false"]{translate:0 -100%;}
[data-slot="message-scroller-button"][data-direction="end"][data-active="false"]{translate:0 100%;}
@media(prefers-reduced-motion:reduce){[data-slot="message-scroller-button"]{transition:none;}}
""".replace(
        "opacity200ms,translate200ms,scale200ms",
        "opacity 200ms,translate 200ms,scale 200ms",
    ),
    stories=[
        story("following-end", scroller_html()),
        story("reading-start", scroller_html(active="end")),
        story("pending-initial-scroll", scroller_html(pending=True)),
        story("anchored-middle", scroller_html(active="both", anchor=True)),
        story("empty-log", scroller_html(active="none", empty=True)),
        story(
            "rtl",
            scroller_html().replace(
                '<div data-slot="message-scroller">',
                '<div data-slot="message-scroller" dir="rtl">',
            ),
        ),
        story(
            "viewport-keyboard-focus",
            scroller_html(),
            [{"action": "focus", "part": "viewport", "keyboard": True}],
        ),
        story(
            "start-button-focus",
            scroller_html(),
            [{"action": "focus", "part": "button", "index": 0, "keyboard": True}],
        ),
    ],
    default=scroller_html(),
    layout="MessageScrollerProvider and three hooks are headless controllers; actual Root/Viewport/Content/Item/Button and private measured spacer have stable semantic bindings. Source native region/log semantics, stable message IDs, data-pending-scroll and active/inert command states stay authoritative. Native examples show384px conversation cards/14px corners with different heights; this reference explicitly chooses a responsive384px surface with320px viewport and72px minimum message rows to demonstrate real overflow, not a universal source sizing default.16px transcript inset and8px row gaps provide readable speaker text. Private measured spacer remains source-owned and aria-hidden; no overriding measured height or scrollTop is encoded in CSS. Buttons use real source28px icon-sm/16px glyphs and top/bottom16px, hidden/inert when unavailable, with reduced-motion transitions. Native scroll position, follow intent, visible IDs and keyboard focus remain independent; wheel/key release auto-follow, actual observers preserve prepend anchor. No page coordinates, message-selection state, invented scroll callback or backend lifecycle.",
    measurements=[
        {
            "sourceNodeId": "2395:6101",
            "observed": "Native384px conversation Card with14px corner; example heights vary across states.",
            "decision": "Retain bounded preferred width/corner; explicit320px native viewport and72px row minimum are local reference geometry, not Figma-derived behavioral defaults.",
        }
    ],
    variants={
        "pending": {
            "source": "initial geometry state",
            "attribute": "data-pending-scroll",
        },
        "active": {
            "source": "actual overflow edge",
            "attribute": "data-active=true|false",
        },
        "direction": {"source": "Button.direction", "values": ["start", "end"]},
        "anchor": {
            "source": "Item.scrollAnchor",
            "attribute": "data-scroll-anchor=true|false",
        },
    },
)
