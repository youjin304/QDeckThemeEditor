import unittest
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from qdeck_theme_editor import ThemeEditor, defaults, button, label, ComboBox
from layout_editor import Designer, CardButton, apply_layout
from qdeck_theme_pack import validate, default_layout


class DesignerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.owner = ThemeEditor(None, defaults(), "light")
        self.dialog = Designer(self.owner, button, label, ComboBox)
        self.dialog.setAttribute(Qt.WidgetAttribute.WA_DontShowOnScreen)
        self.dialog.show()
        QTest.qWait(50)

    def tearDown(self):
        self.dialog.close()
        self.owner.deleteLater()
        self.app.processEvents()

    def test_drag_undo(self):
        d = self.dialog
        a, b = [d.findChild(CardButton,"card_"+key) for key in ("cpu","gpu")]
        QTest.mousePress(a, Qt.MouseButton.LeftButton)
        QTest.mouseRelease(a, Qt.MouseButton.LeftButton,
                           pos=a.mapFromGlobal(b.mapToGlobal(b.rect().center())))
        self.assertEqual(d.spec["rows"][1], ["gpu","cpu","memory"])
        d.undo()
        self.assertEqual(d.spec, default_layout())

    def test_export_and_restore(self):
        d = self.dialog
        d.preset(2)
        d.move(4)
        self.assertEqual(len(d.spec["rows"]), 6)
        d.move(5)
        theme = validate(apply_layout(self.owner.draft, d.spec))
        self.assertEqual(theme["version"],3)
        self.assertEqual(self.owner.draft["version"],1)
        d.reset()
        self.assertEqual(validate(apply_layout(theme, d.spec)), self.owner.draft)
