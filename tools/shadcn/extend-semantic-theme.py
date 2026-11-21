"""Use the pinned native mode variables for semantic light/dark surfaces."""

from semantic_author import *

observations = LIB / "figma/variable-observations.json"
if not observations.exists():
    write(
        observations,
        {
            "format": "shadcn-variable-observations/1",
            "sourceSha256": "ccbe95f20f501389a322d0f6de2c90ca79126a33355f1b31e2b1dcc7c8e2b3d5",
            "reader": "@leogcode/figma-reader0.4.2",
            "collections": read(
                ROOT / ".runtime/shadcn-inventory/domain-variables.json"
            ),
        },
    )

collections = read(observations)["collections"]
variables = next(c for c in collections if c["name"] == "mode")["variables"]
names = [
    "secondary",
    "secondary-foreground",
    "muted",
    "accent",
    "accent-foreground",
    "destructive",
    "destructive-subtle",
]
tokens = read(LIB / "tokens.json")
trace = read(LIB / "figma/token-traceability.json")
extensions = []
for name in names:
    key = re.sub(r"-([a-z])", lambda m: m[1].upper(), name)
    variable = next(v for v in variables if v["name"] == name)
    for scheme in ["light", "dark"]:
        value = variable["values"][scheme + " mode"]
        color = value.get("resolved", value.get("value")).lstrip("#")
        alpha = int(color[6:8], 16) / 255 if len(color) == 8 else 1
        row = token(
            "color",
            {
                "colorSpace": "srgb",
                "components": [int(color[i : i + 2], 16) / 255 for i in [0, 2, 4]],
                "alpha": alpha,
            },
            "Semantic " + name + " surface/text in " + scheme + " theme.",
        )
        row["$extensions"] = {
            "org.ui-contracts.css": {
                "customProperty": prop("theme." + scheme + "." + key)
            }
        }
        tokens["theme"][scheme][key] = row
        extensions.append(
            {
                "token": "theme." + scheme + "." + key,
                "variableId": variable["id"],
                "sourceMode": scheme + " mode",
                "observed": value,
            }
        )
    tokens["semantic"]["color"][key] = {
        "$type": "color",
        "$value": "{theme.light." + key + "}",
        "$extensions": {
            "org.ui-contracts.css": {"customProperty": prop("color." + key)}
        },
    }
trace["modeExtensions"] = extensions
trace["modeDecision"] = (
    "Use actual mode-variable values for dark surfaces/text. Native8-bit alpha26/255 represents the approximately10% destructive light surface, preserved separately from layer opacity0.1."
)
write(LIB / "tokens.json", tokens)
(LIB / "tokens.css").write_text(render(tokens))
write(LIB / "figma/token-traceability.json", trace)
print("bound", len(extensions), "native mode values to semantic color roles")
