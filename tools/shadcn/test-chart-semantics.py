#!/usr/bin/env python3
from lxml import html
from coverage import LIB, read, write, sha

DATA = read(LIB / "sources/chart-reference-data.json")["families"]


def check(slug, text, mode="ready"):
    tree = html.fromstring(text)
    source = DATA[slug]
    figure = tree.xpath("//figure")[0]
    ids = {e.get("id"): e for e in tree.xpath("//*[@id]")}
    for attr in ["aria-labelledby", "aria-describedby"]:
        assert (
            figure.get(attr) in ids
            and "".join(ids[figure.get(attr)].itertext()).strip()
        ), "figure title/summary"
    table = tree.xpath("//table")[0]
    assert table.get("aria-hidden") != "true" and not table.xpath(
        'ancestor::*[@aria-hidden="true"]'
    ), "full alternative remains exposed"
    assert table.xpath("./caption") and len(
        table.xpath('.//th[@scope="col"]')
    ) == 1 + len(source["series"]), "complete column semantics"
    keys = [source["categoryKey"]] + source["series"]
    actual = [
        ["".join(c.itertext()).strip() for c in row]
        for row in table.xpath(".//tbody/tr")
    ]
    expected = [
        [str(r[k]) for k in keys]
        for r in (source["dataset"] if mode == "ready" else [])
    ]
    assert actual == expected, "all exact source values/category order"
    assert len(table.xpath('.//tbody/tr/th[@scope="row"]')) == len(
        expected
    ), "row context"
    if mode == "ready":
        assert tree.xpath(
            '//*[@data-slot="chart" and @aria-hidden="true"]'
        ), "redundant graph explicitly hidden in this chosen composition"
    else:
        assert tree.xpath(
            '//*[@data-part="chart-feedback" and @role="status"]'
        ) and not tree.xpath(
            '//*[@data-slot="chart"]'
        ), "explicit feedback replaces graph"
    return tree


rows = []
for slug in DATA:
    p = LIB / "components" / slug / "accessibility.html"
    text = p.read_text()
    check(slug, text)
    for mutation in ["corrupt-value", "hide-table", "remove-column-scope"]:
        tree = html.fromstring(text)
        if mutation == "corrupt-value":
            tree.xpath("//tbody/tr/td")[0].text = "999999"
        elif mutation == "hide-table":
            tree.xpath("//table")[0].set("aria-hidden", "true")
        else:
            tree.xpath('//th[@scope="col"]')[0].attrib.pop("scope")
        try:
            check(slug, html.tostring(tree).decode())
        except AssertionError:
            pass
        else:
            raise AssertionError(
                "Broken exact alternative accepted " + slug + " " + mutation
            )
    for story in read(p.parent / "stories.json")["stories"]:
        check(slug, story["fixture"]["html"], story["inputs"]["mode"])
    rows.append(
        {
            "fixtures": 1 + len(read(p.parent / "stories.json")["stories"]),
            "component": slug,
            "htmlSha256": sha(p),
            "cases": [
                "exact complete alternative passed",
                "corrupted source value rejected",
                "hidden only alternative rejected",
                "missing column semantics rejected",
            ],
        }
    )
write(
    LIB / "validation/contract-cases/charts-semantics-v2.json",
    {
        "result": "PASS",
        "caseCount": sum(r["fixtures"] + 3 for r in rows),
        "sourceDataSha256": sha(LIB / "sources/chart-reference-data.json"),
        "scope": "All eight concrete source datasets and complete informative HTML alternatives, plus adverse examples.",
        "components": rows,
    },
)
print(sum(r["fixtures"] + 3 for r in rows), "chart semantic/data cases passed")
