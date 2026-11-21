"""Finite semantic examples and counterexamples, independent of browser behavior."""

from lxml import html
from coverage import LIB, write, sha, read

FAMILIES = ["radio-group", "toggle-group", "tabs", "slider"]


def check(slug, text):
    tree = html.fromstring(text)
    elements = tree.xpath("//*[@id]")
    ids = {e.get("id"): e for e in elements}
    assert len(elements) == len(ids), "unique instance IDs"
    for e in tree.xpath(
        "//*[@aria-labelledby or @aria-controls or @aria-describedby or @for]"
    ):
        for attr in ["aria-labelledby", "aria-controls", "aria-describedby", "for"]:
            for target in e.get(attr, "").split():
                assert (
                    target in ids and "".join(ids[target].itertext()).strip()
                ), "resolved meaningful ownership"
    if slug == "radio-group":
        assert tree.xpath('//*[@role="radiogroup"][@aria-labelledby]'), "named group"
        radios = tree.xpath('//*[@role="radio"]')
        assert len(radios) == 3 and all(
            e.get("aria-labelledby") and e.get("aria-checked") in ["true", "false"]
            for e in radios
        ), "named checked semantics"
        assert (
            sum(e.get("aria-checked") == "true" for e in radios) == 1
        ), "one radio choice"
        proxies = tree.xpath('//input[@type="radio" and @name="plan"]')
        assert (
            len(proxies) == len(radios)
            and sum(e.get("checked") is not None for e in proxies) == 1
        ), "native checked form projection"
        assert all(
            e.get("aria-hidden") == "true" and e.get("tabindex") == "-1"
            for e in proxies
        ), "form proxy is not a duplicate accessible radio"
    elif slug == "toggle-group":
        assert tree.xpath(
            '//*[@role="group" and @aria-label]'
        ), "named formatting group"
        buttons = tree.xpath("//button")
        assert all(
            e.get("aria-pressed") in ["true", "false"] and "".join(e.itertext()).strip()
            for e in buttons
        ), "named pressed buttons including standalone"
        assert tree.xpath(
            '//button[contains(@class,"cn-toggle") and @data-slot="toggle"]'
        ), "standalone actual class binding"
    elif slug == "tabs":
        assert tree.xpath('//*[@role="tablist" and @aria-label]'), "named tablist"
        tabs = tree.xpath('//*[@role="tab"]')
        assert (
            len(tabs) >= 2 and sum(e.get("aria-selected") == "true" for e in tabs) == 1
        ), "one selected tab"
        for tab in tabs:
            panel = ids[tab.get("aria-controls")]
            selected = tab.get("aria-selected") == "true"
            assert panel.get("role") == "tabpanel" and panel.get(
                "aria-labelledby"
            ) == tab.get("id"), "two-way tab/panel ownership"
            assert (
                panel.get("hidden") is None
            ) == selected, "inactive mounted panels hidden"
            assert panel.get("tabindex") == "0", "active panel native tab destination"
    else:
        inputs = tree.xpath('//input[@type="range"]')
        assert len(inputs) in (1, 2), "one or two-value array projection"
        assert all(
            e.get("aria-labelledby")
            and e.get("aria-describedby")
            and "%" in e.get("aria-valuetext", "")
            for e in inputs
        ), "named range, meaningful units/help"
        assert all(
            float(e.get("min")) <= float(e.get("value")) <= float(e.get("max"))
            and float(e.get("step")) == 5
            for e in inputs
        ), "numeric bounds and step"
        assert not tree.xpath('//*[@role="slider"]'), "no second synthetic slider role"
        if len(inputs) == 2:
            assert float(inputs[0].get("value")) < float(
                inputs[1].get("value")
            ), "ordered range handles"
            assert "start range" in inputs[0].get(
                "aria-valuetext"
            ) and "end range" in inputs[1].get(
                "aria-valuetext"
            ), "range handle meanings distinguished"
    return tree


rows = []
for slug in FAMILIES:
    folder = LIB / "components" / slug
    fixtures = [("default", (folder / "accessibility.html").read_text())]
    fixtures += [
        (s["id"], s["fixture"]["html"])
        for s in read(folder / "stories.json")["stories"]
    ]
    for name, text in fixtures:
        tree = check(slug, text)
        if slug == "radio-group":
            tree.xpath('//*[@role="radio"]')[0].set("aria-labelledby", "missing")
        elif slug == "toggle-group":
            tree.xpath("//button")[0].attrib.pop("aria-pressed")
        elif slug == "tabs":
            tree.xpath('//*[@role="tab"]')[0].set("aria-controls", "missing")
        else:
            tree.xpath("//input")[0].attrib.pop("aria-labelledby")
        try:
            check(slug, html.tostring(tree).decode())
        except AssertionError:
            pass
        else:
            raise AssertionError(
                "Broken selection composition accepted: " + slug + "/" + name
            )
    rows.append(
        {
            "component": slug,
            "htmlSha256": sha(folder / "accessibility.html"),
            "storiesSha256": sha(folder / "stories.json"),
            "fixtures": len(fixtures),
            "cases": [
                "all canonical fixtures satisfy family-specific naming/value/ownership rules",
                "each fixture rejects missing state or ownership",
            ],
        }
    )
count = sum(row["fixtures"] * 2 for row in rows)
write(
    LIB / "validation/contract-cases/selection-semantics-v2.json",
    {
        "result": "PASS",
        "caseCount": count,
        "scope": "Finite canonical compositions; actual native focus/keyboard/form/controlled callbacks are separately browser tested.",
        "components": rows,
    },
)
print(count, "selection semantic cases passed")
