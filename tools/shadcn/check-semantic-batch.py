"""Run the normal component entry point for selected semantic migrations."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.libraries.check_layout import component_layout
from coverage import ROOT, LIB, read, write, sha, archive_record

families = sys.argv[1:] or [
    Path(ref).parent.name
    for ref in read(LIB / "library.json")["components"].values()
    if read(LIB / ref).get("convention") == "semantic-component/1"
]
results = {}
for slug in families:
    folder = LIB / "components" / slug
    component = read(folder / "component.json")
    assert component.get("convention") == "semantic-component/1"
    record = read(folder / "validation/completeness.json")
    original_record = read(folder / "validation/completeness.json")
    for item in record["requirements"]["VIS-001"].get("evidence", []):
        item["sha256"] = sha(LIB / "tokens.json")
    record["componentSha256"] = sha(folder / "component.json")
    if record != original_record:
        archive_record(folder)
        write(folder / "validation/completeness.json", record)
    try:
        results[slug] = component_layout(
            ROOT, "shadcn", LIB, f"components/{slug}/component.json"
        )
    except Exception as error:
        results[slug] = {"error": str(error)}
write(LIB / "validation/semantic-batch-check.json", results)
for slug, result in results.items():
    print(slug, result)
if any("error" in row for row in results.values()):
    raise SystemExit(1)
