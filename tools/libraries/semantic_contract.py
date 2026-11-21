"""Bounded source-independent component-part and CSS/token binding convention.

This checks explicitly declared semantic-component/1, not arbitrary CSS behavior
or upstream framework execution. Source citations/evidence are deliberately legal.
"""

import copy
import json
import re
import subprocess
from pathlib import Path
from html.parser import HTMLParser
from lxml import html
from cssselect import GenericTranslator, HTMLTranslator, SelectorError
from tools.libraries.semantic_tokens import render as token_css

CONVENTION = "semantic-component/1"
LEADING = [
    "component.json",
    "interface.json",
    "layout.css",
    "stories.json",
    "accessibility.html",
    "accessibility.rules.json",
    "behavior.scxml",
    "ux.json",
]


class SemanticError(ValueError):
    def __init__(self, code, detail):
        self.code = code
        super().__init__(detail)


def fail(code, detail):
    raise SemanticError(code, detail)


def source_identities(folder, component):
    # Canonical runtime identity is never a native document coordinate. Ordinary
    # prose such as “Figma” or an upstream FigmaIcon export remains permissible.
    for filename in LEADING:
        p = folder / filename
        if not p.exists():
            continue
        s = p.read_text()
        if filename.endswith(".css"):
            s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
        for code, pattern in [
            ("SOURCE_DOM_SELECTOR", r"\[\s*data-figma-(?:node|page)\b"),
            (
                "VALIDATION_STATE_LEADING",
                r"data-uc-(?:has|hover|focus|active|placeholder)",
            ),
            ("SOURCE_CSS_CLASS", r'\.figma-[\w-]+|class\s*=\s*["\'][^"\']*\bfigma-'),
            ("SOURCE_CSS_CUSTOM_PROPERTY", r"--figma-[\w-]+"),
        ]:
            if re.search(pattern, s, re.I):
                fail(code, filename)
        if filename == "stories.json":
            stories = json.loads(s)
            if (
                "figmaNode" in s
                or "figmaPage" in s
                or any(
                    re.fullmatch(r"figma-\d+-\d+", r.get("id", ""))
                    for r in stories.get("stories", [])
                )
            ):
                fail("SOURCE_SPECIMEN_STORY", filename)
    for name in component.get("anatomy", {}):
        if re.fullmatch(r"(?:source|figma|node)-\d+(?:[-:]\d+)+", name):
            fail("SOURCE_ANATOMY_ID", name)


def token_properties(tokens):
    result = {}

    def walk(node, path=()):
        if not isinstance(node, dict):
            return
        if "$value" in node:
            prop = (
                node.get("$extensions", {})
                .get("org.ui-contracts.css", {})
                .get("customProperty")
            )
            if prop:
                if not re.fullmatch(r"--[a-z][a-z0-9-]*", prop):
                    fail("SEMANTIC_TOKEN_PROPERTY_INVALID", prop)
                if prop in result:
                    fail("SEMANTIC_TOKEN_PROPERTY_DUPLICATE", prop)
                result[prop] = ".".join(path)
        for key, value in node.items():
            if not key.startswith("$"):
                walk(value, path + (key,))

    walk(tokens)
    return result


def selector_xpath(selector):
    """Declared part-binding subset: native tag/attribute compounds, child/descendant.

    CSS rules may use native state pseudos. Binding selectors deliberately name
    stable base parts, so pseudos, comma alternatives and positional IDs are absent.
    """
    if not isinstance(selector, str) or not selector.strip():
        fail("SEMANTIC_PART_SELECTOR_INVALID", str(selector))
    if "#" in selector or re.search(r"\[id\b", selector):
        fail("SEMANTIC_PART_INSTANCE_ID", selector)
    if "." in selector and not any(c in selector for c in ":,+~"):
        try:
            return GenericTranslator().css_to_xpath(selector)
        except SelectorError as error:
            fail("SEMANTIC_PART_SELECTOR_UNSUPPORTED", str(error))
    tokens = re.findall(r"\[[^\]]+\]|[^\s>]+|>", selector)
    segments = []
    axis = "//"
    compound = ""
    # Normalize separators without splitting quoted attribute values.
    chunks = re.split(r"\s*(>)\s*|\s+(?![^\[]*\])", selector.strip())
    chunks = [c for c in chunks if c]
    for chunk in chunks:
        if chunk == ">":
            axis = "/"
            continue
        m = re.fullmatch(
            r'([a-z][a-z0-9-]*|\*)?((?:\[[a-z][a-z0-9-]*(?:\s*=\s*(?:"[^"\[\]]*"|\'[^\'\[\]]*\'|[a-zA-Z0-9_-]+))?\])*)',
            chunk,
        )
        if not m:
            fail("SEMANTIC_PART_SELECTOR_UNSUPPORTED", selector)
        tag = m[1] or "*"
        pred = []
        for attr in re.finditer(
            r'\[([a-z][a-z0-9-]*)(?:\s*=\s*("[^"]*"|\'[^\']*\'|[^\]]+))?\]', m[2]
        ):
            key, value = attr.groups()
            if value is None:
                pred.append("@" + key)
            else:
                value = value.strip().strip("\"'")
                if '"' in value or "'" in value:
                    fail("SEMANTIC_PART_SELECTOR_UNSUPPORTED", selector)
                pred.append("@" + key + '="' + value + '"')
        segments.append(axis + tag + "".join("[" + p + "]" for p in pred))
        axis = "//"
    return "".join(segments)


def css_inventory(path):
    helper = Path(__file__).with_name("semantic-css.mjs")
    try:
        return json.loads(
            subprocess.check_output(
                ["node", str(helper), str(path)], text=True, stderr=subprocess.PIPE
            )
        )
    except (OSError, subprocess.CalledProcessError, json.JSONDecodeError) as error:
        fail("SEMANTIC_CSS_PARSE_FAILED", str(error))


def css_import_closure(path, root, inventories=None):
    """Read local CSS imports once and reject escapes, symlinks and cycles."""
    root = root.resolve()
    inventories = {} if inventories is None else inventories
    visiting = set()

    def visit(raw):
        resolved = raw.resolve()
        if not resolved.is_relative_to(root):
            fail("SEMANTIC_CSS_IMPORT_ESCAPE", str(raw))
        if any(p.is_symlink() for p in [raw, *raw.parents] if p.is_relative_to(root)):
            fail("SEMANTIC_CSS_IMPORT_SYMLINK", str(raw))
        if resolved in visiting:
            fail("SEMANTIC_CSS_IMPORT_CYCLE", str(resolved))
        if resolved in inventories:
            return
        if not resolved.is_file() or resolved.suffix != ".css":
            fail("SEMANTIC_CSS_IMPORT_MISSING", str(raw))
        visiting.add(resolved)
        inventory = css_inventory(resolved)
        imports = []
        for prelude in inventory["imports"]:
            match = re.match(
                r"""^(?:"([^"]+)"|'([^']+)'|url\(\s*(?:"([^"]+)"|'([^']+)'|([^\s)]+))\s*\))""",
                prelude,
            )
            if not match:
                fail("SEMANTIC_CSS_IMPORT_UNSUPPORTED", prelude)
            ref = next(value for value in match.groups() if value is not None)
            if re.search(r"[:?#\\]", ref) or Path(ref).is_absolute():
                fail("SEMANTIC_CSS_IMPORT_UNSUPPORTED", ref)
            target = resolved.parent / ref
            visit(target)
            imports.append(target.resolve())
        inventory["resolvedImports"] = imports
        inventories[resolved] = inventory
        visiting.remove(resolved)

    visit(path)
    return inventories


def check_css_closure(path, root, properties, expected, exported):
    root = root.resolve()
    inventories = css_import_closure(path, root)
    refs_all = set()
    for source, inventory in inventories.items():
        css = re.sub(r"/\*.*?\*/", "", source.read_text(), flags=re.S)
        for code, pattern in [
            ("SOURCE_DOM_SELECTOR", r"\[\s*data-figma-(?:node|page)\b"),
            ("SOURCE_CSS_CLASS", r"\.figma-[\w-]+"),
            ("SOURCE_CSS_CUSTOM_PROPERTY", r"--figma-[\w-]+"),
            (
                "VALIDATION_STATE_LEADING",
                r"data-uc-(?:has|hover|focus|active|placeholder)",
            ),
        ]:
            if re.search(pattern, css, re.I):
                fail(code, str(source.relative_to(root)))

        # Each file can use its own declarations and those of its imports.
        # A consumer's unrelated declarations cannot mask a broken dependency.
        reachable = set()

        def collect(current):
            if current in reachable:
                return
            reachable.add(current)
            for child in inventories[current]["resolvedImports"]:
                collect(child)

        collect(source)
        locals = {
            name for current in reachable for name in inventories[current]["properties"]
        }
        owner_path = source.parent / "component.json"
        owner = json.loads(owner_path.read_text()) if owner_path.is_file() else {}
        runtime = owner.get("visualContract", {}).get("runtimeProperties", {})
        if any(
            not isinstance(value, dict)
            or not value.get("source")
            or not value.get("purpose")
            for value in runtime.values()
        ):
            fail("SEMANTIC_RUNTIME_PROPERTY_UNDOCUMENTED", str(source))
        refs = set(re.findall(r"var\(\s*(--[\w-]+)", css))
        unknown = refs - set(properties) - locals - set(runtime)
        if unknown:
            fail(
                "SEMANTIC_CSS_TOKEN_UNRESOLVED",
                str(source) + ": " + ", ".join(sorted(unknown)),
            )
        refs_all.update(refs)
        # Token definitions themselves must equal the generated DTCG export.
        # Existing local component overrides are runtime/style projections.
    for prop in refs_all.intersection(properties):
        if prop not in exported:
            fail("SEMANTIC_TOKEN_CSS_EXPORT_MISSING", prop)
        if re.sub(r"\s+", "", expected[prop]) != re.sub(r"\s+", "", exported[prop]):
            fail("SEMANTIC_TOKEN_CSS_VALUE_DRIFT", prop)
    return len(inventories)


def fixture_states(story, bindings):
    tree = html.fromstring(story["fixture"]["html"])
    for step in story.get("steps", []):
        action = step.get("action")
        part = bindings.get(step.get("part"), {})
        if action not in {"hover", "focus", "press"}:
            continue
        if part.get("kind") != "element":
            fail("SEMANTIC_STORY_ACTION_PART_INVALID", step.get("part"))
        nodes = tree.xpath(selector_xpath(part["selector"]))
        if not nodes:
            fail("SEMANTIC_STORY_ACTION_TARGET_MISSING", step.get("part"))
        if "index" in step:
            index = step["index"]
            if type(index) is not int or index < 0 or index >= len(nodes):
                fail("SEMANTIC_STORY_ACTION_INDEX_INVALID", str(index))
            nodes = [nodes[index]]
        for node in nodes:
            if action == "hover":
                for ancestor in [node, *node.iterancestors()]:
                    ancestor.set("data-uc-hover", "")
            elif action == "focus":
                tag = str(node.tag).lower()
                native = tag in {
                    "button",
                    "input",
                    "select",
                    "textarea",
                    "summary",
                    "iframe",
                }
                native = native or (
                    tag in {"a", "area"} and node.get("href") is not None
                )
                editable = node.get("contenteditable") in {"", "true", "plaintext-only"}
                explicit = node.get("tabindex") is not None
                if (
                    node.get("disabled") is not None
                    or node.get("hidden") is not None
                    or any(
                        ancestor.get("hidden") is not None
                        for ancestor in node.iterancestors()
                    )
                    or (tag == "input" and node.get("type") == "hidden")
                    or not (native or editable or explicit)
                ):
                    fail("SEMANTIC_STORY_FOCUS_TARGET_INVALID", step.get("part"))
                node.set("data-uc-focus", "")
                if step.get("keyboard") is True:
                    node.set("data-uc-focus-visible", "")
                for ancestor in [node, *node.iterancestors()]:
                    ancestor.set("data-uc-focus-within", "")
            elif action == "press":
                node.set("data-uc-active", "")
    for node in tree.xpath("//*[@placeholder]"):
        if not node.get("value"):
            node.set("data-uc-placeholder-shown", "")
    return tree


def selector_has_fixture(selector, trees):
    # State annotation is an isolated structural model. Native browser tests must
    # separately establish that the real user action reaches the corresponding
    # pseudo-state; these attributes never enter leading HTML or target adapters.
    selector = re.sub(r"::(?:before|after|placeholder|marker)\b", "", selector)
    selector = re.sub(
        r":(focus-visible|focus-within|placeholder-shown|hover|focus|active)\b",
        lambda m: "[data-uc-" + m[1] + "]",
        selector,
    )
    # cssselect supports :has(tag), but not attribute predicates in its argument.
    # Evaluate that bounded, non-nested relational selector against isolated DOM
    # copies, then let the ordinary selector engine match the complete rule.
    # Child/descendant axes remain local to each candidate: an invalid sibling or
    # a nested input cannot satisfy a direct-child relationship by accident.
    trees = [copy.deepcopy(tree) for tree in trees]
    for index, match in reversed(
        list(enumerate(re.finditer(r":has\(([^()]*)\)", selector)))
    ):
        relative = match[1].strip()
        axis = "child::" if relative.startswith(">") else "descendant::"
        relative = relative[1:].strip() if relative.startswith(">") else relative
        if not relative or relative.startswith(("+", "~")) or "," in relative:
            fail("SEMANTIC_CSS_SELECTOR_UNSUPPORTED", selector)
        try:
            relation = HTMLTranslator().css_to_xpath(relative, prefix=axis)
        except SelectorError as error:
            fail("SEMANTIC_CSS_SELECTOR_UNSUPPORTED", str(error))
        marker = "data-uc-has-" + str(index)
        for tree in trees:
            for node in tree.iter():
                if isinstance(node.tag, str) and node.xpath(relation):
                    node.set(marker, "")
        selector = (
            selector[: match.start()] + "[" + marker + "]" + selector[match.end() :]
        )
    try:
        xpath = HTMLTranslator().css_to_xpath(selector)
    except SelectorError as error:
        fail("SEMANTIC_CSS_SELECTOR_UNSUPPORTED", str(error))
    return any(tree.xpath(xpath) for tree in trees)


def validate_fixture_markup(markup, locator):
    """Require explicitly balanced authored fixtures before recovery-mode parsing."""
    void_tags = {
        "area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr",
    }

    class FixtureParser(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.stack = []

        def handle_starttag(self, tag, attrs):
            if tag not in void_tags:
                self.stack.append(tag)

        def handle_startendtag(self, tag, attrs):
            # XML-style empty elements are permitted inside SVG/MathML.
            if tag not in void_tags and not any(
                parent in {"svg", "math"} for parent in self.stack
            ):
                fail("SEMANTIC_FIXTURE_MARKUP_INVALID", locator + ": self-closing " + tag)

        def handle_endtag(self, tag):
            if not self.stack or self.stack[-1] != tag:
                expected = self.stack[-1] if self.stack else "no open element"
                fail("SEMANTIC_FIXTURE_MARKUP_INVALID",
                     locator + ": closing " + tag + ", expected " + expected)
            self.stack.pop()

    parser = FixtureParser()
    parser.feed(markup)
    parser.close()
    if parser.stack:
        fail("SEMANTIC_FIXTURE_MARKUP_INVALID",
             locator + ": unclosed " + ", ".join(parser.stack))


def inspect(folder, component, root):
    source_identities(folder, component)
    library_path = root / "library.json"
    library = json.loads(library_path.read_text()) if library_path.exists() else {}
    required = library.get("componentConvention")
    if (
        required
        and component.get("status") == "complete"
        and component.get("convention") != required
    ):
        fail(
            "LIBRARY_COMPONENT_CONVENTION_REQUIRED",
            "Complete components must declare the library's required convention: "
            + required,
        )
    if component.get("convention") != CONVENTION:
        return {"convention": "component-layout-1", "semanticParts": "not-declared"}
    anatomy = component.get("anatomy", {})
    bindings = component.get("partBindings", {})
    if not anatomy or set(anatomy) != set(bindings):
        fail(
            "SEMANTIC_PART_BINDINGS_INCOMPLETE",
            "Every anatomy part needs exactly one explicit binding",
        )
    cem = json.loads((folder / "interface.json").read_text())
    declarations = {
        d["name"]: d for m in cem["modules"] for d in m.get("declarations", [])
    }
    parts = {p["name"] for d in declarations.values() for p in d.get("cssParts", [])}
    if set(anatomy) != parts:
        fail("SEMANTIC_CEM_PART_MISSING", ",".join(sorted(set(anatomy) ^ parts)))
    markup = (folder / "accessibility.html").read_text()
    validate_fixture_markup(markup, "accessibility.html")
    fixtures = [html.fromstring(markup)]
    stories = json.loads((folder / "stories.json").read_text())
    if stories.get("format") != "ui-contract-stories/1":
        fail(
            "SEMANTIC_STORY_FORMAT_INVALID",
            "Source specimens belong in figma/source-specimens.json",
        )
    for story in stories.get("stories", []):
        fixture = story.get("fixture", {})
        if not isinstance(fixture.get("html"), str) or not fixture["html"].strip():
            fail("SEMANTIC_STORY_FIXTURE_MISSING", story.get("id"))
        validate_fixture_markup(fixture["html"], "stories.json: " + str(story.get("id")))
        fixtures.append(fixture_states(story, bindings))
    for name, binding in bindings.items():
        if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", name):
            fail("SEMANTIC_PART_NAME_INVALID", name)
        if binding.get("declaration") not in declarations:
            fail("SEMANTIC_PART_DECLARATION_MISSING", name)
        kind = binding.get("kind")
        if kind == "element":
            xpath = selector_xpath(binding.get("selector"))
            if not any(tree.xpath(xpath) for tree in fixtures):
                fail("SEMANTIC_PART_UNBOUND", name)
        elif kind == "content":
            if (
                binding.get("ownerPart") not in bindings
                or bindings[binding["ownerPart"]].get("kind") != "element"
            ):
                fail("SEMANTIC_CONTENT_OWNER_MISSING", name)
        elif kind == "controller":
            if binding.get("selector") or not binding.get("description"):
                fail("SEMANTIC_CONTROLLER_BINDING_INVALID", name)
        else:
            fail("SEMANTIC_PART_BINDING_KIND_INVALID", name)
    tokens = json.loads((root / "tokens.json").read_text())
    if "native" in tokens or "org.ui-contracts.figma" in json.dumps(tokens):
        fail(
            "SOURCE_TOKEN_METADATA_LEADING",
            "Native coordinate/variable observations belong in evidence",
        )
    properties = token_properties(tokens)
    css = re.sub(r"/\*.*?\*/", "", (folder / "layout.css").read_text(), flags=re.S)
    inventory = css_inventory(folder / "layout.css")
    for selector in inventory["selectors"]:
        if not selector_has_fixture(selector, fixtures):
            fail("SEMANTIC_CSS_STATE_WITHOUT_FIXTURE", selector)
    runtime = component.get("visualContract", {}).get("runtimeProperties", {})
    if any(
        not isinstance(v, dict) or not v.get("source") or not v.get("purpose")
        for v in runtime.values()
    ):
        fail(
            "SEMANTIC_RUNTIME_PROPERTY_UNDOCUMENTED",
            "Runtime properties need actual source and purpose",
        )
    locals = set(re.findall(r"(?:^|[;{])\s*(--[\w-]+)\s*:", css))
    refs = set(re.findall(r"var\(\s*(--[\w-]+)", css))
    unknown = refs - set(properties) - locals - set(runtime)
    if unknown:
        fail("SEMANTIC_CSS_TOKEN_UNRESOLVED", ",".join(sorted(unknown)))
    partValues = {
        value
        for b in bindings.values()
        for value in re.findall(
            r'\[data-part\s*=\s*["\']?([a-z0-9-]+)', b.get("selector", "")
        )
    }
    for part in re.findall(r'\[data-part\s*=\s*["\']?([a-z0-9-]+)', css):
        if part not in partValues:
            fail("SEMANTIC_CSS_PART_UNBOUND", part)
    slots = {
        value
        for b in bindings.values()
        for value in re.findall(
            r'\[data-slot\s*=\s*["\']?([a-z0-9-]+)', b.get("selector", "")
        )
    }
    for slot in re.findall(r'\[data-slot\s*=\s*["\']?([a-z0-9-]+)', css):
        if slot not in slots:
            fail("SEMANTIC_CSS_PART_UNBOUND", slot)
    named = set(component.get("visualContract", {}).get("tokens", {}).values())
    paths = set(properties.values())
    if not named or named - paths:
        fail("SEMANTIC_TOKEN_BINDINGS_MISSING", ",".join(sorted(named - paths)))
    if named - {properties[prop] for prop in refs if prop in properties}:
        fail(
            "SEMANTIC_TOKEN_UNUSED",
            "Declared component token mapping must be consumed by its rules",
        )
    if not refs.intersection(properties):
        fail(
            "SEMANTIC_CSS_TOKEN_UNUSED",
            "Component rules must consume declared semantic tokens",
        )
    exportInventory = (
        css_inventory(root / "tokens.css") if (root / "tokens.css").is_file() else {}
    )
    exported = exportInventory.get("defaultProperties", {})
    missingExports = refs.intersection(properties) - set(exported)
    if missingExports:
        fail("SEMANTIC_TOKEN_CSS_EXPORT_MISSING", ",".join(sorted(missingExports)))
    expected = dict(
        re.findall(
            r"(--[a-z0-9-]+):\s*([^;\n]+);", token_css(tokens).split("}\n", 1)[0]
        )
    )
    for prop in refs.intersection(properties):
        if re.sub(r"\s+", "", expected[prop]) != re.sub(r"\s+", "", exported[prop]):
            fail("SEMANTIC_TOKEN_CSS_VALUE_DRIFT", prop)
    imported_files = check_css_closure(
        folder / "layout.css", root, properties, expected, exported
    )
    if not any("../../tokens.css" in value for value in inventory["imports"]):
        fail(
            "SEMANTIC_TOKEN_CSS_EXPORT_UNBOUND",
            "Standalone component CSS must import ../../tokens.css",
        )
    return {
        "convention": CONVENTION,
        "parts": len(bindings),
        "fixtures": len(fixtures) - 1,
        "matchedSelectors": len(inventory["selectors"]),
        "resolvedTokenProperties": len(refs.intersection(properties)),
        "runtimeProperties": len(runtime),
        "cssImportFiles": imported_files,
    }
