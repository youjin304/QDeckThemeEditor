import unittest
from layout_editor import apply_layout
from qdeck_theme_pack import check_layout, default_layout, validate
from qdeck_themes import from_seed


class HighlightTests(unittest.TestCase):
    def test_highlight_roundtrip_and_legacy_export(self):
        original = from_seed("#147257", "Test")
        for variant in (1, 2, 3):
            spec = dict(default_layout(), highlight=variant)
            theme = validate(apply_layout(original, spec))
            self.assertEqual(theme["layout"], spec)
            self.assertEqual(apply_layout(theme, default_layout()), original)
        with self.assertRaises(ValueError):
            check_layout(dict(default_layout(), highlight=True))
