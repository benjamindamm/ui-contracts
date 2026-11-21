"""Menu-specific public roles and exact relationships for all canonical fixtures."""

from lxml import html
from coverage import LIB, write, sha, read

FAMILIES = ["dropdown-menu", "context-menu", "menubar"]


def check(slug, text):
    tree = html.fromstring(text)
    elements = tree.xpath("//*[@id]")
    ids = {e.get("id"): e for e in elements}
    assert len(elements) == len(ids), "unique owned IDs"
    for e in tree.xpath("//*[@aria-controls or @aria-labelledby]"):
        for attr in ["aria-controls", "aria-labelledby"]:
            for target in e.get(attr, "").split():
                assert target in ids, "resolved owner/name relationship"
    menus = tree.xpath('//*[@role="menu"]')
    if not menus:
        assert not tree.xpath(
            '//*[@aria-expanded="true"]'
        ), "closed triggers do not own a missing open popup"
    for menu in menus:
        assert menu.get("aria-label", "").strip(), "named popup"
        if menu.get("aria-label") == "Export formats":
            assert menu.xpath('.//*[@role="menuitem"]'), "named child command"
            continue
        assert menu.xpath(
            './/*[@role="menuitem" and @aria-disabled="true"]'
        ), "source disabled item semantics"
        checks = menu.xpath('.//*[@role="menuitemcheckbox"]')
        assert checks and all(
            e.get("aria-checked") in ["true", "false"] for e in checks
        ), "actual checkbox boolean state"
        radios = menu.xpath('.//*[@role="menuitemradio"]')
        assert (
            len(radios) == 2
            and sum(e.get("aria-checked") == "true" for e in radios) == 1
        ), "one source radio choice independent of root open"
        assert menu.xpath('.//*[@role="group" and @aria-label]'), "named radio group"
        assert menu.xpath(
            './/*[@role="menuitem"]/*[@data-menu-shortcut and @aria-hidden="true"]'
        ), "visual shortcut is not command name or an invented handler"
    if slug == "menubar":
        assert tree.xpath(
            '//*[@role="menubar" and @aria-label]//button[@role="menuitem" and @aria-haspopup="menu"]'
        ), "persistent application composite"
    elif slug == "context-menu":
        assert tree.xpath('//section[@aria-label="Report preview"]') and tree.xpath(
            '//button[@data-part="context-actions" and @aria-haspopup="menu"]'
        ), "pointer surface plus real visible keyboard equivalent"
    else:
        assert tree.xpath('//button[@aria-haspopup="menu"]'), "native trigger"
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
        for mutation in ["menu-name", "checkbox-state", "radio-current"]:
            tree = html.fromstring(text)
            if not tree.xpath('//*[@role="menu"]'):
                continue
            if mutation == "menu-name":
                tree.xpath('//*[@role="menu"]')[0].attrib.pop("aria-label")
            elif mutation == "checkbox-state":
                tree.xpath('//*[@role="menuitemcheckbox"]')[0].attrib.pop(
                    "aria-checked"
                )
            else:
                tree.xpath('//*[@role="menuitemradio" and @aria-checked="true"]')[
                    0
                ].set("aria-checked", "false")
            try:
                check(slug, html.tostring(tree).decode())
            except (AssertionError, IndexError):
                pass
            else:
                raise AssertionError(
                    "Broken source semantics accepted "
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
                "all source-specific canonical fixtures passed",
                "missing popup name/checkbox state/current radio rejected per open fixture",
            ],
        }
    )
write(
    LIB / "validation/contract-cases/menus-semantics-v2.json",
    {
        "result": "PASS",
        "caseCount": count,
        "scope": "Finite actual source menu/visible equivalent compositions; native focus/cancellation/portal behavior is separately browser tested.",
        "components": rows,
    },
)
print(count, "menu semantic cases passed")
