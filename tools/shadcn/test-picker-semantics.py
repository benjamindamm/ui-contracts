"""Family-specific picker identities and relationships across every canonical fixture."""

from lxml import html
from coverage import LIB, write, sha, read

FAMILIES = ["select", "combobox", "command"]


def check(slug, text):
    tree = html.fromstring(text)
    elements = tree.xpath("//*[@id]")
    ids = {e.get("id"): e for e in elements}
    assert len(ids) == len(elements), "unique instance IDs"
    for e in tree.xpath(
        "//*[@for or @aria-controls or @aria-activedescendant or @aria-describedby or @aria-labelledby]"
    ):
        for attr in [
            "for",
            "aria-controls",
            "aria-activedescendant",
            "aria-describedby",
            "aria-labelledby",
        ]:
            for target in e.get(attr, "").split():
                assert target in ids, "resolved name/list/active/help ownership"
    control = tree.xpath('//*[@role="combobox"]')[0]
    assert control.get("aria-expanded") in ["true", "false"], "real expanded state"
    assert tree.xpath(
        "//label[@for=$id]", id=control.get("id")
    ), "real native label, including source cmdk hidden label"
    if control.get("aria-expanded") == "true":
        assert control.get("aria-controls"), "open owner points to actual list"
        listbox = ids[control.get("aria-controls")]
        assert (
            listbox.get("role") == "listbox"
        ), "real List rather than presentational Popup"
        options = listbox.xpath('.//*[@role="option"]')
        assert all(
            e.get("aria-selected") in ["true", "false"] for e in options
        ), "actual boolean selected state"
        if not options:
            assert tree.xpath('//*[@role="status"]') and "No " in "".join(
                tree.itertext()
            ), "empty results have readable feedback"
    else:
        assert not control.get(
            "aria-controls"
        ), "closed fixture does not point to an unmounted list"
    if slug == "select":
        assert (
            control.tag == "button" and control.get("aria-haspopup") == "listbox"
        ), "noneditable native Select trigger"
        assert tree.xpath(
            '//svg[contains(@class,"cn-select-trigger-icon")]'
        ), "actual source render SVG itself, not a fabricated span wrapper"
        assert tree.xpath(
            '//*[@data-part="select-field"]/input[@aria-hidden="true" and @tabindex="-1"]'
        ), "real source validation/form proxy"
        if control.get("aria-expanded") == "true":
            assert (
                listbox.getparent().get("data-slot") == "select-content"
                and listbox.getparent().get("role") == "presentation"
            ), "wrapper always inserts private List"
    else:
        assert (
            control.tag == "input" and control.get("aria-autocomplete") == "list"
        ), "native editable input"
        if control.get("aria-activedescendant"):
            active = ids[control.get("aria-activedescendant")]
            assert active.get("role") == "option", "virtual active option identity"
    if slug == "combobox":
        assert (
            control.get("aria-labelledby")
            and "".join(ids[control.get("aria-labelledby")].itertext()).strip()
        ), "explicit native label survives source open-state outside hiding"
        if control.get("data-slot") == "combobox-chip-input":
            assert tree.xpath(
                '//*[@data-slot="combobox-chips" and @role="toolbar"]//button[@data-part="combobox-chip-remove" and @aria-label and @tabindex="0"]'
            ), "named actual ChipRemove composition"
        else:
            assert tree.xpath(
                '//button[@data-slot="combobox-trigger" and @aria-label="Show fruit options"]'
            ), "named actual exported Trigger"
            if control.get("value"):
                assert tree.xpath(
                    '//button[@data-part="combobox-clear" and @aria-label="Clear fruit selection" and @tabindex="0"]'
                ), "selected value exposes named actual Primitive.Clear"
        if control.get("aria-expanded") == "true":
            assert tree.xpath(
                '//*[@data-slot="combobox-content"]/*[@data-slot="combobox-empty" and @role="status" and @aria-live="polite"]'
            ), "persistent Empty is a Popup sibling of List"
        if control.get("aria-invalid") == "true":
            assert any(
                "listed fruit" in "".join(ids[x].itertext())
                for x in control.get("aria-describedby", "").split()
            ), "readable linked error accompanies invalid input"
    if slug == "command":
        assert not tree.xpath(
            '//*[@role="menuitem"]'
        ), "cmdk options do not become menu actions"
        assert tree.xpath(
            "//label[@cmdk-label and @for=$id]", id=control.get("id")
        ), "actual private cmdk label ownership"
        if tree.xpath('//*[@role="dialog"]'):
            dialog = tree.xpath('//*[@role="dialog"]')[0]
            assert (
                dialog.get("aria-labelledby")
                and dialog.get("aria-describedby")
                and tree.xpath('//button[@data-slot="dialog-close"]')
            ), "delegated named Dialog with real Close action"
    return tree


rows = []
count = 0
for slug in FAMILIES:
    folder = LIB / "components" / slug
    fixtures = [("default", (folder / "accessibility.html").read_text())] + [
        (s["id"], s["fixture"]["html"])
        for s in read(folder / "stories.json")["stories"]
    ]
    for name, text in fixtures:
        check(slug, text)
        count += 1
        for mutation in ["orphan-list", "missing-label"]:
            tree = html.fromstring(text)
            if mutation == "orphan-list":
                tree.xpath('//*[@role="combobox"]')[0].set("aria-controls", "missing")
            else:
                tree.xpath("//label")[0].set("for", "missing")
            try:
                check(slug, html.tostring(tree).decode())
            except AssertionError:
                pass
            else:
                raise AssertionError(
                    "Broken picker composition accepted "
                    + slug
                    + "/"
                    + name
                    + "/"
                    + mutation
                )
            count += 1
    rows.append(
        {
            "component": slug,
            "fixtures": len(fixtures),
            "htmlSha256": sha(folder / "accessibility.html"),
            "storiesSha256": sha(folder / "stories.json"),
            "cases": [
                "all source-specific native part/name/state fixtures passed",
                "orphan popup/field-label identities rejected per fixture",
            ],
        }
    )
write(
    LIB / "validation/contract-cases/pickers-semantics-v2.json",
    {
        "result": "PASS",
        "caseCount": count,
        "scope": "Finite actual source projections including private List/cmdk label and chosen named helpers; native transactions/style checks are separately browser tested.",
        "components": rows,
    },
)
print(count, "picker semantic cases passed")
