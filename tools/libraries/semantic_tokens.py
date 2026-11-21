"""DTCG scalar/alias serialization for the semantic CSS export convention."""

import json, re


def flatten(node, path=()):
    if not isinstance(node, dict):
        return
    if "$value" in node:
        yield ".".join(path), node
    for key, value in node.items():
        if not key.startswith("$"):
            yield from flatten(value, path + (key,))


def render(tokens):
    rows = dict(flatten(tokens))
    props = {
        path: row["$extensions"]["org.ui-contracts.css"]["customProperty"]
        for path, row in rows.items()
    }

    def css(path):
        row = rows[path]
        v = row["$value"]
        if isinstance(v, str) and re.fullmatch(r"\{[^{}]+\}", v):
            return "var(" + props[v[1:-1]] + ")"
        if row["$type"] == "dimension":
            return str(v["value"]) + v["unit"]
        if row["$type"] == "color":
            if isinstance(v, str):
                return v
            return (
                "rgb("
                + " ".join(
                    str(round(x * 255, 6)).rstrip("0").rstrip(".") if x else "0"
                    for x in v["components"]
                )
                + " / "
                + str(v.get("alpha", 1))
                + ")"
            )
        if row["$type"] == "fontFamily":
            return (
                json.dumps(v)
                if isinstance(v, str)
                else ", ".join(json.dumps(s) for s in v)
            )
        if row["$type"] == "duration":
            return str(v["value"]) + v["unit"]
        if isinstance(v, (int, float)):
            return str(v)
        raise ValueError("Unsupported semantic CSS token " + path)

    lines = [
        "/* Generated from semantic tokens.json; edit domain tokens, not this export. */",
        ":root {",
    ]
    font_stylesheet = (
        tokens.get("$extensions", {})
        .get("org.ui-contracts.css", {})
        .get("fontStylesheet")
    )
    if font_stylesheet:
        if not re.fullmatch(r"[a-z][a-z0-9-]*\.css", font_stylesheet):
            raise ValueError("Unsafe font stylesheet reference")
        lines.insert(1, '@import "./' + font_stylesheet + '";')
    lines += ["  " + props[path] + ": " + css(path) + ";" for path in rows]
    lines += ["}"]
    for scheme in ["light", "dark"]:
        lines += [
            '[data-theme="'
            + scheme
            + '"]'
            + (", .dark" if scheme == "dark" else "")
            + " {"
        ]
        for key in tokens.get("theme", {}).get(scheme, {}):
            semantic = "semantic.color." + key
            if semantic in props:
                lines += [
                    "  "
                    + props[semantic]
                    + ": var("
                    + props["theme." + scheme + "." + key]
                    + ");"
                ]
        # CSS resolves custom-property aliases at their declaration scope. Rebind
        # dependent component aliases inside each mode boundary so inherited root
        # values cannot freeze a light surface beneath a dark component host.
        for path, row in rows.items():
            value = row["$value"]
            if (
                isinstance(value, str)
                and re.fullmatch(r"\{[^{}]+\}", value)
                and not path.startswith("semantic.color.")
            ):
                lines += ["  " + props[path] + ": " + css(path) + ";"]
        lines += ["}"]
    return "\n".join(lines) + "\n"
