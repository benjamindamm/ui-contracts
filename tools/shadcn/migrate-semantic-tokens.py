"""Move raw source-variable/coordinate records to evidence; keep semantic values."""

import re, copy
from coverage import LIB, read, write

if (
    read(LIB / "tokens.json").get("$extensions", {}).get("org.ui-contracts.convention")
    == "semantic-tokens/1"
):
    raise SystemExit(
        "Semantic token migration already applied; component token authors must merge new domain tokens instead of restoring imports."
    )
source = LIB / "figma/token-observations.json"
if not source.exists():
    write(source, read(LIB / "tokens.json"))
old = read(source)
tokens = {k: copy.deepcopy(v) for k, v in old.items() if k != "native"}


def kebab(value):
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", value).replace("_", "-").lower()


mapping = []


def clean(node, path=()):
    if not isinstance(node, dict):
        return
    if "$value" in node:
        raw = node.pop("$extensions", None)
        node["$extensions"] = {
            "org.ui-contracts.css": {"customProperty": "--ui-" + kebab("-".join(path))}
        }
        if raw:
            mapping.append(
                {
                    "token": ".".join(path),
                    "sourceMetadata": raw,
                    "value": node["$value"],
                    "decision": "Preserve semantic type/value; source variable identities are evidence only.",
                }
            )
        node.pop("$description", None)
    else:
        for key, value in node.items():
            if not key.startswith("$"):
                clean(value, path + (key,))


clean(tokens)
specimen = tokens["input"].pop("specimenWidth", None)
if specimen:
    mapping.append(
        {
            "removedLeadingToken": "input.specimenWidth",
            "value": specimen["$value"],
            "decision": "Fixed specimen container width is not an intrinsic input width; canonical input is fluid within caller layout.",
        }
    )
tokens["$extensions"] = {"org.ui-contracts.convention": "semantic-tokens/1"}
write(LIB / "tokens.json", tokens)
write(
    LIB / "figma/token-traceability.json",
    {
        "format": "shadcn-token-traceability/1",
        "source": "token-observations.json",
        "semanticMappings": mapping,
        "nativeCoordinateGroups": "Preserved in token-observations.json/native; not leading semantic tokens.",
    },
)
print("migrated source token metadata", len(mapping))
