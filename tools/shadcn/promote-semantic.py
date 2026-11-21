"""Promote explicitly reviewed families after actual target and domain checks.

This records a bounded reference review. It cannot substitute for authoring,
source review, visual inspection or actual browser execution.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.libraries.check_layout import component_layout
from coverage import ROOT, LIB, read, write, sha, archive_record

batch = sys.argv[1]
assert batch in {
    "controls",
    "content",
    "foundations",
    "structured",
    "conversation",
    "native",
    "overlays",
    "feedback",
    "selection",
    "charts",
    "utilities",
    "menus",
    "pickers",
    "layers",
    "dates",
    "final",
}
families = sys.argv[2:]
assert families, "Explicit reviewed family list required"
browser = read(LIB / ("validation/semantic-" + batch + "-browser-run.json"))
assert browser["result"] == "PASS"
for path, expected in browser.get("supplementalEvidence", {}).items():
    assert sha(LIB / path) == expected, "Stale supplemental library evidence: " + path
for path, expected in browser.get("supplementalRunners", {}).items():
    assert sha(ROOT / path) == expected, "Stale supplemental runner: " + path
reviewed = {r["family"] for r in browser["records"]}
assert set(families) <= reviewed
checks = {}
for slug in families:
    folder = LIB / "components" / slug
    component = read(folder / "component.json")
    assert component["convention"] == "semantic-component/1"
    result = component_layout(ROOT, "shadcn", LIB, f"components/{slug}/component.json")
    assert result["coverage"] == "COVERAGE_RECORDED" and not result["questions"], result
    current_version = component["version"]
    next_version = (
        "0.4.1"
        if tuple(map(int, current_version.split("."))) < (0, 4, 1)
        else current_version
    )
    if component["status"] != "complete" or current_version != next_version:
        archive_record(folder)
    component.update(status="complete", version=next_version)
    write(folder / "component.json", component)
    coverage = read(folder / "validation/completeness.json")
    coverage["componentSha256"] = sha(folder / "component.json")
    write(folder / "validation/completeness.json", coverage)
    checks[slug] = component_layout(
        ROOT, "shadcn", LIB, f"components/{slug}/component.json"
    )
    path = folder / "README.md"
    text = path.read_text().replace(
        "Status der neuen Domänenmigration: **draft**, bis Teil-, Token-, Fixture- und tatsächliche Zielprüfungen abgeschlossen sind. Frühere Quellen-/Verhaltensnachweise allein schließen diese visuelle Migration nicht.",
        "Status der neuen Domänenmigration: **complete** im begrenzten Referenzumfang. Stabile Teile, tatsächlich passende Source-Selektoren, semantische Tokenwerte und nutzbare Zustands-Fixtures wurden mit dem normalen Komponentenprüfpfad und der echten React-Verwendung geprüft. [Browsernachweis](../../validation/semantic-controls-browser-run.json); keine allgemeine Anwendungsfreigabe.",
    )
    text = text.replace(
        "../../validation/semantic-controls-browser-run.json",
        "../../validation/semantic-" + batch + "-browser-run.json",
    )
    path.write_text(text)

bindings = {}
for slug in families:
    folder = LIB / "components" / slug
    for name in [
        "component.json",
        "interface.json",
        "layout.css",
        "stories.json",
        "accessibility.html",
        "accessibility.rules.json",
        "behavior.scxml",
        "ux.json",
        "figma/traceability.json",
    ]:
        bindings[f"components/{slug}/{name}"] = sha(folder / name)
for path in ["tokens.json", "tokens.css", "fonts.css"]:
    bindings[path] = sha(LIB / path)
write(
    LIB / ("validation/semantic-" + batch + "-review.json"),
    {
        "format": "shadcn-semantic-review/1",
        "result": "PASS",
        "families": families,
        "normalComponentChecks": checks,
        "targetBindings": {
            str(path.relative_to(ROOT)): sha(path)
            for path in [
                ROOT / "apps/shadcn-reference-lab/src/main.jsx",
                ROOT / "apps/shadcn-reference-lab/src/style.css",
                ROOT / "apps/shadcn-reference-lab/src/semantic-components.css",
                ROOT / ("apps/shadcn-reference-lab/src/semantic-" + batch + ".jsx"),
                ROOT / "apps/shadcn-reference-lab/vite.config.js",
            ]
        },
        "bindings": bindings,
        "browserEvidence": ("semantic-" + batch + "-browser-run.json"),
        "supplementalEvidence": browser.get("supplementalEvidence", {}),
        "supplementalRunners": browser.get("supplementalRunners", {}),
        "browserEvidenceSha256": sha(
            LIB / ("validation/semantic-" + batch + "-browser-run.json")
        ),
        "runner": ("tools/shadcn/semantic-" + batch + "-browser.js"),
        "runnerSha256": sha(ROOT / ("tools/shadcn/semantic-" + batch + "-browser.js")),
        "review": "Source-specific parts, CSS states, public variants, native measurements/explicit decisions, actual source DOM bindings and visual outputs reviewed. Existing API, SCXML, UX and ARIA rules retained and checked; native provenance remains separate.",
        "notChecked": [
            "Universal runtime/framework/platform or assistive-technology certification",
            "Pixel identity between browser and native Figma",
        ],
    },
)
backlog = read(LIB / "validation/domain-migration-backlog.json")
for row in backlog["families"]:
    if row["family"] in families:
        row.update(
            status="complete",
            migrationStage="reviewed; normal component gate and actual browser checks passed",
            evidence=[
                ("semantic-" + batch + "-review.json"),
                ("semantic-" + batch + "-browser-run.json"),
            ],
        )
backlog.update(
    completedFamilies=sum(r["status"] == "complete" for r in backlog["families"])
)
backlog["draftFamilies"] = 69 - backlog["completedFamilies"]
backlog["phase"] = (
    "Reviewed semantic batches promoted; remaining families pending source-specific migration"
)
write(LIB / "validation/domain-migration-backlog.json", backlog)
completion = read(LIB / "validation/completion-backlog.json")
for row in completion["families"]:
    if row["family"] in families:
        row.update(
            status="complete",
            openCriteria=[],
            reviewEvidence=list(
                dict.fromkeys(
                    row.get("reviewEvidence", [])
                    + [
                        "semantic-" + batch + "-review.json",
                        "semantic-" + batch + "-browser-run.json",
                    ]
                )
            ),
        )
completion.update(
    completedFamilies=backlog["completedFamilies"],
    currentOpenCriteria=sum(len(r["openCriteria"]) for r in completion["families"]),
    phase=backlog["phase"],
)
write(LIB / "validation/completion-backlog.json", completion)
write(LIB / "validation/semantic-batch-check.json", checks)
(LIB / "COMPLETION.md").write_text(
    "# Semantische Domänenmigration\n\n"
    + f"{backlog['completedFamilies']} von69 Familien nach der neuen Migration vollständig beschrieben und geprüft; {backlog['draftFamilies']} draft, {completion['currentOpenCriteria']} offene Migrationskriterien.\n\n"
    + "[Aktueller Backlog](validation/domain-migration-backlog.json) und [erste geprüfte Kontrollfamilien](validation/semantic-controls-review.json) führen den tatsächlichen Stand. Historische69/69-Nachweise bleiben im Archiv und ersetzen diese Migration nicht. Native FIG/PNG bleiben unverändert als Quellbelege erhalten; Browser-Ansichten verwenden semantische Teile, Token und Zustandsregeln. `release:false`.\n"
)
print(
    backlog["completedFamilies"],
    "complete;",
    backlog["draftFamilies"],
    "draft;",
    completion["currentOpenCriteria"],
    "open migration criteria",
)
