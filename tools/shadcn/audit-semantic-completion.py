"""Audit semantic contracts, actual replay bindings and preserved provenance.

Capture is an explicit receipt operation after actual BrowserOS replay, never a
substitute for browser execution. Normal reruns only verify frozen hashes.
"""

import argparse
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from coverage import LIB, ROOT, read, write, sha
from tools.libraries.semantic_contract import inspect, css_import_closure
from tools.libraries.semantic_tokens import flatten, render

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--capture-runtime", action="store_true")
args = parser.parse_args()
index = read(LIB / "library.json")
replay_path = LIB / "validation/semantic-final-runtime-replay.json"
replay = read(replay_path)
assert replay["result"] == "PASS", "An actual complete replay is required"
refs = list(index["components"].values())
slugs = {Path(ref).parent.name for ref in refs}
records = [
    record for run in replay["runs"].values() for record in run.get("records", [])
]
assert len(records) == len({r["family"] for r in records}) == 69
assert {r["family"] for r in records} == slugs
assert all(run["result"] == "PASS" for run in replay["runs"].values())
assert replay["nativeContextPointer"]["actualAction"], "Native pointer stage required"

leading = [
    "component.json",
    "interface.json",
    "layout.css",
    "stories.json",
    "accessibility.html",
    "accessibility.rules.json",
    "behavior.scxml",
    "ux.json",
]
inputs = {replay_path}
for ref in refs:
    folder = (LIB / ref).parent
    inputs.update(folder / name for name in leading)
    inputs.update(
        folder / name
        for name in [
            "figma/traceability.json",
            "figma/source-specimens.json",
            "figma/figma-observations.json",
        ]
    )
    inputs.update(css_import_closure(folder / "layout.css", LIB))
inputs.update(
    LIB / name
    for name in [
        "library.json",
        "tokens.json",
        "tokens.css",
        "fonts.css",
        "sources/manifest.json",
        "sources/react-api-inventory.json",
        "figma/source-inventory.json",
        "figma/token-observations.json",
    ]
)
app = ROOT / "apps/shadcn-reference-lab"
inputs.update(path for path in (app / "src").rglob("*") if path.is_file())
inputs.update(
    [
        app / "vite.config.js",
        app / "source-bindings.json",
        app / "package.json",
        app / "package-lock.json",
    ]
)
inputs.update((ROOT / "tools/shadcn").glob("semantic-*-browser.js"))
inputs.add(ROOT / "tools/shadcn/semantic-menu-context-setup.js")
inputs.update(path for path in (LIB / "assets/fonts").rglob("*") if path.is_file())
bindings_path = LIB / "validation/semantic-final-runtime-bindings.json"
if args.capture_runtime:
    assert not bindings_path.exists(), "Archive a superseded receipt before recapture"
    write(
        bindings_path,
        {
            "format": "shadcn-semantic-runtime-bindings/1",
            "result": "CAPTURED_AFTER_ACTUAL_REPLAY",
            "families": sorted(slugs),
            "inputs": {p.relative_to(ROOT).as_posix(): sha(p) for p in sorted(inputs)},
            "scope": "Exact final source/target/CSS/font/fixture/replay inputs; executing this receipt operation does not execute or claim new browser checks.",
        },
    )
bindings = read(bindings_path)
errors = []


def require(value, message):
    if not value:
        errors.append(message)


require(
    set(bindings["inputs"]) == {p.relative_to(ROOT).as_posix() for p in inputs},
    "Runtime receipt input closure differs",
)
for path, digest in bindings["inputs"].items():
    require(
        (ROOT / path).is_file() and sha(ROOT / path) == digest,
        "Stale runtime replay input " + path,
    )
require(
    index.get("componentConvention") == "semantic-component/1",
    "Library convention gate missing",
)
rows = []
for ref in refs:
    folder = (LIB / ref).parent
    c = read(folder / "component.json")
    require(
        c["status"] == "complete" and c.get("convention") == "semantic-component/1",
        "Unmigrated " + folder.name,
    )
    result = inspect(folder, c, LIB)
    closure = css_import_closure(folder / "layout.css", LIB)
    parts = c["partBindings"]
    require(set(parts) == set(c["anatomy"]), "Part identity drift " + folder.name)
    trace = read(folder / "figma/traceability.json")
    require(
        set(trace["parts"]) == set(parts),
        "Missing inverse source mapping " + folder.name,
    )
    specimens = read(folder / "figma/source-specimens.json")
    require(
        bool(specimens.get("stories")), "Native specimen inventory lost " + folder.name
    )
    require(
        bool(trace.get("specimenMappings")),
        "Native-to-semantic fixture mapping lost " + folder.name,
    )
    rows.append(
        {
            "family": folder.name,
            "gate": result,
            "parts": parts,
            "ownSelectors": closure[(folder / "layout.css").resolve()]["selectors"],
            "cssOwners": {
                p.relative_to(LIB).as_posix(): {
                    "sha256": sha(p),
                    "selectorCount": len(v["selectors"]),
                    "selectors": v["selectors"],
                }
                for p, v in closure.items()
            },
            "sourceSpecimens": len(specimens["stories"]),
            "traceabilitySha256": sha(folder / "figma/traceability.json"),
            "runtimeRecord": next(
                key
                for key, run in replay["runs"].items()
                if any(r["family"] == folder.name for r in run.get("records", []))
            ),
        }
    )

spec = importlib.util.spec_from_file_location(
    "coupling_audit", ROOT / "tools/shadcn/audit-domain-coupling.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
coupling = module.audit()
require(
    coupling["counts"]["affectedFamilies"] == 0 and coupling["counts"]["findings"] == 0,
    "Leading source-dependent runtime identity remains",
)
require(
    not coupling["tokens"]["nativeCoordinateGroupPresent"]
    and coupling["tokens"]["embeddedSourceVariableMetadata"] == 0,
    "Source metadata remains in leading DTCG",
)
write(LIB / "validation/domain-coupling-final.json", coupling)
tokens = read(LIB / "tokens.json")
require(
    (LIB / "tokens.css").read_text() == render(tokens), "DTCG/CSS export value drift"
)
# Preserve typed legacy values, while allowing explicitly migrated CSS bindings and
# source metadata to leave the leading contract. The sample width is evidence.
old = dict(flatten(read(LIB / "validation/history/tokens-v1.json")))
now = dict(flatten(tokens))
observations = dict(flatten(read(LIB / "figma/token-observations.json")))
for name, row in old.items():
    if name == "input.specimenWidth":
        require(
            name not in now and observations[name]["$value"] == row["$value"],
            "Retired sample width evidence lost",
        )
    else:
        require(
            name in now
            and all(now[name][key] == row[key] for key in ["$type", "$value"]),
            "Legacy visual value changed " + name,
        )
source_coverage = read(LIB / "validation/source-coverage.json")
require(
    source_coverage["overall"] == "PASS_LIMITED" and not source_coverage["errors"],
    "Native inventory/FIG/PNG coverage failed",
)
require(
    source_coverage["inventorySha256"] == sha(LIB / "figma/source-inventory.json"),
    "Native source coverage binding stale",
)
result = {
    "format": "shadcn-semantic-final-acceptance/1",
    "overall": "PASS_LIMITED" if not errors else "FAIL",
    "release": False,
    "counts": {
        "families": len(rows),
        "complete": sum(read(LIB / ref)["status"] == "complete" for ref in refs),
        "freshRuntimeFamilies": len(records),
        "sourceCouplingFindings": coupling["counts"]["findings"],
        "parts": sum(len(r["parts"]) for r in rows),
        "canonicalFixtures": sum(r["gate"]["fixtures"] for r in rows),
        "currentRuntimeInputHashes": len(bindings["inputs"]),
    },
    "runtimeReplaySha256": sha(replay_path),
    "runtimeBindingsSha256": sha(bindings_path),
    "sourceCoverageSha256": sha(LIB / "validation/source-coverage.json"),
    "families": rows,
    "errors": errors,
    "limits": [
        "Bounded mature-library reference contracts and concrete source recipes; no universal framework/device/AT certification.",
        "Canonical HTML/CSS fixtures are reusable domain projections. Actual behavior comes from separately bound pinned React/primitive adapters.",
        "Figma measurements, hashes, native specimen inventory and inverse mappings are retained only as dedicated evidence.",
        "Calendar attached-ref repair, source API quirks and deliberate caller composition remain explicit; pinned upstream source bytes are unchanged.",
    ],
}
write(LIB / "validation/semantic-final-acceptance.json", result)
print(result["overall"], result["counts"])
for error in errors:
    print(error)
raise SystemExit(bool(errors))
