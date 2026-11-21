#!/usr/bin/env python3
"""Native relationships for all migrated fixtures, retaining adverse examples."""
from lxml import html
from coverage import LIB, write, sha, read

FAMILIES = [
    "textarea",
    "native-select",
    "breadcrumb",
    "pagination",
    "button-group",
    "input-group",
]


def check(slug, text):
    tree = html.fromstring(text)
    nodes = tree.xpath("//*[@id]")
    ids = {e.get("id"): e for e in nodes}
    assert len(nodes) == len(ids), "unique IDs"
    for element in tree.xpath("//*[@for or @aria-describedby]"):
        for attribute in ["for", "aria-describedby"]:
            for target in element.get(attribute, "").split():
                assert target in ids, "resolved label/help relation"
    if slug in ["textarea", "native-select"]:
        tag = "textarea" if slug == "textarea" else "select"
        control = tree.xpath("//" + tag)[0]
        assert tree.xpath("//label[@for=$id]", id=control.get("id")), "native label"
        assert control.get("name"), "native form name"
        if control.get("aria-invalid") == "true":
            targets = control.get("aria-describedby", "").split()
            assert len(targets) >= 2, "caller error and help both associated"
            assert all(
                "".join(ids[t].itertext()).strip() for t in targets
            ), "readable help/error"
        if slug == "native-select":
            assert tree.xpath(
                "//optgroup[@label]//option[@disabled]"
            ), "native available/disabled choices"
            assert not tree.xpath(
                "//select[@role]"
            ), "native select owns single/multiple roles"
    elif slug in ["breadcrumb", "pagination"]:
        assert tree.xpath(
            "//nav[@aria-label]//ol|//nav[@aria-label]//ul"
        ), "named navigation list"
        for link in tree.xpath("//a"):
            assert link.get("href") and link.get("href")[1:] in ids, "real destinations"
        current = tree.xpath('//*[@aria-current="page"]')
        assert len(current) == 1, "unique current page"
        if slug == "breadcrumb":
            assert (
                current[0].tag == "span" and current[0].get("aria-disabled") == "true"
            )
            assert (
                current[0].get("tabindex") is None
            ), "actual nonfocusable current wrapper"
        else:
            assert all(
                a.get("role") == "button" for a in tree.xpath("//a")
            ), "actual selected Button primitive role"
    elif slug == "button-group":
        assert tree.xpath(
            '//*[@role="group" and @aria-label]//button[@type="button"]'
        ), "labelled related controls"
        assert not tree.xpath('//*[@role="toolbar"]'), "no fictitious toolbar"
    else:
        assert tree.xpath('//label[@for="query"]'), "real control label"
        controls = tree.xpath('//input[@id="query"]|//textarea[@id="query"]')
        assert len(controls) == 1, "one native main input or textarea"
        described = controls[0].get("aria-describedby", "").split()
        assert "query-help" in described, "persistent help relation"
        if controls[0].get("aria-invalid") == "true":
            assert (
                "query-error" in described
                and "".join(ids["query-error"].itertext()).strip()
            ), "readable linked error"
        addons = tree.xpath('//*[@data-slot="input-group-addon"]')
        assert addons and all(
            e.get("tabindex") is None for e in addons
        ), "addons are not keyboard substitutes"
        assert tree.xpath(
            '//button[@type="button"]'
        ), "action does not submit by accident"
    return tree


rows = []
story_cases = 0
for slug in FAMILIES:
    folder = LIB / "components" / slug
    source = folder / "accessibility.html"
    text = source.read_text()
    tree = check(slug, text)
    stories = read(folder / "stories.json")
    fixtures = (
        stories.get("stories", [])
        if stories.get("format") == "ui-contract-stories/1"
        else []
    )
    for story in fixtures:
        check(slug, story["fixture"]["html"])
        story_cases += 1
    if slug == "textarea":
        assert any(
            'aria-invalid="true"' in story["fixture"]["html"]
            and "notes-error" in story["fixture"]["html"]
            for story in fixtures
        ), "family retains concrete invalid/error fixture"
    if slug in ["textarea", "native-select", "input-group"]:
        tree.xpath("//label")[0].set("for", "missing-control")
    elif slug in ["breadcrumb", "pagination"]:
        tree.xpath("//*[@aria-current]")[0].attrib.pop("aria-current")
    else:
        tree.xpath('//*[@role="group"]')[0].attrib.pop("aria-label")
    try:
        check(slug, html.tostring(tree).decode())
    except AssertionError:
        pass
    else:
        raise AssertionError("Broken example accepted: " + slug)
    rows.append(
        {
            "component": slug,
            "htmlSha256": sha(source),
            "storiesSha256": sha(folder / "stories.json"),
            "fixturesChecked": len(fixtures),
            "cases": [
                "native composition passed",
                "broken label/current/group relation rejected",
            ],
        }
    )
write(
    LIB / "validation/contract-cases/native-navigation-semantics-v1.json",
    {
        "result": "PASS",
        "caseCount": len(rows) * 2 + story_cases,
        "scope": "Finite native reference/fixture relationship checks; platform picker behavior and actual browser actions remain separate evidence.",
        "components": rows,
    },
)
print(len(rows) * 2 + story_cases, "native semantic cases passed")
