"""Standalone theme editor. Contains no hardware or application configuration access."""
import sys
import math
import json
from pathlib import Path

import qdeck_i18n as lang
from PySide6.QtCore import QSettings, QIODevice, QSaveFile, Qt
from PySide6.QtGui import QColor, QIcon, QPixmap
from PySide6.QtWidgets import (QColorDialog, QFrame, QGridLayout, QHBoxLayout,
                               QLineEdit, QVBoxLayout, QWidget)

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFileDialog,
                               QLabel, QPushButton, QGraphicsOpacityEffect)
from qdeck_theme_pack import ICONS, MODES, ROLES, STYLES, decode_icon, load_theme, low_contrast, validate
from qdeck_themes import PRESETS, defaults, encode_icon, from_seed, image_seeds

GAP, SECTION_GAP = 8, 16


class ComboBox(QComboBox):
    def paintEvent(self, event):
        super().paintEvent(event)
        from PySide6.QtGui import QPainter
        with QPainter(self) as painter:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(QColor("#545d6e"))
            x, y = self.width() - 15, self.height() // 2
            painter.drawLine(x - 4, y - 2, x, y + 2)
            painter.drawLine(x, y + 2, x + 4, y - 2)


class PanelDialog(QDialog):
    def __init__(self, owner, title):
        super().__init__(owner)
        self.setWindowTitle(title)
        self.body = QVBoxLayout(self)
        self.body.setContentsMargins(20, 18, 20, 18)
        self.body.setSpacing(12)
        self.body.addWidget(label(title, "section"))


def label(text, role="", numeric=False):
    w = QLabel(text)
    w.setTextFormat(Qt.TextFormat.PlainText)
    w.setProperty("role", role)
    return w


def button(text, callback, primary=False):
    b = QPushButton(text)
    b.setAutoDefault(False)
    b.setProperty("primary", primary)
    b.clicked.connect(callback)
    return b


def dialog_file(owner, title, directory="", filters="", save=False):
    chooser = QFileDialog.getSaveFileName if save else QFileDialog.getOpenFileName
    return chooser(owner, lang.tr(title), directory, filters)[0]


def chip(color):
    pixmap = QPixmap(16, 16)
    pixmap.fill(QColor(color))
    return QIcon(pixmap)


class ThemeEditor(PanelDialog):
    def __init__(self, owner, initial, mode):
        super().__init__(owner, "QDeck 主题编辑器 1.1.0")
        self.preferences = QSettings("QDeck", "ThemeEditor")
        selected = self.preferences.value("language", "system")
        lang.load(selected)
        header = self.body.takeAt(0).widget()
        bar = QHBoxLayout()
        bar.addWidget(header, 1)
        bar.addWidget(label("语言"))
        bar.addWidget(lang.selector(ComboBox(), selected,
                                    lambda code: self.preferences.setValue("language", code), self))
        self.body.addLayout(bar)
        self.setMinimumWidth(630)
        self.draft = validate(initial)
        self.image_choices = []
        self.mode = mode
        self.name = QLineEdit()
        self.name.setMaxLength(24)
        self.name.setPlaceholderText("给主题取个名字")
        self.name.setAccessibleName("主题名称")
        self.name.setText(self.draft["name"])
        self.name.setToolTip("修改名称可另存为新主题")
        top = QHBoxLayout()
        top.addWidget(self.name, 1)
        top.addWidget(button("从图片取色", self.pick_image, primary=True))
        top.addWidget(button("选主色", self.pick_seed))
        self.body.addLayout(top)
        presets = QHBoxLayout()
        for title, color in PRESETS.items():
            swatch = button(title, lambda checked=False, t=title, c=color: self.generate(c, t))
            swatch.setIcon(chip(color))
            presets.addWidget(swatch)
        self.body.addLayout(presets)
        self.samples = QWidget()
        self.sample_row = QHBoxLayout(self.samples)
        self.sample_row.setContentsMargins(0, 0, 0, 0)
        self.sample_row.addWidget(label("图片配色", "muted"))
        self.sample_buttons = []
        for i in range(3):
            option = button("方案 " + str(i+1), lambda checked=False, n=i: self.use_sample(n))
            self.sample_row.addWidget(option)
            self.sample_buttons.append(option)
        self.sample_row.addStretch()
        self.samples.hide()
        self.body.addWidget(self.samples)

        split = QHBoxLayout()
        split.setSpacing(SECTION_GAP)
        self.body.addLayout(split)
        self.preview = QFrame()
        self.preview.setObjectName("themePreview")
        self.preview.setMinimumWidth(250)
        left = QVBoxLayout(self.preview)
        left.addWidget(label("温控概览", "section"))
        self.tile = QFrame()
        self.tile.setObjectName("themeTile")
        self.tile_layout = QVBoxLayout(self.tile)
        self.tile_layout.addWidget(label("CPU   ·   温度趋势", "muted"))
        metric = QHBoxLayout()
        metric.addWidget(label("46 °C", "metric", numeric=True), 1)
        self.hero = QLabel()
        metric.addWidget(self.hero)
        self.tile_layout.addLayout(metric)
        bars = QHBoxLayout()
        bars.setSpacing(3)
        for i, height in enumerate((10, 14, 24, 21, 17, 26, 34, 30, 23, 18, 19, 26, 20, 15, 13)):
            bar = QFrame()
            bar.setProperty("sampleBar", True)
            bar.setFixedHeight(height)
            bars.addWidget(bar, 1, Qt.AlignmentFlag.AlignBottom)
        self.tile_layout.addLayout(bars)
        self.readings = QHBoxLayout()
        for role, value in (("ram", "内存 36%"), ("pagefile", "虚拟 8%"), ("gpu", "显存 15%")):
            item = label(value)
            item.setObjectName(role)
            self.readings.addWidget(item)
        self.tile_layout.addLayout(self.readings)
        left.addWidget(self.tile)
        action = label("主按钮预览")
        action.setAlignment(Qt.AlignmentFlag.AlignCenter)
        action.setObjectName("sampleAction")
        left.addWidget(action)
        self.effect_demo = label("◆   概览")
        self.effect_demo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.effect_demo.setFixedHeight(28)
        self.opacity = QGraphicsOpacityEffect(self.effect_demo)
        self.effect_demo.setGraphicsEffect(self.opacity)
        left.addWidget(self.effect_demo)
        self.phase = 0
        self.timer = QTimer(self, interval=50)
        self.timer.timeout.connect(self.animate)
        split.addWidget(self.preview, 1)
        form = QGridLayout()
        form.setSpacing(GAP)
        split.addLayout(form, 1)
        self.variant = ComboBox()
        self.variant.addItems(["浅色", "深色"])
        self.variant.setCurrentIndex(MODES.index(mode))
        self.variant.currentIndexChanged.connect(self.change_variant)
        form.addWidget(label("预览与编辑"), 0, 0)
        form.addWidget(self.variant, 0, 1)
        self.inputs = {}
        for i, key in enumerate(("corners", "density", "type", "motion"), 1):
            title, items = STYLES[key]
            box = ComboBox()
            box.setAccessibleName(title)
            box.addItems(items)
            box.currentIndexChanged.connect(lambda index, k=key: self.change_style(k, index))
            form.addWidget(label(title), i, 0)
            form.addWidget(box, i, 1)
            self.inputs[key] = box
        self.role = ComboBox()
        self.role.setAccessibleName("选择调色部位")
        self.role.setMaxVisibleItems(12)
        self.role.setMinimumWidth(185)
        self.role.setToolTip("选择要修改的界面颜色，再点击下方色块")
        for key, title in ROLES.items():
            self.role.addItem(title, key)
        self.role.setCurrentIndex(self.role.findData("accent"))
        self.role.currentIndexChanged.connect(self.show_role)
        form.addWidget(label("单独调色"), 5, 0)
        form.addWidget(self.role, 5, 1)
        self.color = button("", self.pick_role)
        self.color.setToolTip("点此选择颜色或输入十六进制色值")
        form.addWidget(self.color, 6, 1)
        form.addWidget(button("重置", self.reset), 6, 0)
        self.hint = label("", "muted")
        self.hint.setWordWrap(True)
        self.body.addWidget(self.hint)
        footer = QHBoxLayout()
        import layer_dialog, layout_editor
        footer.addWidget(button("排版与控件", lambda: layout_editor.configure(self, button, label, ComboBox, dialog_file)))
        footer.addWidget(button("角色与纹理", lambda: layer_dialog.configure(self, ComboBox, button, label, dialog_file)))
        footer.addWidget(button("图标与弹窗", self.customize))
        footer.addWidget(button("整页预览", lambda: layer_dialog.launch(self)))
        footer.addWidget(button("导入主题", self.import_theme))

        footer.addStretch()
        footer.addWidget(button("导出主题", self.export_theme, primary=True))
        self.body.addLayout(footer)
        self.render()
        lang.translate_tree(self)

    def change_variant(self, index):
        self.mode = MODES[index]
        self.render()

    def change_style(self, key, index):
        self.draft["style"][key] = index
        self.render()

    def show_role(self):
        value = self.draft[self.mode][self.role.currentData()]
        self.color.setText(value.upper())
        self.color.setIcon(chip(value))

    def animate(self):
        self.phase = (self.phase + 1) % 64
        wave = (1 - math.cos(self.phase * math.pi / 32)) / 2
        motion = self.draft["style"]["motion"]
        self.opacity.setOpacity(1 - .38 * wave if motion == 1 else 1)
        self.effect_demo.setContentsMargins(0, 0, 0, round(wave*5) if motion == 2 else 0)

    def render(self):
        self.timer.stop()
        if self.draft["style"]["motion"]:
            self.timer.start()
        self.animate()
        p = self.draft[self.mode]
        style = self.draft["style"]
        for key, control in self.inputs.items():
            control.blockSignals(True)
            control.setCurrentIndex(style[key])
            control.blockSignals(False)
        for i, key in enumerate(ROLES):
            self.role.setItemIcon(i, chip(p[key]))
        self.show_role()
        radius = (4, 12, 18)[style["corners"]]
        inset = (10, 16, 20)[style["density"]]
        self.tile_layout.setContentsMargins(inset, inset, inset, inset)
        self.preview.setStyleSheet("""
            #themePreview {{ background: {bg}; border-radius: 12px; }}
            #themeTile {{ background: {card}; border-radius: {radius}px; }}
            QLabel {{ color: {text}; }}
            QLabel[role="section"] {{ font-size: {heading}px; }}
            QLabel[role="muted"] {{ color: {muted}; }}
            QFrame[sampleBar="true"] {{ background: {cpu}; border-radius: 2px; }}
            #ram {{ color: {ram}; }} #gpu {{ color: {gpu}; }} #pagefile {{ color: {pagefile}; }}
            #sampleAction {{ background: {accent}; color: {on_accent}; padding: 8px; border-radius: {button}px; }}
        """.format(**p, radius=radius, button=(4, 8, 14)[style["corners"]], heading=15+style["type"]))
        from qdeck_theme_pack import picture
        layers = self.draft.get("layers", {})
        self.hero.setVisible("cpu" in layers)
        if "cpu" in layers:
            self.hero.setPixmap(picture(layers["cpu"]["image"]).scaledToWidth(52, Qt.TransformationMode.SmoothTransformation))
        if "layout" in self.draft:
            lang.put(self.hint, low_contrast(p) or f"主题 v3 · 自定义排版 · {len(layers)} 个装饰区域 · 需使用支持 v3 的主程序")
            return
        lang.put(self.hint, low_contrast(p) or (f"主题 v2 · {len(layers)} 个装饰区域 · 需要支持 v2 的 QDeck" if layers else "") or "图片仅在本机取色。单独调色只修改当前预览的浅色或深色方案。")

    def choose(self, color):
        return QColorDialog.getColor(QColor(color), self, "选取颜色",
                                     QColorDialog.ColorDialogOption.DontUseNativeDialog)

    def pick_role(self):
        p = self.draft[self.mode]
        key = self.role.currentData()
        color = self.choose(p[key])
        if color.isValid():
            p[key] = color.name()
            self.render()

    def pick_seed(self):
        color = self.choose(self.draft[self.mode]["accent"])
        if color.isValid():
            self.generate(color.name(), "我的配色")

    def generate(self, seed, name):
        theme = from_seed(seed, name)
        theme["style"] = self.draft["style"].copy()
        theme["icons"] = self.draft["icons"].copy()
        if "layers" in self.draft:
            theme.update(version=self.draft["version"], layers=self.draft["layers"])
            if "layout" in self.draft:
                theme["layout"] = self.draft["layout"]
        self.replace(theme)

    def replace(self, theme):
        if self.name.text() == self.draft["name"] or not self.name.text().strip():
            self.name.setText(theme["name"])
        self.draft = theme
        self.render()

    def reset(self):
        self.samples.hide()
        self.replace(defaults())

    def use_sample(self, i):
        self.generate(self.image_choices[i], "图片主题 " + str(i+1))

    def pick_image(self):
        path = dialog_file(self, "从本机图片取色", filters="图片 (*.png *.jpg *.jpeg *.bmp)")
        if path:
            try:
                self.load_image(path)
            except (OSError, ValueError) as error:
                lang.put(self.hint, str(error))

    def load_image(self, path):
        self.image_choices = image_seeds(path)
        for i, option in enumerate(self.sample_buttons):
            option.setVisible(i < len(self.image_choices))
            if i < len(self.image_choices):
                option.setIcon(chip(self.image_choices[i]))
        self.samples.show()
        self.use_sample(0)

    def import_theme(self):
        path = dialog_file(self, "导入主题", filters="QDeck 主题 (*.json)")
        if not path:
            return
        try:
            theme = load_theme(path)
        except (OSError, ValueError, RecursionError):
            lang.put(self.hint, "无法导入，请检查文件是否为完整的 QDeck 主题。")
            return
        self.samples.hide()
        self.name.setText(theme["name"])
        self.replace(theme)

    def snapshot(self):
        return validate(dict(self.draft, name=self.name.text().strip()))

    def export_theme(self):
        try:
            payload = json.dumps(self.snapshot(), ensure_ascii=False, indent=2).encode("utf-8")
        except ValueError as error:
            lang.put(self.hint, str(error))
            return
        if len(payload) > (262144 if self.draft["version"] == 1 else 2097152):
            lang.put(self.hint, "主题过大，请减少素材或动画帧数。")
            return
        path = dialog_file(self, "导出主题", "QDeck.theme.json", "QDeck 主题 (*.json)", save=True)
        if not path:
            return
        if not path.lower().endswith(".json"):
            path += ".json"
            if Path(path).exists():
                lang.put(self.hint, "文件已存在，请换个文件名。")
                return
        out = QSaveFile(path)
        if not out.open(QIODevice.OpenModeFlag.WriteOnly) or out.write(payload) != len(payload) or not out.commit():
            lang.put(self.hint, "保存失败，请检查目录权限。")
            return
        lang.put(self.hint, "已导出。打开 QDeck → 设置 → 主题与配色 → 导入主题。")

    def customize(self):
        dialog = ArtEditor(self)
        try:
            lang.translate_tree(dialog)
            if dialog.exec():
                self.draft = dialog.draft
                self.render()
        finally:
            dialog.deleteLater()


class ArtEditor(PanelDialog):
    def __init__(self, owner):
        super().__init__(owner, "图标与弹窗")
        self.setMinimumWidth(495)
        self.draft = validate(owner.draft)
        self.mode = owner.mode
        self.body.addWidget(label("按钮图标  ·  浅色和深色共用", "section"))
        controls = QHBoxLayout()
        self.target = ComboBox()
        self.target.setAccessibleName("选择按钮")
        for key, title in ICONS.items():
            self.target.addItem(title, key)
        self.target.currentIndexChanged.connect(self.refresh)
        controls.addWidget(self.target, 1)
        controls.addWidget(button("更换 PNG", self.pick_icon))
        self.clear = button("恢复默认", self.reset_icon)
        controls.addWidget(self.clear)
        self.body.addLayout(controls)
        self.note = label("", "muted")
        self.body.addWidget(self.note)
        self.body.addWidget(label("弹窗预览  ·  " + ("浅色" if self.mode == "light" else "深色"), "section"))
        self.sample = QFrame()
        self.sample.setObjectName("popupPreview")
        panel = QVBoxLayout(self.sample)
        panel.setContentsMargins(20, 16, 20, 16)
        panel.addWidget(label("应用新的主题？", "section"))
        panel.addWidget(label("你随时可以在设置中切换主题。"))
        actions = QHBoxLayout()
        actions.addStretch()
        for caption, key in (("取消", "back"), ("确认", "confirm")):
            item = label(caption)
            item.setObjectName(key)
            actions.addWidget(item)
        panel.addLayout(actions)
        self.body.addWidget(self.sample)
        popup = QHBoxLayout()
        popup.addWidget(label("圆角"))
        self.shape = ComboBox()
        self.shape.addItems(STYLES["popup"][1])
        self.shape.setCurrentIndex(self.draft["style"]["popup"])
        self.shape.currentIndexChanged.connect(self.refresh)
        popup.addWidget(self.shape, 1)
        popup.addWidget(button("背景", lambda: self.recolor("popup_bg")))
        popup.addWidget(button("边框", lambda: self.recolor("popup_line")))
        self.body.addLayout(popup)
        footer = QHBoxLayout()
        footer.addWidget(button("还原弹窗", self.reset_popup))
        footer.addStretch()
        footer.addWidget(button("取消", self.reject))
        footer.addWidget(button("完成", self.accept, primary=True))
        self.body.addLayout(footer)
        self.refresh()

    def refresh(self):
        icons = self.draft["icons"]
        for i, key in enumerate(ICONS):
            self.target.setItemIcon(i, decode_icon(icons[key]) if key in icons else QIcon())
        self.clear.setEnabled(self.target.currentData() in icons)
        lang.put(self.note, f"已替换 {len(icons)} / {len(ICONS)} 项。建议使用透明底正方形图标，未替换的沿用默认图标。")
        self.draft["style"]["popup"] = self.shape.currentIndex()
        self.sample.setStyleSheet("""
            #popupPreview {{ background: {popup_bg}; border: 1px solid {popup_line}; border-radius: {radius}px; }}
            QLabel {{ color: {text}; }}
            #back {{ background: {soft}; padding: 6px 16px; border-radius: 8px; }}
            #confirm {{ background: {accent}; color: {on_accent}; padding: 6px 16px; border-radius: 8px; }}
        """.format(**self.draft[self.mode], radius=(6, 18, 26)[self.shape.currentIndex()]))

    def pick_icon(self):
        path = dialog_file(self, "选择按钮图标", filters="PNG 图标 (*.png)")
        if path:
            try:
                self.draft["icons"][self.target.currentData()] = encode_icon(path)
                self.refresh()
            except (OSError, ValueError) as error:
                lang.put(self.note, str(error))

    def reset_icon(self):
        self.draft["icons"].pop(self.target.currentData(), None)
        self.refresh()

    def recolor(self, key):
        p = self.draft[self.mode]
        color = self.parentWidget().choose(p[key])
        if color.isValid():
            p[key] = color.name()
            self.refresh()

    def reset_popup(self):
        p = self.draft[self.mode]
        p.update(popup_bg=p["card"], popup_line=p["line"])
        self.shape.setCurrentIndex(1)
        self.refresh()


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet('''
        QDialog { background: #f1f3f8; }
        QLabel { color: #1c2435; font: 10pt "Microsoft YaHei UI"; }
        QLabel[role="section"] { font-size: 18px; font-weight: 600; }
        QLabel[role="metric"] { font-size: 32px; font-weight: 700; }
        QLabel[role="muted"] { color: #545d6e; }
        QPushButton, QComboBox, QLineEdit { color: #202944; background: white; padding: 7px 10px;
            border: 1px solid #d7deeb; border-radius: 8px; min-height: 20px; font: 10pt "Microsoft YaHei UI"; }
        QPushButton:hover, QComboBox:hover, QLineEdit:focus { border-color: #3e58bd; }
        QPushButton[primary="true"] { background: #3e58bd; color: white; }
        QPushButton[primary="true"]:hover { background: #30499d; }
        QPushButton:disabled { color: #8491a9; }
        QComboBox { padding-right: 23px; }
        QComboBox::drop-down { border: none; width: 24px; }
        QComboBox QAbstractItemView { color: #202944; background: white; selection-background-color: #dde6ff; selection-color: #172340; }
    ''')
    editor = ThemeEditor(None, defaults(), "light")
    if "--smoke" in sys.argv:
        editor.generate(PRESETS["松林"], "松林")
        editor.inputs["motion"].setCurrentIndex(1)
        editor.snapshot()
        editor.grab()
        if "--preview" in sys.argv:
            editor.grab().save(str(Path.cwd() / "editor-preview.png"))
        return 0
    editor.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
