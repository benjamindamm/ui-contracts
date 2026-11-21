"""Semantic chart foundations and seven explicit source-backed compositions."""

from html import escape
import math
from semantic_author import *

DATA = read(LIB / "sources/chart-reference-data.json")["families"]
NATIVE = {
    "chart": ("1937:478", 14),
    "chart-area": ("830:2232", 14),
    "chart-bar": ("859:2680", 12),
    "chart-line": ("859:3524", 12),
    "chart-pie": ("862:6937", 12),
    "chart-radar": ("867:10218", 12),
    "chart-radial": ("869:368", 12),
    "chart-tooltip": ("873:3706", 14),
}
add_tokens(
    "chart",
    {
        "titleWeight": token(
            "fontWeight",
            600,
            "Chosen semibold caption role; plot wrapper has no implicit caption.",
        ),
        "gap": dim(
            12,
            "Chosen reference spacing between caption, summary, plot and complete table.",
        ),
        "inset": dim(
            16,
            "Chosen content inset; native chart examples have differing Card compositions.",
        ),
        "height": dim(
            260,
            "Chosen responsive plot block extent; width remains parent constrained.",
        ),
        "textSize": dim(
            12, "Source ChartContainer text-xs role; chart ticks remain12px."
        ),
        "textLineHeight": dim(16, "Chosen normal12/16 chart text line."),
        "tooltipRadius": dim(
            8, "Chosen tooltip surface radius, distinct from native14px specimen Card."
        ),
        "tooltipInset": dim(
            10, "Chosen tooltip content inset for source plain-div content."
        ),
        "legendGap": dim(16, "Actual legend source gap-4; items gap1.5 maps6px."),
        "indicatorSize": dim(
            10, "Actual source dot h-2.5/w-2.5; explicit4px line variant."
        ),
        "indicatorRadius": dim(
            2, "Actual source rounded-[2px] tooltip/legend indicator."
        ),
        "seriesPrimary": token(
            "color",
            {
                "colorSpace": "srgb",
                "components": [37 / 255, 99 / 255, 235 / 255],
                "alpha": 1,
            },
            "Explicit reference blue series, supplemental to text/data.",
        ),
        "seriesSecondary": token(
            "color",
            {
                "colorSpace": "srgb",
                "components": [22 / 255, 163 / 255, 74 / 255],
                "alpha": 1,
            },
            "Explicit reference green second series, not an accessible data encoding alone.",
        ),
    },
)
COMMON = """[data-part="chart-figure"]{box-sizing:border-box;display:grid;gap:var(--ui-chart-gap);margin:0;min-inline-size:0;max-inline-size:100%;padding:var(--ui-chart-inset);border:var(--ui-border-width) solid var(--ui-color-border);background:var(--ui-color-background);color:var(--ui-color-foreground);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-font-size-body);line-height:var(--ui-line-height-body);}
[data-part="chart-caption"]{font-weight:var(--ui-chart-title-weight);}
[data-part="chart-summary"]{margin:0;color:var(--ui-color-muted-foreground);}
[data-slot="chart"]{display:flex;justify-content:center;min-inline-size:0;inline-size:100%;block-size:var(--ui-chart-height);font-family:var(--ui-font-family),var(--ui-font-fallback),sans-serif;font-size:var(--ui-chart-text-size);line-height:var(--ui-chart-text-line-height);--chart-series-primary:var(--ui-chart-series-primary);--chart-series-secondary:var(--ui-chart-series-secondary);}
[data-slot="chart"]>svg{inline-size:100%;block-size:100%;}
[data-slot="chart"] .recharts-cartesian-axis-tick text{fill:var(--ui-color-muted-foreground);}
[data-slot="chart"] .recharts-cartesian-grid line{stroke:var(--ui-color-border);}
[data-part="chart-table-scroll"]{max-inline-size:100%;overflow-x:auto;}
[data-part="chart-table"]{inline-size:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;text-align:start;}
[data-part="chart-table"] caption{font-weight:var(--ui-font-weight-medium);text-align:start;padding-block-end:var(--ui-control-label-gap);}
[data-part="chart-table"] th,[data-part="chart-table"] td{padding:var(--ui-control-label-gap);border-block-end:var(--ui-border-width) solid var(--ui-color-border);text-align:start;}
[data-part="chart-feedback"]{margin:0;color:var(--ui-color-muted-foreground);}
.cn-chart-tooltip{display:grid;min-inline-size:128px;gap:var(--ui-control-label-gap);padding:var(--ui-chart-tooltip-inset);border:var(--ui-border-width) solid var(--ui-color-border);border-radius:var(--ui-chart-tooltip-radius);background:var(--ui-color-background);color:var(--ui-color-foreground);font-size:var(--ui-chart-text-size);line-height:var(--ui-chart-text-line-height);box-shadow:0 2px 8px var(--ui-focus-shadow);}
.cn-chart-tooltip>div:first-child{font-weight:var(--ui-font-weight-medium);}
.cn-chart-tooltip>div:last-child{display:grid;gap:6px;}
.cn-chart-tooltip>div:last-child>div{display:flex;align-items:center;gap:var(--ui-control-label-gap);}
.cn-chart-tooltip [style*="--color-bg"]{flex:none;inline-size:var(--ui-chart-indicator-size);block-size:var(--ui-chart-indicator-size);border-radius:var(--ui-chart-indicator-radius);background:var(--color-bg);border-color:var(--color-border);}
.cn-chart-tooltip [style*="--color-bg"].w-1{inline-size:4px;align-self:stretch;block-size:auto;}
.cn-chart-tooltip [style*="--color-bg"].w-0{inline-size:0;align-self:stretch;block-size:auto;border-width:1.5px;border-style:dashed;background:transparent;}
.cn-chart-tooltip>div:last-child>div>div:last-child{display:flex;flex:1;justify-content:space-between;gap:var(--ui-control-label-gap);}
.cn-chart-tooltip span:last-child{font-variant-numeric:tabular-nums;}
.chart-legend{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:var(--ui-chart-legend-gap);padding-block:var(--ui-chart-gap);font-size:var(--ui-chart-text-size);line-height:var(--ui-chart-text-line-height);}
.chart-legend>div{display:flex;align-items:center;gap:6px;}
.chart-legend>div>div{inline-size:8px;block-size:8px;border-radius:var(--ui-chart-indicator-radius);}
"""


def table(slug, empty=False):
    source = DATA[slug]
    keys = [source["categoryKey"]] + source["series"]
    rows = [] if empty else source["dataset"]
    return (
        '<div data-part="chart-table-scroll"><table data-part="chart-table"><caption>Complete source sample data</caption><thead><tr>'
        + "".join('<th scope="col">' + escape(k) + "</th>" for k in keys)
        + "</tr></thead><tbody>"
        + "".join(
            "<tr>"
            + "".join(
                ('<th scope="row">' if j == 0 else "<td>")
                + escape(str(row[k]))
                + ("</th>" if j == 0 else "</td>")
                for j, k in enumerate(keys)
            )
            + "</tr>"
            for row in rows
        )
        + "</tbody></table></div>"
    )


def plot(slug):
    source = DATA[slug]
    values = [r[source["series"][0]] for r in source["dataset"]]
    maximum = max(values) * 1.1
    points = [
        (24 + i * 272 / max(1, len(values) - 1), 176 - v / maximum * 150)
        for i, v in enumerate(values)
    ]
    color = "var(--chart-series-primary)"
    if slug in ["chart", "chart-bar", "chart-tooltip"]:
        if slug == "chart-tooltip":
            maximum = (
                max(sum(row[k] for k in source["series"]) for row in source["dataset"])
                * 1.1
            )
        shape = ""
        for i, row in enumerate(source["dataset"]):
            baseline = 176
            for j, key in enumerate(source["series"]):
                height = row[key] / maximum * 150
                baseline -= height
                shape += (
                    '<rect class="recharts-rectangle" x="'
                    + str(24 + i * 272 / len(values))
                    + '" y="'
                    + str(baseline)
                    + '" width="'
                    + str(200 / len(values))
                    + '" height="'
                    + str(height)
                    + '" fill="var(--chart-series-'
                    + ("secondary" if j else "primary")
                    + ')"/>'
                )
    elif slug in ["chart-line", "chart-area"]:
        path = "M" + " L".join(str(x) + "," + str(y) for x, y in points)
        shape = (
            '<path class="recharts-curve" d="'
            + path
            + (" L296,176 L24,176 Z" if slug == "chart-area" else "")
            + '" stroke="'
            + color
            + '" fill="'
            + (color if slug == "chart-area" else "none")
            + '" fill-opacity="0.25"/>'
        )
    elif slug == "chart-radar":
        coords = [
            (
                160
                + v
                / maximum
                * 80
                * math.cos(-math.pi / 2 + i * 2 * math.pi / len(values)),
                100
                + v
                / maximum
                * 80
                * math.sin(-math.pi / 2 + i * 2 * math.pi / len(values)),
            )
            for i, v in enumerate(values)
        ]
        shape = (
            '<polygon points="'
            + " ".join(str(x) + "," + str(y) for x, y in coords)
            + '" stroke="'
            + color
            + '" fill="'
            + color
            + '" fill-opacity="0.25"/>'
        )
    elif slug == "chart-pie":
        total = sum(values)
        angle = -math.pi / 2
        shape = ""
        for i, v in enumerate(values):
            end = angle + 2 * math.pi * v / total
            x1, y1 = 160 + 80 * math.cos(angle), 100 + 80 * math.sin(angle)
            x2, y2 = 160 + 80 * math.cos(end), 100 + 80 * math.sin(end)
            shape += (
                '<path class="recharts-sector" d="M160,100 L'
                + str(x1)
                + ","
                + str(y1)
                + " A80,80 0 "
                + str(int(v / total > 0.5))
                + ",1 "
                + str(x2)
                + ","
                + str(y2)
                + ' Z" fill="'
                + color
                + '" fill-opacity="'
                + str(0.35 + 0.65 * i / len(values))
                + '" stroke="var(--ui-color-background)"/>'
            )
            angle = end
    else:
        shape = "".join(
            '<circle class="recharts-radial-bar-sector" cx="160" cy="100" r="'
            + str(20 + i * 12)
            + '" fill="none" stroke="'
            + color
            + '" stroke-width="8" stroke-dasharray="'
            + str(v / maximum * 2 * math.pi * (20 + i * 12))
            + ' 999"/>'
            for i, v in enumerate(values)
        )
    return (
        '<svg viewBox="0 0 320 200" class="recharts-surface" aria-hidden="true">'
        + shape
        + '<g class="recharts-cartesian-grid"><line x1="24" y1="176" x2="296" y2="176"/></g><g class="recharts-cartesian-axis-tick"><text x="24" y="196">'
        + escape(str(source["dataset"][0][source["categoryKey"]]))
        + "</text></g></svg>"
    )


def tooltip(slug, indicator="dot"):
    source = DATA[slug]
    row = source["dataset"][0]
    label = str(row[source["categoryKey"]])
    cls = {"dot": "h-2.5 w-2.5", "line": "w-1", "dashed": "w-0"}[indicator]
    rows = ""
    for j, key in enumerate(source["series"]):
        color = "var(--ui-chart-series-" + ("secondary" if j else "primary") + ")"
        rows += (
            '<div><div class="'
            + cls
            + '" style="--color-bg:'
            + color
            + ";--color-border:"
            + color
            + '"></div><div><span>'
            + escape(key.capitalize())
            + "</span><span>"
            + escape(str(row[key]))
            + "</span></div></div>"
        )
    return (
        '<div class="cn-chart-tooltip"><div>'
        + escape(label)
        + "</div><div>"
        + rows
        + "</div></div>"
    )


def legend(slug):
    source = DATA[slug]
    labels = (
        [str(row[source["categoryKey"]]) for row in source["dataset"]]
        if source["categoryKey"] == "browser"
        else [key.capitalize() for key in source["series"]]
    )
    return (
        '<div class="chart-legend">'
        + "".join(
            '<div><div style="background:var(--ui-chart-series-'
            + ("secondary" if i % 2 else "primary")
            + ')"></div>'
            + escape(label)
            + "</div>"
            for i, label in enumerate(labels)
        )
        + "</div>"
    )


def fixture(slug, mode="ready", indicator=None, rtl=False):
    u = read(LIB / "components" / slug / "ux.json")
    graph = (
        ('<div data-slot="chart" aria-hidden="true">' + plot(slug) + "</div>")
        if mode == "ready"
        else '<p data-part="chart-feedback" role="status">'
        + (
            "Chart data could not be loaded. Retry the request."
            if mode == "error"
            else "No chart data available."
        )
        + "</p>"
    )
    return (
        '<figure data-part="chart-figure" data-chart-kind="'
        + slug
        + '"'
        + (' dir="rtl"' if rtl else "")
        + ' aria-labelledby="'
        + slug
        + '-title" aria-describedby="'
        + slug
        + '-summary"><figcaption data-part="chart-caption" id="'
        + slug
        + '-title">'
        + escape(slug + " source sample")
        + '</figcaption><p data-part="chart-summary" id="'
        + slug
        + '-summary">'
        + escape(u["chartSpecificInterpretation"])
        + "</p>"
        + graph
        + table(slug, mode != "ready")
        + (tooltip(slug, indicator) if indicator else "")
        + legend(slug)
        + "</figure>"
    )


for slug in DATA:
    root = "ChartContainer"
    ref = slug.replace("-", "_") + "ReferenceComposition"
    parts = {}
    for name, selector, decl, owner in [
        ("figure", '[data-part="chart-figure"]', ref, "caller composition"),
        ("caption", '[data-part="chart-caption"]', ref, "caller composition"),
        ("summary", '[data-part="chart-summary"]', ref, "caller composition"),
        ("plot", '[data-slot="chart"]', root, "actual source wrapper"),
        ("data-scroll", '[data-part="chart-table-scroll"]', ref, "caller composition"),
        ("data-table", '[data-part="chart-table"]', ref, "caller composition"),
        ("feedback", '[data-part="chart-feedback"]', ref, "caller composition"),
        (
            "tooltip",
            ".cn-chart-tooltip",
            "ChartTooltipContent",
            "actual source wrapper",
        ),
        (
            "tooltip-indicator",
            '.cn-chart-tooltip [style*="--color-bg"]',
            "ChartTooltipContent",
            "actual source inline variable binding",
        ),
        (
            "legend",
            ".chart-legend",
            "ChartLegendContent",
            "caller className on actual source wrapper",
        ),
    ]:
        parts[name] = {
            "kind": "element",
            "declaration": decl,
            "selector": selector,
            "ownership": owner,
            "description": name.replace("-", " ").capitalize()
            + "; no native document identity participates in the runtime binding.",
        }
    node, radius = NATIVE[slug]
    add_tokens(
        slug + "-frame",
        {
            "radius": dim(
                observed(slug, node, "cornerRadius.0"),
                "Native selected example Card radius; page catalog chrome is excluded.",
            )
        },
    )
    css = (
        (COMMON if slug == "chart" else '@import url("../chart/layout.css");\n')
        + '[data-part="chart-figure"][data-chart-kind="'
        + slug
        + '"]{border-radius:var('
        + prop(slug + "-frame.radius")
        + ");}\n"
    )
    stories = []
    for name, mode, indicator, rtl in [
        ("source-data", "ready", None, False),
        ("empty", "empty", None, False),
        ("error", "error", None, False),
        ("rtl", "ready", None, True),
        ("tooltip-dot", "ready", "dot", False),
        ("tooltip-line", "ready", "line", False),
        ("tooltip-dashed", "ready", "dashed", False),
    ]:
        stories.append(
            {
                "id": name,
                "name": name.replace("-", " ").capitalize(),
                "inputs": {
                    "referenceData": slug,
                    "mode": mode,
                    "indicator": indicator,
                    "dir": "rtl" if rtl else "ltr",
                },
                "visualState": "default",
                "fixture": {"html": fixture(slug, mode, indicator, rtl)},
                "steps": [],
                "expectation": "Complete exact source table is continuously available in ready state; explicit empty/error replaces both data and supplementary graph. Static SVG is a straight-segment/scaled data illustration, not a claim to reproduce Recharts interpolation.",
            }
        )
    author(
        slug,
        parts=parts,
        css=css,
        stories=stories,
        default=fixture(slug),
        runtime=(
            {
                "--color-bg": {
                    "source": "ChartTooltipContent inline style indicatorColor",
                    "purpose": "Actual source resolves color override, payload.fill, item.color; caller supplies safe valid CSS color.",
                },
                "--color-border": {
                    "source": "ChartTooltipContent inline style indicatorColor",
                    "purpose": "Same actual resolved indicator color for dashed/line border.",
                },
            }
            if slug == "chart"
            else {}
        ),
        variants={
            "chartKind": {"callerAttribute": "data-chart-kind", "value": slug},
            "dataState": {"callerState": ["ready", "empty", "error"]},
            "indicator": {"prop": "indicator", "values": ["dot", "line", "dashed"]},
            "theme": {
                "source": "ChartStyle uses .dark ancestor; host must provide it for config.theme and data-theme for semantic tokens."
            },
        },
        layout="Each family is an explicit Recharts composition using the real ChartContainer, Tooltip and Legend wrappers. The chosen native example Card corner is retained; catalog page dimensions and individual bar/path node coordinates are not layout contracts. Plot width is fluid with a chosen260px block extent,12/16px ticks and a complete captioned data table. Static fixtures derive geometry from source data; straight segments stand in for runtime natural interpolation and are identified as illustrations. The actual React target preserves source chart type and dataset. Radar uses an explicit70% outer radius to leave room between its April label and the real legend. Figure gap12/inset16, tooltip8px radius/10px inset and accessible scrollable table are explicit reference choices, not invented universal Figma measurements. Source tooltip actual cn-chart-tooltip class and inline --color-bg/--color-border, including dot/line/dashed, are retained; transient content remains supplementary. Source legend receives a caller className. Series colors are explicit semantic roles; no color alone conveys data. ChartStyle theme selectors require .dark context, while semantic token aliases use data-theme; the target supplies both. The reference passes Pie rootTabIndex=-1 because Recharts Pie otherwise emits a tab stop even with chart accessibilityLayer=false; this prevents an aria-hidden focus target while preserving supplementary pointer hints. No chart role slider/progressbar or focusable graph is invented. Full exact table remains primary, SVG hidden, no animation required; empty/error states never imply zero data.",
        measurements=[
            {
                "sourceNodeId": node,
                "observed": "Native selected Card corner "
                + str(radius)
                + "px and1px border; catalog framing excluded.",
                "decision": "Fluid figure/plot and exact source data, explicit caller typography/tooltip/layout choices.",
                "semanticTokens": ["components." + slug + "-frame.radius"],
            }
        ],
    )
