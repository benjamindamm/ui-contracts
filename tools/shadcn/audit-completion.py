"""Independent source/export/API/evidence integrity audit, not status-only acceptance."""

import json, re, hashlib, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from coverage import ROOT, LIB, read, write, sha

manifest = read(LIB / "sources/manifest.json")
api = read(LIB / "sources/react-api-inventory.json")["families"]
backlog = read(LIB / "validation/completion-backlog.json")
index = read(LIB / "library.json")
errors = []
surface = []
families = []


def require(condition, message):
    if not condition:
        errors.append(message)


npm = 0
for path, row in manifest["files"].items():
    require(sha(LIB / path) == row["sha256"], "Frozen source drift " + path)
    match = re.fullmatch(r"npm:(@[^/]+/[^@]+|[^@]+)@([^/]+)/(.*)", row["origin"])
    if match:
        package, version, relative = match.groups()
        installed = ROOT / "apps/shadcn-reference-lab/node_modules" / package / relative
        require(
            installed.is_file() and sha(installed) == row["sha256"],
            "Installed runtime source drift " + row["origin"],
        )
        npm += 1
bindings = read(ROOT / "apps/shadcn-reference-lab/source-bindings.json")
for path, digest in bindings["inputs"].items():
    require(manifest["files"][path]["sha256"] == digest, "Compiled input drift " + path)
for path, digest in bindings["outputs"].items():
    require(
        sha(ROOT / "apps/shadcn-reference-lab" / path) == digest,
        "Compiled output drift " + path,
    )
require(
    len(bindings["inputs"]) == len(bindings["outputs"]),
    "Every compiled source has actual output hash",
)
for ref in index["components"].values():
    folder = LIB / Path(ref).parent
    slug = folder.name
    c = read(folder / "component.json")
    record = read(folder / "validation/completeness.json")
    ux = read(folder / "ux.json")
    cem = read(folder / "interface.json")
    names = {d["name"] for m in cem["modules"] for d in m.get("declarations", [])}
    source = api[slug]
    missing = []
    for fn in source.get("functions", []) + source.get("supplementaryFunctions", []):
        require(
            fn["name"] in names, "Missing actual React part " + slug + "/" + fn["name"]
        )
    for name in source.get("exports", []) + source.get("supplementaryExports", []):
        if name in names:
            kind = "cem-component-or-public-alias"
        elif any(t["name"] == name for t in source.get("types", [])):
            kind = "typescript-type-export-preserved-in-source-inventory"
        else:
            aliases = [
                a
                for a in source.get("aliases", [])
                + source.get("supplementaryAliases", [])
                if a["name"] == name
            ]
            if aliases and aliases[0]["expression"].lstrip().startswith("cva("):
                kind = "visual-class-factory-preserved-in-source-inventory"
            else:
                kind = "UNCLASSIFIED"
                missing.append(name)
        surface.append({"family": slug, "export": name, "classification": kind})
    require(not missing, "Unmapped public exports " + slug + ":" + ",".join(missing))
    require(
        c["status"] == "complete"
        and record["componentSha256"] == sha(folder / "component.json"),
        "Unreviewed/stale component " + slug,
    )
    require(
        record["profileSha256"] == sha(ROOT / "tools/completeness/profiles.json"),
        "Stale profile " + slug,
    )
    require(
        all(v["status"] == "mapped" for v in record["requirements"].values()),
        "Unresolved criteria " + slug,
    )
    row = next(r for r in backlog["families"] if r["family"] == slug)
    evidence = []
    require(
        row["status"] == "complete" and not row["openCriteria"], "Backlog drift " + slug
    )
    for path in row["reviewEvidence"]:
        p = LIB / "validation" / path
        report = read(p)
        result = report.get(
            "result",
            report.get("overall", "PASS" if report.get("allPassed") is True else None),
        )
        require(
            path.startswith("history/")
            or result
            in {"PASS", "PASS_LIMITED", "LIMITED_REVIEW_PASSED_AFTER_RENDERER_REPAIR"},
            "Failed/missing review " + slug + "/" + path,
        )
        for pathKey, hashKey in [
            ("target", "targetSha256"),
            ("adapter", "adapterSha256"),
        ]:
            if hashKey in report:
                require(
                    sha(ROOT / report[pathKey]) == report[hashKey],
                    "Stale tested reference target " + path,
                )
        evidence.append({"path": path, "sha256": sha(p), "result": result})
    require(bool(evidence), "Missing substantive family review " + slug)
    families.append(
        {
            "family": slug,
            "profile": record["profile"],
            "componentSha256": sha(folder / "component.json"),
            "domains": {
                p: sha(folder / p)
                for p in [
                    "interface.json",
                    "behavior.scxml",
                    "accessibility.html",
                    "accessibility.rules.json",
                    "layout.css",
                    "ux.json",
                    "stories.json",
                ]
            },
            "reviewEvidence": evidence,
        }
    )
from tools.libraries.semantic_tokens import flatten

tokens = read(LIB / "tokens.json")
old = dict(flatten(read(LIB / "validation/history/tokens-v1.json")))
current = dict(flatten(tokens))
observations = read(LIB / "figma/token-observations.json")
observed = dict(flatten(observations))
for name, row in old.items():
    if name == "input.specimenWidth":
        require(
            name not in current and observed[name]["$value"] == row["$value"],
            "Retired native specimen width evidence lost",
        )
    else:
        require(
            name in current
            and all(current[name][key] == row[key] for key in ["$type", "$value"]),
            "Legacy typed visual value changed " + name,
        )
native = read(LIB / "validation/native-token-bindings.json")
snapshot = LIB / "validation/history/domain-decoupling-v1/tokens.json"
require(native["tokensSha256"] == sha(snapshot), "Archived native token binding drift")
require(
    observations["native"] == read(snapshot)["native"],
    "Native coordinate observations lost during separation",
)
# The canonical semantic gate and current actual69-family replay are mandatory,
# not inferred from statuses or the historical native-token binding receipt.
semantic_check = subprocess.run(
    [sys.executable, str(ROOT / "tools/shadcn/audit-semantic-completion.py")],
    cwd=ROOT,
    capture_output=True,
    text=True,
)
require(
    semantic_check.returncode == 0,
    "Current semantic contract/runtime closure failed: "
    + semantic_check.stdout
    + semantic_check.stderr,
)
semantic = read(LIB / "validation/semantic-final-acceptance.json")
require(
    semantic["overall"] == "PASS_LIMITED" and not semantic["errors"],
    "Semantic acceptance failed",
)
source = read(LIB / "validation/source-coverage.json")
require(
    source["overall"] == "PASS_LIMITED" and not source["errors"],
    "Native source inventory coverage failed",
)
layout = read(LIB / "validation/structure-check-current.json")
require(
    layout["overall"] == "PASS_LIMITED" and not layout["errors"],
    "Canonical layout/reference/schema/coverage failed",
)
require(
    len(families) == 69
    and backlog["completedFamilies"] == 69
    and backlog["currentOpenCriteria"] == 0,
    "Completion count mismatch",
)
# Protocol evidence contains the current actual machine hash, including every
# supplementary actor report rather than assuming a PASS label binds today.
protocolBindings = 0


def walk(value):
    global protocolBindings
    if isinstance(value, dict):
        if "behaviorSha256" in value and "component" in value:
            p = LIB / "components" / value["component"] / "behavior.scxml"
            require(
                p.is_file() and sha(p) == value["behaviorSha256"],
                "Stale protocol " + value["component"],
            )
            protocolBindings += 1
        for child in value.values():
            walk(child)
    elif isinstance(value, list):
        for child in value:
            walk(child)


for p in (LIB / "validation/contract-cases").glob("*.json"):
    if p.name == "layers-scxml-v1.json":
        archived = (
            LIB
            / "validation/history/domain-decoupling-v1/validation/contract-cases"
            / p.name
        )
        require(sha(p) == sha(archived), "Historical layer protocol bytes changed")
        require(
            (LIB / "validation/contract-cases/layers-scxml-v2.json").is_file(),
            "Missing corrected current layer protocol",
        )
        continue
    walk(read(p))
result = {
    "format": "shadcn-source-reference-completion-audit/1",
    "overall": "PASS_LIMITED" if not errors else "FAIL",
    "release": False,
    "counts": {
        "families": len(families),
        "complete": sum(
            read(LIB / ref)["status"] == "complete"
            for ref in index["components"].values()
        ),
        "draft": 0,
        "openCriteria": backlog["currentOpenCriteria"],
        "frozenSourceFiles": len(manifest["files"]),
        "installedRuntimeFilesCompared": npm,
        "compiledSourceInputs": len(bindings["inputs"]),
        "compiledOutputs": len(bindings["outputs"]),
        "currentProtocolHashesCompared": protocolBindings,
        "publicExportClassifications": len(surface),
    },
    "sourceManifestSha256": sha(LIB / "sources/manifest.json"),
    "apiInventorySha256": sha(LIB / "sources/react-api-inventory.json"),
    "runtimeBindingsSha256": sha(
        ROOT / "apps/shadcn-reference-lab/source-bindings.json"
    ),
    "runtimeReferenceFiles": {
        p.relative_to(ROOT).as_posix(): sha(p)
        for p in sorted((ROOT / "apps/shadcn-reference-lab/src").glob("*"))
        if p.is_file()
    },
    "legacyTypedVisualValuesPreserved": True,
    "retiredSampleWidth": "input.specimenWidth retained in figma/token-observations.json; not a reusable runtime width",
    "nativeTokenReceiptDisposition": "Historical native-token-bindings.json binds exact preserved pre-migration token snapshot; leading semantic tokens are checked separately",
    "semanticAcceptanceSha256": sha(LIB / "validation/semantic-final-acceptance.json"),
    "currentRuntimeReplayFamilies": semantic["counts"]["freshRuntimeFamilies"],
    "publicSurface": surface,
    "families": families,
    "errors": errors,
    "limits": [
        "Sufficient four-domain source reference and representative executable checks, not universal runtime, every prop combination, cross-platform or assistive-technology certification.",
        "HTML/CSS projections are semantic/design evidence, not standalone functioning Base UI adapters. Actual source runtime is separately bound.",
        "Calendar uses an explicit supported focus-ref adapter; raw pinned upstream defect and repaired month-boundary behavior are both preserved.",
        "Static native visual review does not establish Figma pixel identity or export additional icon distributions.",
    ],
}
write(LIB / "validation/completion-audit.json", result)
print(result["overall"], result["counts"])
print("\n".join(errors))
raise SystemExit(bool(errors))
