"""Keep native source identifiers in evidence, with semantic UX source authority."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from coverage import ROOT, LIB, read, write, sha, archive_record

changed = []
profiles = read(ROOT / "tools/completeness/profiles.json")["profiles"]
for ref in read(LIB / "library.json")["components"].values():
    folder = (LIB / ref).parent
    if read(folder / "component.json").get("convention") != "semantic-component/1":
        continue
    ux = read(folder / "ux.json")
    basis = ux.get("basis")
    if not isinstance(basis, str) or not basis.startswith("Native source page "):
        continue
    archive_record(folder)
    trace = read(folder / "figma/traceability.json")
    trace.setdefault("retiredLeadingProvenance", {})["uxBasis"] = basis
    write(folder / "figma/traceability.json", trace)
    ux["basis"] = (
        "Pinned React/primitive sources lead API, lifecycle and semantics; native visual observations and explicit reference decisions are mapped in figma/traceability.json."
    )
    ux["classification"] = "source-bound-reference-with-explicit-decisions"
    write(folder / "ux.json", ux)
    record = read(folder / "validation/completeness.json")
    for requirement in profiles[record["profile"]]["requirements"]:
        if requirement["domain"] == "ux":
            for evidence in record["requirements"][requirement["id"]].get(
                "evidence", []
            ):
                evidence["sha256"] = sha(folder / "ux.json")
    write(folder / "validation/completeness.json", record)
    changed.append(folder.name)
print("Moved native UX provenance to dedicated evidence:", ", ".join(changed))
