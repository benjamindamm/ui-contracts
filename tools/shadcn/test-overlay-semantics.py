#!/usr/bin/env python3
"""Finite native ownership checks across reusable overlay/disclosure fixtures."""

from lxml import html
from coverage import LIB, read, write, sha

FAMILIES = [
    "accordion",
    "collapsible",
    "dialog",
    "alert-dialog",
    "drawer",
    "sheet",
    "popover",
    "tooltip",
    "hover-card",
]


def check(slug, text):
    tree = html.fromstring(text)
    elements = tree.xpath("//*[@id]")
    ids = {e.get("id"): e for e in elements}
    assert len(ids) == len(elements), "unique instance IDs"
    for e in tree.xpath(
        "//*[@aria-controls or @aria-labelledby or @aria-describedby or @for]"
    ):
        for attr in ["aria-controls", "aria-labelledby", "aria-describedby", "for"]:
            for target in e.get(attr, "").split():
                assert target in ids, "unresolved instance relationship"
    if slug in {"accordion", "collapsible"}:
        triggers = tree.xpath("//button[@aria-expanded]")
        assert triggers and all(
            "".join(t.itertext()).strip() for t in triggers
        ), "named native disclosure"
        for trigger in triggers:
            if trigger.get("aria-expanded") != "true":
                continue
            panel = ids[trigger.get("aria-controls")]
            assert "".join(panel.itertext()).strip(), "readable panel"
            if slug == "accordion":
                assert trigger.getparent().tag in {"h2", "h3", "h4"}, "real heading"
                assert panel.get("aria-labelledby") == trigger.get("id"), "panel label"
    elif slug == "tooltip":
        trigger = tree.xpath('//button[@data-slot="tooltip-trigger"]')[0]
        name = trigger.get("aria-label") or "".join(trigger.itertext()).strip()
        assert name and trigger.get(
            "aria-describedby"
        ), "native name and essential description"
        help_text = ids[trigger.get("aria-describedby")]
        assert (
            help_text.get("data-slot") != "tooltip-content"
            and help_text.get("aria-hidden") != "true"
            and "".join(help_text.itertext()).strip()
        ), "essential help outside visual tooltip"
        assert not tree.xpath(
            '//*[@role="tooltip"]'
        ), "pinned visual-only popup projection"
        for popup in tree.xpath('//*[@data-slot="tooltip-content"]'):
            assert (
                popup.get("aria-hidden") == "true"
            ), "reference hides redundant visual text"
    elif slug == "hover-card":
        link = tree.xpath("//a[@href]")[0]
        assert "".join(link.itertext()).strip(), "native link name"
        assert (
            link.get("href").startswith("#") and link.get("href")[1:] in ids
        ), "real information destination"
        assert not tree.xpath(
            '//*[@data-slot="hover-card-content"][@role="dialog" or @role="tooltip"]'
        ), "no invented popup role"
    else:
        role = "alertdialog" if slug == "alert-dialog" else "dialog"
        popups = tree.xpath(f'//*[@role="{role}"]')
        trigger = tree.xpath('//button[@data-slot="' + slug + '-trigger"]')[0]
        assert "".join(trigger.itertext()).strip(), "native trigger name"
        if trigger.get("aria-expanded") == "false":
            assert not popups, "closed fixture has no fabricated mounted popup"
            return tree
        assert len(popups) == 1, "one source focus popup"
        popup = popups[0]
        assert popup.get("aria-labelledby") and popup.get(
            "aria-describedby"
        ), "task title and description"
        assert not popup.get(
            "aria-modal"
        ), "faithful pinned default attribute projection; modal focus policy is separate"
        assert all(
            "".join(ids[t].itertext()).strip()
            for attr in ["aria-labelledby", "aria-describedby"]
            for t in popup.get(attr).split()
        ), "nonempty naming text"
        assert trigger.get("aria-controls") == popup.get(
            "id"
        ), "actual trigger-popup relation"
        if slug == "alert-dialog":
            assert popup.xpath(
                './/button[@data-slot="alert-dialog-cancel"]'
            ) and popup.xpath(
                './/button[@data-slot="alert-dialog-action"]'
            ), "distinct source Cancel and caller-owned action"
    return tree


rows = []
case_count = 0
for slug in FAMILIES:
    folder = LIB / "components" / slug
    path = folder / "accessibility.html"
    text = path.read_text()
    check(slug, text)
    cases = ["default source/reference semantics passed"]
    for story in read(folder / "stories.json")["stories"]:
        try:
            check(slug, story["fixture"]["html"])
        except Exception as error:
            raise AssertionError(
                slug + "/" + story["id"] + ": " + str(error)
            ) from error
        cases.append("fixture " + story["id"] + " passed")
    broken = html.fromstring(text)
    if slug == "tooltip":
        broken.xpath('//*[@data-slot="tooltip-content"]')[0].set("aria-hidden", "false")
    elif slug == "hover-card":
        broken.xpath("//a")[0].set("href", "#missing-profile")
    else:
        broken.xpath("//*[@aria-controls]")[0].set("aria-controls", "missing-panel")
    try:
        check(slug, html.tostring(broken).decode())
    except (AssertionError, KeyError):
        cases.append("broken ownership/hidden description rejected")
    else:
        raise AssertionError("Broken semantic ownership accepted: " + slug)
    if slug == "alert-dialog":
        broken = html.fromstring(text)
        action = broken.xpath('//*[@data-slot="alert-dialog-action"]')[0]
        action.getparent().remove(action)
        try:
            check(slug, html.tostring(broken).decode())
        except AssertionError:
            cases.append("missing caller action rejected")
        else:
            raise AssertionError("Missing action accepted")
    case_count += len(cases)
    rows.append(
        dict(
            component=slug,
            htmlSha256=sha(path),
            storiesSha256=sha(folder / "stories.json"),
            cases=cases,
        )
    )
write(
    LIB / "validation/contract-cases/disclosure-native-semantics-v2.json",
    dict(
        result="PASS",
        scope="Finite source-native ownership and accessible reference usage across every canonical fixture. Actual focus/callback/style checks remain separate bounded browser evidence.",
        cases=case_count,
        components=rows,
    ),
)
print(case_count, "semantic fixture and counterexample cases passed")
