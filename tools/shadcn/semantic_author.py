"""Persist authored semantic visual/part/fixture decisions; never infer behavior."""

import json, re, copy, sys, subprocess, xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from coverage import LIB, ROOT, read, write, sha, archive_record, evidence
from tools.libraries.semantic_tokens import flatten, render


def prop(path):
    return (
        "--ui-" + re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", path.replace(".", "-")).lower()
    )


def token(type, value, description):
    return {"$type": type, "$value": value, "$description": description}


def dim(value, description):
    return token("dimension", {"value": value, "unit": "px"}, description)


def source_lookup(slug):
    p = LIB / "components" / slug / "figma/figma-observations.json"
    if slug in {"button", "checkbox", "switch", "input"}:
        p = LIB / "figma/existing-family-supplements" / f"{slug}.json"
    obs = read(p)
    lookup = {}

    def walk(n):
        lookup.setdefault(n["id"], n)
        # Prefer the richest detail observation, rather than an overview child stub.
        if len(str(n)) > len(str(lookup[n["id"]])):
            lookup[n["id"]] = n
        for child in n.get("children", []):
            walk(child)

    for n in obs.get("frames", []) + obs.get("parts", obs.get("details", [])):
        walk(n)
    return obs, lookup


def observed(slug, node, path):
    _, lookup = source_lookup(slug)
    value = lookup[node]
    for part in path.split("."):
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def add_tokens(slug, definitions):
    tokens = read(LIB / "tokens.json")
    history = LIB / "validation/history/semantic-tokens"
    history.mkdir(exist_ok=True)
    snapshot = history / (sha(LIB / "tokens.json") + ".json")
    if not snapshot.exists():
        snapshot.write_bytes((LIB / "tokens.json").read_bytes())
    component = {}
    for key, value in definitions.items():
        row = copy.deepcopy(value)
        row["$extensions"] = {
            "org.ui-contracts.css": {"customProperty": prop(slug + "." + key)}
        }
        component[key] = row
    tokens.setdefault("components", {})[slug] = component
    write(LIB / "tokens.json", tokens)
    (LIB / "tokens.css").write_text(render(tokens))


def css_token_bindings(css):
    tokens = dict(flatten(read(LIB / "tokens.json")))
    properties = {
        row["$extensions"]["org.ui-contracts.css"]["customProperty"]: path
        for path, row in tokens.items()
    }
    return {
        name.removeprefix("--ui-"): properties[name]
        for name in sorted(set(re.findall(r"var\(\s*(--[\w-]+)", css)))
        if name in properties
    }


def author(
    slug,
    *,
    parts,
    css,
    stories,
    default,
    layout,
    variants=None,
    measurements=None,
    sourcePartMap=None,
    runtime=None,
):
    layout = re.sub(r"([a-z]{3,})(?=[0-9])", r"\1 ", layout).replace(
        "BaseUI1.9", "BaseUI 1.9"
    )
    f = LIB / "components" / slug
    c = read(f / "component.json")
    if (
        c.get("convention") == "semantic-component/1"
        and c["status"] == "complete"
        and "--revise" not in sys.argv
    ):
        raise ValueError("Explicit revision required " + slug)
    archive_record(f)
    native = f / "figma/source-specimens.json"
    if not native.exists():
        native.write_bytes((f / "stories.json").read_bytes())
    cem = read(f / "interface.json")
    declarations = {
        d["name"]: d for m in cem["modules"] for d in m.get("declarations", [])
    }
    for d in declarations.values():
        d["cssParts"] = []
    for name, binding in parts.items():
        if binding["declaration"] not in declarations:
            raise ValueError(
                "Unknown actual declaration " + slug + "/" + binding["declaration"]
            )
        declarations[binding["declaration"]]["cssParts"].append(
            {
                "name": name,
                "description": binding["description"]
                + " Semantic adapter part; actual React selector/ownership is in component.partBindings, not a promised Shadow DOM export.",
            }
        )
    write(f / "interface.json", cem)
    c.update(
        convention="semantic-component/1",
        version="0.4.0",
        status="draft",
        anatomy={key: value["description"] for key, value in parts.items()},
        partBindings=parts,
        visualContract={
            "tokens": css_token_bindings(css),
            "runtimeProperties": runtime or {},
            "layoutPolicy": layout,
            "variants": variants or {},
            "sourceTraceability": "figma/traceability.json",
        },
    )
    write(f / "component.json", c)
    (f / "layout.css").write_text(
        '@import "../../tokens.css";\n\n' + css.strip() + "\n"
    )
    formatted_css = subprocess.check_output(
        [
            "node",
            str(ROOT / "tools/libraries/semantic-css.mjs"),
            str(f / "layout.css"),
            "--format",
        ],
        text=True,
    )
    (f / "layout.css").write_text(formatted_css)
    (f / "accessibility.html").write_text(
        '<template data-component="'
        + c["id"].split(":", 1)[1]
        + '">'
        + default
        + "</template>\n"
    )
    write(
        f / "stories.json",
        {
            "format": "ui-contract-stories/1",
            "componentId": c["id"],
            "purpose": "Source-independent reusable semantic fixtures. Static HTML specifies expected anatomy/state; actual pinned React adapter and protocol cases separately establish behavior.",
            "stories": stories,
        },
    )
    rules = read(f / "accessibility.rules.json")
    for key in ["semantics", "referenceComposition"]:
        if key in rules:
            rules[key] = default
    rules["semanticParts"] = {
        key: {
            k: v
            for k, v in binding.items()
            if k in ["kind", "selector", "ownerPart", "description"]
        }
        for key, binding in parts.items()
    }
    rules["visualStateMapping"] = variants or {}
    write(f / "accessibility.rules.json", rules)
    u = read(f / "ux.json")
    retired_provenance = {}
    old_trace = f / "figma/traceability.json"
    if old_trace.exists():
        retired_provenance.update(read(old_trace).get("retiredLeadingProvenance", {}))
    if str(u.get("basis", "")).startswith("Native source page "):
        retired_provenance["uxBasis"] = u["basis"]
        u["basis"] = (
            "Pinned React/primitive sources lead API, lifecycle and semantics; native visual observations and explicit reference decisions are mapped in figma/traceability.json."
        )
        u["classification"] = "source-bound-reference-with-explicit-decisions"
    u["visualContract"] = {
        "layoutPolicy": layout,
        "parts": "component.json#/partBindings",
        "tokenBindings": "component.json#/visualContract/tokens",
        "sourceEvidence": "figma/traceability.json",
    }
    # Retire imported coordinate-token directions while preserving actual rules.
    for key, value in list(u.items()):
        if isinstance(value, str):
            u[key] = re.sub(
                r"DTCG\s+`?/native/[^`\s.;]+`?",
                "semantic DTCG tokens (source measurements remain in figma/traceability.json)",
                value,
            )
    write(f / "ux.json", u)
    obs, _ = source_lookup(slug)
    specimens = read(native)
    mappings = []
    for specimen in specimens.get("stories", []):
        node = specimen.get("view", {}).get("figmaNode")
        if not node:
            continue
        name = specimen.get("name", "")
        state = (
            "disabled"
            if "Disabled" in name
            else (
                "focused"
                if re.search("Focus", name, re.I)
                else "hovered" if "Hover" in name else "default"
            )
        )
        matching = [s["id"] for s in stories if s.get("visualState") == state]
        if not matching:
            matching = [stories[0]["id"]]
        sourcePart = specimen.get("view", {}).get("part")
        target = (sourcePartMap or {}).get(sourcePart, list(parts))
        mappings.append(
            {
                "sourceNodeId": node,
                "sourcePartId": sourcePart,
                "sourceName": name,
                "semanticParts": target,
                "canonicalFixtures": matching,
                "decision": "Native depiction is evidence; source properties do not become runtime node selectors or an invented public state prop.",
            }
        )
    write(
        f / "figma/traceability.json",
        {
            "format": "shadcn-semantic-traceability/1",
            "sourceObservations": "figma-observations.json",
            "nativeSpecimens": "source-specimens.json",
            "sourceSha256": obs.get("sha256"),
            "parts": {
                key: {
                    "declaration": value["declaration"],
                    "selector": value.get("selector"),
                    "ownership": value.get("ownership", "actual wrapper"),
                }
                for key, value in parts.items()
            },
            "measurements": measurements or [],
            "retiredLeadingProvenance": retired_provenance,
            "specimenMappings": mappings,
            "decisions": [
                layout,
                "Semantic token scalar values are meaningful reusable metrics, never coordinate-keyed specimen dimensions. Widths in native specimen grids remain evidence unless explicitly adopted as a domain layout constraint.",
            ],
        },
    )
    r = read(f / "validation/completeness.json")
    r["componentSha256"] = sha(f / "component.json")
    requirements = r["requirements"]
    first = next(iter(c["visualContract"]["tokens"].values()))
    requirements["VIS-001"] = evidence(
        f, "../../tokens.json", "json-pointer", "/" + first.replace(".", "/")
    )
    requirements["VIS-002"] = evidence(
        f,
        "layout.css",
        "lines",
        "1:" + str(len((f / "layout.css").read_text().splitlines())),
    )
    # Every current requirement bound to a revised source gets its own fresh hash;
    # selectors and their substantive meaning stay intact unless separately reviewed.
    profiles = read(ROOT / "tools/completeness/profiles.json")["profiles"][
        r["profile"]
    ]["requirements"]
    sources = {
        "interface": "interface.json",
        "html": "accessibility.html",
        "ux": "ux.json",
        "css": "layout.css",
        "behavior": "behavior.scxml",
        "tokens": "../../tokens.json",
    }
    for req in profiles:
        for item in requirements[req["id"]].get("evidence", []):
            item["sha256"] = sha(f / sources[req["domain"]])
    write(f / "validation/completeness.json", r)
    (f / "README.md").write_text(
        "\n\n".join(
            [
                "# " + c["id"].split(":", 1)[1] + " · semantische Komponentenreferenz",
                u["purpose"],
                "Status der neuen Domänenmigration: **draft**, bis Teil-, Token-, Fixture- und tatsächliche Zielprüfungen abgeschlossen sind. Frühere Quellen-/Verhaltensnachweise allein schließen diese visuelle Migration nicht.",
                layout,
                "[Stabile Anatomie und tatsächliche Source-/Caller-Bindungen](component.json), [CEM](interface.json), [semantische Zustands-/Variantenregeln](layout.css), [brauchbare Fixtures](stories.json). Native Muster, Hashes und Messwerte bleiben vollständig separat in [Quellmustern](figma/source-specimens.json) und [Traceability](figma/traceability.json).",
                "Die veröffentlichten Props/Callbacks und der [führende SCXML-Aktor](behavior.scxml) bleiben die Quelle des tatsächlichen Verhaltens. [HTML/ARIA](accessibility.html) und [Projektionsregeln](accessibility.rules.json) benennen die konkrete Verwendung, einschließlich notwendiger Caller-Beschriftung. Selectorbindungen sind ein expliziter React-/DOM-Adaptervertrag, keine erfundenen automatischen Shadow-DOM-Exports.",
                u.get(
                    "sourceRule", json.dumps(u.get("decisions", []), ensure_ascii=False)
                ),
                u.get(
                    "keyboardAndFocus",
                    "Die vollständigen nativen Tastatur-/Fokusregeln bleiben in accessibility.rules.json und behavior.scxml gebunden.",
                ),
                "[Originale React-Quellen und Versionen](../../sources/manifest.json), [nativer FIG-/PNG-Beleg](figma/figma-observations.json) und [tatsächliches Source-Prüfziel](../../../../apps/shadcn-reference-lab/README.md). `release:false`; kein allgemeines Pixel-/Framework-/AT-Zertifikat.",
            ]
        )
        + "\n"
    )
    print("authored semantic", slug, len(parts), "parts", len(stories), "fixtures")
