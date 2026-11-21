from lxml import html
from coverage import LIB, write, sha

rows = []


def check(slug, s):
    t = html.fromstring(s)
    ids = {e.get("id"): e for e in t.xpath("//*[@id]")}
    assert len(ids) == len(t.xpath("//*[@id]")), "unique instance IDs"
    for e in t.xpath(
        "//*[@for or @aria-describedby or @aria-labelledby or @aria-controls]"
    ):
        for attr in ["for", "aria-describedby", "aria-labelledby", "aria-controls"]:
            for target in e.get(attr, "").split():
                assert target in ids, "resolved instance relation"
    if slug == "questionnaire":
        assert (
            t.xpath("//form[@aria-labelledby]")
            and len(t.xpath("//fieldset/legend")) == 3
        ), "actual named form/fieldset/legend"
        assert (
            len(t.xpath("//fieldset[not(@hidden)]")) == 1
            and len(t.xpath("//fieldset[@hidden and @inert]")) == 2
        ), "inactive questions remain mounted hidden/inert"
        assert t.xpath('//label/input[@type="radio" and @name="plan"]') and t.xpath(
            '//input[@disabled and @value="enterprise"]'
        ), "actual native labelled answers"
        assert t.xpath(
            '//*[@role="progressbar" and @aria-valuemax="3"]'
        ), "complete items-derived source SSR progress"
    elif slug == "message-scroller":
        assert t.xpath(
            '//*[@role="region" and @aria-label="Report discussion messages" and @tabindex="0"]'
        ), "named native viewport"
        logs = t.xpath(
            '//*[@role="log" and @aria-label="Report transcript" and @aria-relevant="additions"]'
        )
        assert logs, "source named log policy"
        assert (
            len(logs[0].xpath("./*[@data-message-id]")) == 14
        ), "all actual direct stable message rows"
        assert (
            len(
                {
                    e.get("data-message-id")
                    for e in logs[0].xpath("./*[@data-message-id]")
                }
            )
            == 14
        ), "stable unique messages"
        assert t.xpath(
            '//button[@data-slot="message-scroller-button" and @inert and @tabindex="-1"]'
        ), "SSR geometry-unavailable controls inert"
    else:
        assert t.xpath("//table/caption") and t.xpath(
            '//th[@scope="col" and @aria-sort="none"]//button'
        ), "caption/column scope and actual sortable action"
        assert t.xpath('//input[@aria-label="Filter email"]') and t.xpath(
            '//input[@type="checkbox" and starts-with(@aria-label,"Select payment")]'
        ), "concrete filter and row names"
        assert not t.xpath(
            '//*[@role="grid"]'
        ), "native data table not invented spreadsheet"
        assert t.xpath(
            '//nav[@aria-label="Payment pages"]//button[@disabled]'
        ), "real boundary-disabled pagination"


for slug in ["questionnaire", "message-scroller", "data-table"]:
    p = LIB / "components" / slug / "accessibility.html"
    s = p.read_text()
    check(slug, s)
    rows.append(
        {
            "component": slug,
            "case": "canonical-full-collection-fixture",
            "result": "pass",
            "sha256": sha(p),
        }
    )
    mutation = (
        s.replace("aria-labelledby=", "data-broken-name=")
        if slug == "questionnaire"
        else (
            s.replace('aria-label="Report transcript"', "")
            if slug == "message-scroller"
            else s.replace("<caption ", "<div ").replace("</caption>", "</div>")
        )
    )
    try:
        check(slug, mutation)
    except AssertionError:
        rows.append(
            {
                "component": slug,
                "case": "reject-lost-source-name-or-caption",
                "result": "pass",
            }
        )
    else:
        raise AssertionError("mutation must fail " + slug)
write(
    LIB / "validation/contract-cases/final-compositions-semantics-v2.json",
    {
        "result": "PASS",
        "scope": "Canonical reusable full-collection form/table/log fixtures: resolved names, native semantics, inactive answer preservation and rejected regressions. Actual source SSR, client registration, focus and geometry are separately checked.",
        "cases": rows,
    },
)
print(len(rows), "final composition semantic cases passed")
