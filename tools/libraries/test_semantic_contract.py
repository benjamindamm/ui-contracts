import json, tempfile, unittest
from pathlib import Path
from tools.libraries import semantic_contract as policy

ROOT = Path(__file__).resolve().parents[2]


class SemanticContractTests(unittest.TestCase):
    def test_library_required_convention_cannot_be_omitted_by_complete_component(self):
        (self.root / "library.json").write_text(
            json.dumps({"componentConvention": policy.CONVENTION})
        )
        self.component.update(status="complete")
        self.component.pop("convention")
        with self.assertRaises(policy.SemanticError) as caught:
            policy.inspect(self.folder, self.component, self.root)
        self.assertEqual(caught.exception.code, "LIBRARY_COMPONENT_CONVENTION_REQUIRED")

    def test_library_requirement_allows_explicit_complete_contract(self):
        (self.root / "library.json").write_text(
            json.dumps({"componentConvention": policy.CONVENTION})
        )
        self.component.update(status="complete")
        self.assertEqual(
            policy.inspect(self.folder, self.component, self.root)["convention"],
            policy.CONVENTION,
        )

    def test_legacy_library_without_opt_in_keeps_its_bounded_convention(self):
        self.component.pop("convention")
        self.component["status"] = "complete"
        self.assertEqual(
            policy.inspect(self.folder, self.component, self.root)["convention"],
            "component-layout-1",
        )

    def test_explicit_library_migration_draft_is_not_forced_complete(self):
        (self.root / "library.json").write_text(
            json.dumps({"componentConvention": policy.CONVENTION})
        )
        self.component.pop("convention")
        self.component["status"] = "draft"
        self.assertEqual(
            policy.inspect(self.folder, self.component, self.root)["semanticParts"],
            "not-declared",
        )

    def add_css_import(self, relative, content):
        imported = self.root / relative
        imported.parent.mkdir(parents=True, exist_ok=True)
        imported.write_text(content)
        css = self.folder / "layout.css"
        css.write_text('@import "../../' + relative + '";' + css.read_text())
        return imported

    def assert_semantic_error(self, code):
        with self.assertRaises(policy.SemanticError) as caught:
            policy.inspect(self.folder, self.component, self.root)
        self.assertEqual(caught.exception.code, code)

    def test_imported_component_selectors_need_their_own_fixtures(self):
        self.add_css_import("shared.css", ".foreign-part{color:inherit}")
        result = policy.inspect(self.folder, self.component, self.root)
        self.assertEqual(result["cssImportFiles"], 3)

    def test_nested_import_cannot_hide_source_selectors(self):
        self.add_css_import("shared.css", '@import "nested.css";')
        (self.root / "nested.css").write_text('[data-figma-node="1:2"]{width:4px}')
        self.assert_semantic_error("SOURCE_DOM_SELECTOR")

    def test_imported_css_cannot_hide_source_custom_properties(self):
        self.add_css_import("shared.css", ":root{--figma-width:4px}")
        self.assert_semantic_error("SOURCE_CSS_CUSTOM_PROPERTY")

    def test_imported_css_missing_variable_fails_even_with_fallback(self):
        self.add_css_import("shared.css", ".foreign{width:var(--missing,4px)}")
        self.assert_semantic_error("SEMANTIC_CSS_TOKEN_UNRESOLVED")

    def test_dependency_cannot_borrow_consumers_local_variable(self):
        self.add_css_import("shared.css", ".foreign{width:var(--consumer-only)}")
        css = self.folder / "layout.css"
        css.write_text(css.read_text() + ":root{--consumer-only:4px}")
        self.assert_semantic_error("SEMANTIC_CSS_TOKEN_UNRESOLVED")

    def test_runtime_variable_must_be_documented_by_imported_owner(self):
        dependency = self.add_css_import(
            "components/dependency/layout.css",
            ".foreign{width:var(--primitive-width)}",
        )
        owner = {
            "visualContract": {
                "runtimeProperties": {
                    "--primitive-width": {
                        "source": "primitive.ts",
                        "purpose": "Measured popup width",
                    }
                }
            }
        }
        (dependency.parent / "component.json").write_text(json.dumps(owner))
        policy.inspect(self.folder, self.component, self.root)
        (dependency.parent / "component.json").write_text("{}")
        self.assert_semantic_error("SEMANTIC_CSS_TOKEN_UNRESOLVED")

    def test_import_local_variables_resolve_through_dependencies(self):
        self.add_css_import(
            "shared.css", '@import url("values.css");.foreign{width:var(--local)}'
        )
        (self.root / "values.css").write_text(":root{--local:4px}")
        policy.inspect(self.folder, self.component, self.root)

    def test_css_import_cycle_is_rejected(self):
        self.add_css_import("shared.css", '@import "shared.css";')
        self.assert_semantic_error("SEMANTIC_CSS_IMPORT_CYCLE")

    def test_css_import_cannot_escape_library(self):
        self.add_css_import("shared.css", '@import "../outside.css";')
        self.assert_semantic_error("SEMANTIC_CSS_IMPORT_ESCAPE")

    def test_missing_css_import_is_rejected(self):
        self.add_css_import("shared.css", '@import "missing.css";')
        self.assert_semantic_error("SEMANTIC_CSS_IMPORT_MISSING")

    def test_css_import_symlink_is_rejected(self):
        imported = self.add_css_import("shared.css", "")
        imported.unlink()
        imported.symlink_to(self.root / "tokens.css")
        self.assert_semantic_error("SEMANTIC_CSS_IMPORT_SYMLINK")

    def test_remote_css_import_is_rejected(self):
        self.add_css_import("shared.css", '@import "https://example.com/style.css";')
        self.assert_semantic_error("SEMANTIC_CSS_IMPORT_UNSUPPORTED")

    def test_story_index_selects_one_visible_repeated_part(self):
        story = {
            "fixture": {
                "html": '<div><div data-part="panel" tabindex="0" hidden>Hidden</div><div data-part="panel" tabindex="0">Visible</div></div>'
            },
            "steps": [
                {"action": "focus", "part": "panel", "index": 1, "keyboard": True}
            ],
        }
        tree = policy.fixture_states(
            story, {"panel": {"kind": "element", "selector": '[data-part="panel"]'}}
        )
        focused = tree.xpath("//*[@data-uc-focus-visible]")
        self.assertEqual(len(focused), 1)
        self.assertEqual(focused[0].text, "Visible")

    def test_story_focus_rejects_hidden_target_and_hidden_ancestor(self):
        for markup in [
            '<div hidden tabindex="0" data-part="panel">Hidden</div>',
            '<div hidden><button data-part="panel">Hidden child</button></div>',
        ]:
            with self.subTest(markup=markup), self.assertRaises(
                policy.SemanticError
            ) as caught:
                policy.fixture_states(
                    {
                        "fixture": {"html": markup},
                        "steps": [{"action": "focus", "part": "panel"}],
                    },
                    {"panel": {"kind": "element", "selector": '[data-part="panel"]'}},
                )
            self.assertEqual(
                caught.exception.code, "SEMANTIC_STORY_FOCUS_TARGET_INVALID"
            )

    def test_story_action_index_requires_existing_integer_candidate(self):
        for index in [-1, 2, True, "0"]:
            with self.subTest(index=index), self.assertRaises(
                policy.SemanticError
            ) as caught:
                policy.fixture_states(
                    {
                        "fixture": {
                            "html": '<button data-part="control">Save</button>'
                        },
                        "steps": [
                            {"action": "focus", "part": "control", "index": index}
                        ],
                    },
                    {
                        "control": {
                            "kind": "element",
                            "selector": '[data-part="control"]',
                        }
                    },
                )
            self.assertEqual(
                caught.exception.code, "SEMANTIC_STORY_ACTION_INDEX_INVALID"
            )

    def test_balanced_native_and_svg_fixture_markup_is_accepted(self):
        for markup in (
            '<label><input type="text">Name<br><img src="x" alt=""></label>',
            '<svg viewBox="0 0 24 24"><path d="M0 0"/><circle r="2"/></svg>',
            '<template><div><!-- commentary --><span>Text &amp; value</span></div></template>',
        ):
            policy.validate_fixture_markup(markup, "test")

    def test_recovery_mode_cannot_hide_fixture_closing_mismatch(self):
        for markup in (
            '<div data-slot="select-item-text">Text</span>',
            '<div><span>Text</div></span>',
            '<div>Text',
            '<input></input>',
            '<div/>',
            '<svg><path></svg>',
        ):
            with self.subTest(markup=markup):
                with self.assertRaises(policy.SemanticError) as caught:
                    policy.validate_fixture_markup(markup, "test")
                self.assertEqual(caught.exception.code, "SEMANTIC_FIXTURE_MARKUP_INVALID")

    def test_story_markup_is_checked_before_recovering_dom(self):
        story = json.loads((self.folder / "stories.json").read_text())
        story["stories"][0]["fixture"]["html"] = '<button data-part="control">Save</span>'
        self.write("stories.json", story)
        self.assert_semantic_error("SEMANTIC_FIXTURE_MARKUP_INVALID")

    def test_accessibility_template_markup_is_checked_before_recovering_dom(self):
        (self.folder / "accessibility.html").write_text(
            '<button data-part="control">Save</span>'
        )
        self.assert_semantic_error("SEMANTIC_FIXTURE_MARKUP_INVALID")

    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        self.folder = self.root / "components/control"
        self.folder.mkdir(parents=True)
        self.component = {
            "convention": policy.CONVENTION,
            "anatomy": {"control": "Named native action"},
            "partBindings": {
                "control": {
                    "kind": "element",
                    "selector": '[data-part="control"]',
                    "declaration": "Control",
                }
            },
            "visualContract": {"tokens": {"height": "control.height"}},
        }
        self.write("component.json", self.component)
        self.write(
            "interface.json",
            {
                "modules": [
                    {
                        "declarations": [
                            {"name": "Control", "cssParts": [{"name": "control"}]}
                        ]
                    }
                ]
            },
        )
        self.write(
            "stories.json",
            {
                "format": "ui-contract-stories/1",
                "stories": [
                    {
                        "id": "enabled",
                        "fixture": {
                            "html": '<button data-part="control">Save</button>'
                        },
                    }
                ],
            },
        )
        (self.folder / "accessibility.html").write_text(
            '<template><button data-part="control">Save</button></template>'
        )
        (self.folder / "layout.css").write_text(
            '@import "../../tokens.css";[data-part="control"]{min-block-size:var(--ui-control-height)}'
        )
        (self.root / "tokens.json").write_text(
            json.dumps(
                {
                    "control": {
                        "height": {
                            "$type": "dimension",
                            "$value": {"value": 32, "unit": "px"},
                            "$extensions": {
                                "org.ui-contracts.css": {
                                    "customProperty": "--ui-control-height"
                                }
                            },
                        }
                    }
                }
            )
        )
        (self.root / "tokens.css").write_text(":root{--ui-control-height:32px}")

    def write(self, name, data):
        (self.folder / name).write_text(json.dumps(data))

    def run_policy(self):
        return policy.inspect(self.folder, self.component, self.root)

    def reject(self, code):
        with self.assertRaises(policy.SemanticError) as caught:
            self.run_policy()
        self.assertEqual(caught.exception.code, code)

    def test_bound_semantic_part_and_token_and_real_fixture_pass(self):
        self.assertEqual(self.run_policy()["resolvedTokenProperties"], 1)

    def test_original_accordion_and_four_controls_are_rejected(self):
        snapshot = (
            ROOT / "libraries/shadcn/validation/history/domain-decoupling-v1/components"
        )
        for slug in ["accordion", "button", "checkbox", "switch", "input"]:
            with self.subTest(slug=slug), self.assertRaises(policy.SemanticError):
                policy.source_identities(
                    snapshot / slug,
                    json.loads((snapshot / slug / "component.json").read_text()),
                )

    def test_native_provenance_outside_leading_files_and_legitimate_words_are_legal(
        self,
    ):
        (self.folder / "figma").mkdir()
        self.write(
            "figma/figma-observations.json", {"node": "1827:3337", "Figma": "evidence"}
        )
        self.component["description"] = (
            "Works with a FigmaIcon child; Figma remains evidence."
        )
        self.write("component.json", self.component)
        self.run_policy()

    def test_source_node_and_page_selectors_rejected(self):
        for attr in ["data-figma-node", "data-figma-page"]:
            (self.folder / "layout.css").write_text(
                "[" + attr + '="1827:3337"]{height:1px}'
            )
            self.reject("SOURCE_DOM_SELECTOR")

    def test_source_css_namespace_rejected(self):
        (self.folder / "layout.css").write_text(".figma-button{height:32px}")
        self.reject("SOURCE_CSS_CLASS")

    def test_source_variable_namespace_rejected(self):
        (self.folder / "layout.css").write_text(
            '[data-part="control"]{height:var(--figma-height)}'
        )
        self.reject("SOURCE_CSS_CUSTOM_PROPERTY")

    def test_source_anatomy_identity_rejected(self):
        self.component["anatomy"] = {"source-1827-3337": "Trigger"}
        self.reject("SOURCE_ANATOMY_ID")

    def test_source_specimen_is_not_a_canonical_story(self):
        self.write(
            "stories.json",
            {
                "stories": [
                    {"id": "figma-1827-3337", "view": {"figmaNode": "1827:3337"}}
                ]
            },
        )
        self.reject("SOURCE_SPECIMEN_STORY")

    def test_missing_part_binding_rejected(self):
        self.component["partBindings"] = {}
        self.reject("SEMANTIC_PART_BINDINGS_INCOMPLETE")

    def test_unbound_part_selector_rejected(self):
        self.component["partBindings"]["control"]["selector"] = '[data-part="absent"]'
        self.reject("SEMANTIC_PART_UNBOUND")

    def test_cem_and_anatomy_part_sets_must_agree(self):
        self.write(
            "interface.json",
            {
                "modules": [
                    {
                        "declarations": [
                            {"name": "Control", "cssParts": [{"name": "unknown"}]}
                        ]
                    }
                ]
            },
        )
        self.reject("SEMANTIC_CEM_PART_MISSING")

    def test_story_needs_usable_html(self):
        self.write(
            "stories.json",
            {"format": "ui-contract-stories/1", "stories": [{"id": "enabled"}]},
        )
        self.reject("SEMANTIC_STORY_FIXTURE_MISSING")

    def test_unknown_var_even_with_fallback_is_rejected(self):
        (self.folder / "layout.css").write_text(
            '[data-part="control"]{height:var(--missing,32px)}'
        )
        self.reject("SEMANTIC_CSS_TOKEN_UNRESOLVED")

    def test_css_unknown_slot_rejected(self):
        (self.folder / "layout.css").write_text(
            '[data-slot="absent"]{height:var(--ui-control-height)}'
        )
        self.reject("SEMANTIC_CSS_STATE_WITHOUT_FIXTURE")

    def test_state_rule_needs_a_matching_fixture(self):
        (self.folder / "layout.css").write_text(
            '[data-part="control"]:disabled{height:var(--ui-control-height)}'
        )
        self.reject("SEMANTIC_CSS_STATE_WITHOUT_FIXTURE")

    def test_hover_step_matches_its_actual_bound_part(self):
        self.write(
            "stories.json",
            {
                "format": "ui-contract-stories/1",
                "stories": [
                    {
                        "id": "hovered",
                        "fixture": {
                            "html": '<button data-part="control">Save</button>'
                        },
                        "steps": [{"action": "hover", "part": "control"}],
                    }
                ],
            },
        )
        (self.folder / "layout.css").write_text(
            '@import "../../tokens.css";[data-part="control"]:hover{height:var(--ui-control-height)}'
        )
        self.run_policy()

    def test_semantic_tokens_require_a_real_css_export(self):
        (self.root / "tokens.css").unlink()
        self.reject("SEMANTIC_TOKEN_CSS_EXPORT_MISSING")

    def test_token_export_cannot_silently_change_domain_value(self):
        (self.root / "tokens.css").write_text(":root{--ui-control-height:31px}")
        self.reject("SEMANTIC_TOKEN_CSS_VALUE_DRIFT")

    def test_declared_but_unused_token_rejected(self):
        self.component["visualContract"]["tokens"]["unknown"] = "control.unknown"
        self.reject("SEMANTIC_TOKEN_BINDINGS_MISSING")

    def test_coordinate_tokens_and_embedded_variable_ids_stay_in_evidence(self):
        p = self.root / "tokens.json"
        data = json.loads(p.read_text())
        data["native"] = {}
        p.write_text(json.dumps(data))
        self.reject("SOURCE_TOKEN_METADATA_LEADING")

    def test_runtime_variable_requires_actual_source_and_purpose(self):
        self.component["visualContract"]["runtimeProperties"] = {"--panel-height": {}}
        self.reject("SEMANTIC_RUNTIME_PROPERTY_UNDOCUMENTED")

    def test_focus_story_cannot_invent_focus_on_passive_div(self):
        stories = json.loads((self.folder / "stories.json").read_text())
        stories["stories"][0]["fixture"]["html"] = '<div data-part="control">Save</div>'
        stories["stories"][0]["steps"] = [
            {"action": "focus", "part": "control", "keyboard": True}
        ]
        self.write("stories.json", stories)
        self.reject("SEMANTIC_STORY_FOCUS_TARGET_INVALID")

    def test_programmatic_focus_with_negative_tabindex_is_real_focusable_target(self):
        from lxml import html

        story = {
            "fixture": {"html": '<div data-part="panel" tabindex="-1">Panel</div>'},
            "steps": [{"action": "focus", "part": "panel", "keyboard": True}],
        }
        tree = policy.fixture_states(
            story, {"panel": {"kind": "element", "selector": '[data-part="panel"]'}}
        )
        self.assertTrue(tree.xpath("//*[@data-uc-focus-visible]"))

    def test_internal_validation_states_cannot_be_leading_fixtures(self):
        (self.folder / "accessibility.html").write_text(
            '<button data-part="control" data-uc-hover>Save</button>'
        )
        self.reject("VALIDATION_STATE_LEADING")

    def test_supported_child_and_descendant_binding_selectors(self):
        from lxml import html

        tree = html.fromstring(
            '<div data-slot="item"><h3><button>Open</button></h3></div>'
        )
        self.assertTrue(tree.xpath(policy.selector_xpath('[data-slot="item"] > h3')))
        self.assertTrue(tree.xpath(policy.selector_xpath('[data-slot="item"] button')))


class RelationalSelectorTests(unittest.TestCase):
    def test_direct_child_has_predicate_matches_real_child_only(self):
        from lxml import html

        selector = '[data-slot="group"]:has(> input[aria-invalid="true"])'
        direct = html.fromstring(
            '<div data-slot="group"><input aria-invalid="true"></div>'
        )
        nested = html.fromstring(
            '<div data-slot="group"><section><input aria-invalid="true"></section></div>'
        )
        sibling = html.fromstring(
            '<main><div data-slot="group"><input></div><input aria-invalid="true"></main>'
        )
        self.assertTrue(policy.selector_has_fixture(selector, [direct]))
        self.assertFalse(policy.selector_has_fixture(selector, [nested]))
        self.assertFalse(policy.selector_has_fixture(selector, [sibling]))
        self.assertNotIn("data-uc-has", html.tostring(direct).decode())

    def test_descendant_has_keeps_complete_outer_rule(self):
        from lxml import html

        tree = html.fromstring(
            '<main><div data-slot="group"><section><input type="text" disabled></section><svg></svg></div><svg></svg></main>'
        )
        self.assertTrue(
            policy.selector_has_fixture(
                '[data-slot="group"]:has(input:disabled) > svg', [tree]
            )
        )
        self.assertFalse(
            policy.selector_has_fixture(
                '[data-slot="other"]:has(input:disabled) > svg', [tree]
            )
        )


class SemanticThemeExportTests(unittest.TestCase):
    def test_component_aliases_rebound_inside_theme_scope(self):
        from tools.libraries.semantic_tokens import render

        token = lambda value, prop: {
            "$type": "color",
            "$value": value,
            "$extensions": {"org.ui-contracts.css": {"customProperty": prop}},
        }
        tokens = {
            "theme": {
                "light": {"secondary": token("#f5f5f5", "--theme-light")},
                "dark": {"secondary": token("#262626", "--theme-dark")},
            },
            "semantic": {
                "color": {"secondary": token("{theme.light.secondary}", "--secondary")}
            },
            "control": {
                "surface": token("{semantic.color.secondary}", "--control-surface")
            },
        }
        dark = render(tokens).split('[data-theme="dark"], .dark {')[1]
        self.assertIn("--secondary: var(--theme-dark);", dark)
        self.assertIn("--control-surface: var(--secondary);", dark)
        self.assertNotIn("--secondary: var(--theme-light);", dark)


if __name__ == "__main__":
    unittest.main()
