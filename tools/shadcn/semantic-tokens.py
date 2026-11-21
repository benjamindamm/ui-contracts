"""Deterministic CSS custom-property export for semantic DTCG values."""

import json, re
from coverage import LIB, read, write
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.libraries.semantic_tokens import flatten, render

if __name__ == "__main__":
    tokens = read(LIB / "tokens.json")
    if "semantic" not in tokens:
        tokens["semantic"] = {
            "color": {
                key: {
                    "$type": "color",
                    "$value": "{theme.light." + key + "}",
                    "$extensions": {
                        "org.ui-contracts.css": {
                            "customProperty": "--ui-color-"
                            + re.sub(r"([a-z])([A-Z])", r"\1-\2", key).lower()
                        }
                    },
                }
                for key in tokens["theme"]["light"]
            }
        }
    write(LIB / "tokens.json", tokens)
    (LIB / "tokens.css").write_text(render(tokens))
    print("exported", len(dict(flatten(tokens))), "semantic custom properties")
