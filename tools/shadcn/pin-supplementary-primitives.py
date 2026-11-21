"""Pin explicitly needed installed primitive context modules without rewriting history."""

import json, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / "libraries/shadcn"
package = ROOT / "apps/shadcn-reference-lab/node_modules/@base-ui/react"
assert json.loads((package / "package.json").read_text())["version"] == "1.9.0"
manifest = LIB / "sources/manifest.json"
raw = manifest.read_bytes()
data = json.loads(raw)
history = LIB / "validation/history/source-manifests"
history.mkdir(exist_ok=True)
old = history / (hashlib.sha256(raw).hexdigest() + ".json")
if not old.exists():
    old.write_bytes(raw)
count = 0
for module in sys.argv[1:]:
    assert module in {"field", "direction-provider"}
    paths = [
        p
        for p in (package / module).rglob("*")
        if p.is_file() and (p.name.endswith(".d.ts") or p.suffix in {".js", ".mjs"})
    ]
    doc = package / "docs/react/components" / (module + ".md")
    if doc.exists():
        paths.append(doc)
    for source in paths:
        relative = source.relative_to(package).as_posix()
        target = (
            LIB
            / "sources/base-ui-1.9.0"
            / (("docs/" + module + ".md") if source == doc else relative)
        )
        target = Path(str(target) + ".source")
        payload = source.read_bytes()
        if target.exists():
            assert target.read_bytes() == payload, relative
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            count += 1
        data["files"][target.relative_to(LIB).as_posix()] = dict(
            sha256=hashlib.sha256(payload).hexdigest(),
            origin="npm:@base-ui/react@1.9.0/" + relative,
        )
for family in ["tabs", "toggle-group", "radio-group", "slider"]:
    entry = data["families"][family]
    entry["referenceContextModules"] = sorted(
        set(entry.get("referenceContextModules", []))
        | {"direction-provider"}
        | ({"field"} if family == "slider" else set())
    )
manifest.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print(
    count,
    "additional primary primitive files pinned;",
    len(data["files"]),
    "total source files",
)
