import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from qdeck_theme_pack import MODES, load_theme, low_contrast, validate, library
from qdeck_themes import PRESETS, defaults, from_seed


class ThemePackTests(unittest.TestCase):
    def test_defaults_and_presets(self):
        self.assertEqual(defaults()["style"]["motion"], 0)
        for name, seed in PRESETS.items():
            theme = validate(from_seed(seed, name))
            for mode in MODES:
                self.assertFalse(low_contrast(theme[mode]), name)

    def test_reject_invalid_content(self):
        for key, bad in (("version", True), ("icons", {"search": "path"}),
                         ("icons", {"unknown": "x"}), ("script", "run"), ("name", [])):
            with self.assertRaises(ValueError):
                validate(dict(defaults(), **{key: bad}))
        for target, key, bad in (("style", "motion", 8), ("light", "card", "url(a)")):
            theme = defaults()
            theme[target][key] = bad
            with self.assertRaises(ValueError):
                validate(theme)

    def test_bad_saved_theme_does_not_hide_valid_theme(self):
        from unittest.mock import Mock
        cfg = Mock()
        cfg.get.return_value = [None, {}, defaults()]
        self.assertEqual(list(library(cfg)), ["我的主题"])

    def test_editor_to_player(self):
        from PySide6.QtWidgets import QApplication
        import qdeck_theme_editor as editor
        from qdeck_themes import encode_icon
        from qdeck_theme_pack import decode_icon
        with patch.dict("os.environ", {"QT_QPA_PLATFORM": "offscreen"}):
            app = QApplication.instance() or QApplication([])
        window = editor.ThemeEditor(None, defaults(), "light")
        window.load_image(str(Path(__file__).parents[1] / "data/icons/lucide/fan.png"))
        window.inputs["motion"].setCurrentIndex(2)
        window.variant.setCurrentIndex(1)
        self.assertEqual(window.mode, "dark")
        self.assertEqual(window.inputs["corners"].currentIndex(), 1)
        window.draft["icons"]["fan"] = encode_icon(Path(__file__).parents[1] / "data/icons/lucide/fan.png")
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "my.theme.json"
            with patch.object(editor, "dialog_file", return_value=str(path)):
                window.export_theme()
                theme = load_theme(path)
                self.assertNotIn(str(temp), json.dumps(theme))
                window.reset()
                window.import_theme()
                self.assertEqual(theme, window.snapshot())
                self.assertFalse(decode_icon(theme["icons"]["fan"]).isNull())
                self.assertEqual(theme["style"]["motion"], 2)
            path.write_bytes(b" " * 262145)
            with self.assertRaises(ValueError):
                load_theme(path)
        window.deleteLater()

    def test_published_templates(self):
        folder = Path(__file__).parents[1] / "templates"
        files = list(folder.glob("*.theme.json"))
        self.assertEqual(len(files), 6)
        for path in files:
            self.assertEqual(load_theme(path)["name"], path.name.split(".")[0])
