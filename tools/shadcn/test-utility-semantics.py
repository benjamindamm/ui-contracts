#!/usr/bin/env python3
from lxml import html
from coverage import LIB, write, sha, read

FAMILIES = ["code-block", "input-otp", "carousel"]


def check(slug, text):
    tree = html.fromstring(text)
    ids = {e.get("id"): e for e in tree.xpath("//*[@id]")}
    for e in tree.xpath("//*[@for or @aria-labelledby or @aria-describedby]"):
        for attr in ["for", "aria-labelledby", "aria-describedby"]:
            for target in e.get(attr, "").split():
                assert target in ids, "resolved name/help relationship"
    if slug == "code-block":
        assert tree.xpath(
            '//pre[@tabindex="0" and @dir="ltr"]/code'
        ), "native selectable/focusable source code"
        assert tree.xpath(
            '//button[@aria-label="Copy" or @aria-label="Copied"][@aria-describedby]'
        ), "real named Copy button with recovery relationship"
        assert "copy manually" in "".join(tree.itertext()) and tree.xpath(
            '//*[@aria-live="polite"]'
        ), "persistent selection fallback and source live feedback"
    elif slug == "input-otp":
        assert len(tree.xpath("//input")) == 1, "one real input, not six faux textboxes"
        control = tree.xpath("//input")[0]
        assert tree.xpath("//label[@for=$id]", id=control.get("id")) and control.get(
            "aria-describedby"
        ), "native label/help"
        assert (
            control.get("maxlength") == "6"
            and control.get("autocomplete") == "one-time-code"
            and control.get("inputmode") == "numeric"
        ), "actual six digit native policy"
        assert (
            len(tree.xpath('//*[@data-slot="input-otp-slot"]')) == 6
        ), "six decorative slots"
        if control.get("aria-invalid") == "true":
            assert any(
                "expired" in "".join(ids[x].itertext())
                for x in control.get("aria-describedby").split()
            ), "readable expired error"
        assert tree.xpath(
            '//*[@data-slot="input-otp-group" and @aria-hidden="true"]'
        ), "visual characters not duplicated"
    else:
        assert (
            tree.xpath(
                '//*[@role="region" and @aria-label and @aria-roledescription="carousel"]'
            )
            and len(
                tree.xpath(
                    '//*[@role="group" and @aria-label and @aria-roledescription="slide"]'
                )
            )
            == 3
            and tree.xpath("//button[@disabled]")
            and tree.xpath('//*[@role="status"]')
        ), "named source region/slides/controls and explicit caller status"
    return tree


rows = []
case_count = 0
for slug in FAMILIES:
    p = LIB / "components" / slug / "accessibility.html"
    tree = check(slug, p.read_text())
    stories = read(p.parent / "stories.json")
    fixtures = (
        stories.get("stories", [])
        if stories.get("format") == "ui-contract-stories/1"
        else []
    )
    for story in fixtures:
        check(slug, story["fixture"]["html"])
    case_count += 2 + len(fixtures)
    if slug == "code-block":
        tree.xpath("//pre")[0].attrib.pop("tabindex")
    elif slug == "input-otp":
        tree.xpath("//label")[0].set("for", "missing-input")
    else:
        tree.xpath('//*[@aria-roledescription="slide"]')[0].attrib.pop("aria-label")
    try:
        check(slug, html.tostring(tree).decode())
    except AssertionError:
        pass
    else:
        raise AssertionError("Broken native semantic composition accepted " + slug)
    rows.append(
        {
            "component": slug,
            "htmlSha256": sha(p),
            "cases": [
                "actual native source composition passed",
                "missing keyboard/name/context relation rejected",
            ],
        }
    )
write(
    LIB / "validation/contract-cases/utilities-semantics-v3.json",
    {
        "result": "PASS",
        "caseCount": case_count,
        "scope": "Finite semantic reference compositions; real native callbacks and failure paths are browser-tested separately.",
        "components": rows,
    },
)
print(case_count, "utility semantic cases passed")
