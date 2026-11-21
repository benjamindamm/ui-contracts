#!/usr/bin/env python3
from lxml import html
from coverage import LIB, write, sha, read

FAMILIES = ["avatar", "progress", "scroll-area", "attachment", "trace"]


def check(slug, text):
    tree = html.fromstring(text)
    ids = {e.get("id"): e for e in tree.xpath("//*[@id]")}
    for e in tree.xpath("//*[@aria-labelledby or @aria-controls]"):
        for attr in ["aria-labelledby", "aria-controls"]:
            for target in e.get(attr, "").split():
                assert target in ids, "resolved relation"
    if slug == "avatar":
        roots = tree.xpath('//*[@data-slot="avatar"]')
        assert roots, "actual portrait roots"
        for root in roots:
            images = root.xpath('.//img[@data-slot="avatar-image"]')
            fallbacks = root.xpath('.//*[@data-slot="avatar-fallback"]')
            assert bool(images) != bool(
                fallbacks
            ), "loaded image or fallback, never duplicate identities"
            for image in images:
                assert image.get("alt", "").strip(), "caller image identity"
            for fallback in fallbacks:
                assert (
                    fallback.get("role") == "img"
                    and fallback.get("aria-label", "").strip()
                ), "caller fallback identity"
            for badge in root.xpath('.//*[@data-slot="avatar-badge"]'):
                assert badge.get("aria-hidden") == "true", "badge visual only"
        if tree.xpath('//*[@data-slot="avatar-badge"]'):
            assert tree.xpath(
                '//*[@data-part="avatar-status" and normalize-space(.)]'
            ), "essential caller status outside badge"
    elif slug == "progress":
        progress = tree.xpath('//*[@role="progressbar"]')[0]
        assert progress.get("aria-labelledby") and progress.get(
            "aria-valuetext"
        ), "named meaningful progress"
        assert tree.xpath(
            '//*[@data-slot="progress-value" and @aria-hidden="true"]'
        ), "source hides duplicate value announcement"
        value = progress.get("aria-valuenow")
        if progress.get("data-indeterminate") is not None:
            assert (
                value is None
                and not "".join(
                    tree.xpath('//*[@data-slot="progress-value"]')[0].itertext()
                ).strip()
            ), "unknown has no numeric value"
        else:
            assert value is not None and float(progress.get("aria-valuemin")) <= float(
                value
            ) <= float(progress.get("aria-valuemax")), "bounded numeric value"
    elif slug == "scroll-area":
        viewport = tree.xpath('//*[@data-slot="scroll-area-viewport"]')[0]
        overflowing = (
            viewport.get("data-has-overflow-y") is not None
            or viewport.get("data-has-overflow-x") is not None
        )
        assert tree.xpath("//section[@aria-labelledby]") and viewport.xpath(
            ".//a[@href]"
        ), "labelled region and native descendants"
        assert viewport.get("tabindex") == (
            "0" if overflowing else "-1"
        ), "measured overflow controls viewport tab destination"
        assert not tree.xpath(
            '//*[@role="scrollbar"]'
        ), "visual bar is not a duplicate adjustable widget"
    elif slug == "attachment":
        files = tree.xpath('//*[@data-slot="attachment"]')
        assert files, "actual source file surface"
        for file in files:
            title = file.xpath('.//*[@data-slot="attachment-title"]')[0]
            name = "".join(title.itertext()).strip()
            assert name, "complete filename"
            for action in file.xpath(".//button"):
                assert name in action.get("aria-label", ""), "filename qualified action"
            if file.get("data-state") == "error":
                assert (
                    "failed" in "".join(file.itertext()).lower()
                ), "readable error, not color only"
        if any(file.get("data-state") == "error" for file in files):
            assert tree.xpath(
                '//*[@role="status" and contains(normalize-space(.),"annual-report.pdf")]'
            ), "chosen asynchronous error reference retains filename/status announcement"
    else:
        triggers = tree.xpath('//button[@data-slot="trace-collapsible-trigger"]')
        assert triggers, "real disclosure trigger"
        assert tree.xpath(
            '//*[@data-slot="trace-icon" and @aria-hidden="true"]'
        ), "decorative icons"
        for trigger in triggers:
            assert "".join(trigger.itertext()).strip(), "named task"
            if trigger.get("aria-expanded") == "true":
                assert (
                    trigger.get("aria-controls") in ids
                ), "expanded panel relationship"
                assert "".join(
                    ids[trigger.get("aria-controls")].itertext()
                ).strip(), "readable detail"
        for line in tree.xpath('//*[@data-slot="trace-line" and @data-status="error"]'):
            assert "failed" in "".join(
                line.itertext()
            ).lower() and "Connection unavailable" in "".join(
                line.itertext()
            ), "textual error and explanation"
    return tree


rows = []
case_count = 0
for slug in FAMILIES:
    p = LIB / "components" / slug / "accessibility.html"
    text = p.read_text()
    tree = check(slug, text)
    stories = read(p.parent / "stories.json")
    fixtures = (
        stories.get("stories", [])
        if stories.get("format") == "ui-contract-stories/1"
        else []
    )
    for story in fixtures:
        check(slug, story["fixture"]["html"])
    case_count += 2 + len(fixtures)
    if slug == "avatar":
        tree.xpath('//*[@data-slot="avatar-fallback"]')[0].attrib.pop("aria-label")
    elif slug == "progress":
        tree.xpath('//*[@role="progressbar"]')[0].attrib.pop("aria-valuetext")
    elif slug == "scroll-area":
        tree.xpath('//*[@data-slot="scroll-area-viewport"]')[0].set("tabindex", "-1")
    elif slug == "attachment":
        tree.xpath("//button")[0].set("aria-label", "Retry")
    else:
        tree.xpath("//button")[0].set("aria-controls", "missing")
    try:
        check(slug, html.tostring(tree).decode())
    except AssertionError:
        pass
    else:
        raise AssertionError("Broken semantic example accepted: " + slug)
    if slug == "attachment":
        missing_status = html.fromstring(text)
        for status in missing_status.xpath('//*[@role="status"]'):
            status.getparent().remove(status)
        try:
            check(slug, html.tostring(missing_status).decode())
        except AssertionError:
            case_count += 1
        else:
            raise AssertionError("Missing chosen error status announcement accepted")
    rows.append(
        {
            "component": slug,
            "htmlSha256": sha(p),
            "cases": [
                "source/reference semantic composition passed",
                "missing meaningful relation or equivalent rejected",
            ],
        }
    )
write(
    LIB / "validation/contract-cases/feedback-content-semantics-v2.json",
    {
        "result": "PASS",
        "caseCount": case_count,
        "scope": "Finite concrete dynamic content semantics; source loading/scroll/focus is browser tested separately.",
        "components": rows,
    },
)
print(case_count, "dynamic content semantic cases passed")
