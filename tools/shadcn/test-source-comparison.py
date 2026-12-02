import unittest
from source_comparison import imports, normalize, prose_claims


class ExtractionCountercases(unittest.TestCase):
    def test_truncated_preview_cannot_invent_imports(self):
        text = '```\nimport {\n```\n\nProse not an export.\n```\nimport { Button, buttonVariants } from "@/components/ui/button"\n```'
        self.assertEqual(imports(text, 'button'), ['Button', 'buttonVariants'])

    def test_caller_dependencies_are_separate(self):
        text = '```\nimport { Button } from "@/components/ui/button"\nimport { Dialog } from "@/components/ui/dialog"\n```'
        self.assertEqual(imports(text, 'dialog'), ['Dialog'])

    def test_type_keyword_is_not_an_export(self):
        self.assertEqual(imports('```\nimport { type CarouselApi, Carousel } from "@/components/ui/carousel"\n```', 'carousel'), ['Carousel','CarouselApi'])

    def test_normalization_preserves_substantive_differences(self):
        self.assertEqual(normalize('Use the `disabled` prop.'), normalize('Use the **disabled** prop.'))
        self.assertNotEqual(normalize('multiple=false'), normalize('multiple=true'))

    def test_code_and_frontmatter_are_not_prose_claims(self):
        text = '---\ntitle: Button\n---\n\nThis sentence documents a sufficiently long meaningful interface rule.\n\n```\nNot a paragraph even when it has more than forty-five characters.\n```'
        self.assertEqual(len(prose_claims(text)),1)


if __name__ == '__main__':
    unittest.main()
