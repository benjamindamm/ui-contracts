"""Shared visual primitives own their semantics independently of any widget."""
from semantic_author import *

tokens = read(LIB / "tokens.json")
observations = read(LIB / "figma/token-observations.json")
trace = read(LIB / "figma/token-traceability.json")
definitions = [
    ("typography", "fontFamily", "font-family", "button", "font"),
    ("typography", "bodySize", "font-size-body", "button", "fontSize"),
    ("typography", "bodyLineHeight", "line-height-body", "button", "lineHeight"),
    ("typography", "normalWeight", "font-weight-normal", "input", "fontWeight"),
    ("typography", "mediumWeight", "font-weight-medium", "button", "fontWeight"),
    ("border", "width", "border-width", "button", "borderWidth"),
    ("focus", "width", "focus-width", "button", "borderWidth"),
    ("focus", "spread", "focus-spread", "button", "focusSpread"),
    ("focus", "shadow", "focus-shadow", "button", "focusShadow"),
    ("layout", "controlLabelGap", "control-label-gap", "checkbox", "labelGap"),
]
mappings = []
for group, key, property_name, source_group, source_key in definitions:
    original = observations[source_group][source_key]
    row = {
        "$type": original["$type"], "$value": copy.deepcopy(original["$value"]),
        "$description": "Shared " + group + " role; no component-specific dependency.",
        "$extensions": {"org.ui-contracts.css": {"customProperty": "--ui-" + property_name}},
    }
    tokens["semantic"].setdefault(group, {})[key] = row
    mappings.append({"token": "semantic."+group+"."+key, "sourceObservationToken": source_group+"."+source_key, "value": original["$value"], "decision": "Same observed primitive value, independently owned as a shared semantic role; changing Button styling does not change another widget's typography/border/focus contract."})
trace["sharedSemanticPrimitives"] = mappings
write(LIB / "tokens.json", tokens)
(LIB / "tokens.css").write_text(render(tokens))
write(LIB / "figma/token-traceability.json", trace)
print("authored", len(mappings), "shared independent semantic primitives")
