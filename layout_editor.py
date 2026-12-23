"""Visual layout designer. It only exports validated data."""
from copy import deepcopy
import qdeck_i18n as lang
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFrame,
                               QSlider, QComboBox, QPushButton, QSizePolicy)
from qdeck_theme_pack import default_layout, CARDS, METRICS, check_layout, picture, highlight_style


def apply_layout(theme, spec):
    result = deepcopy(theme)
    if spec == default_layout():
        result.pop("layout", None)
        if result.get("layers"):
            result["version"] = 2
        else:
            result.pop("layers", None)
            result["version"] = 1
    else:
        check_layout(spec)
        result.update(layout=deepcopy(spec), version=3)
        result.setdefault("layers", {})
    return result


class CardButton(QPushButton):
    def __init__(self, designer, key):
        super().__init__(lang.tr(CARDS[key]))
        self.designer = designer
        self.key = key
        self.setToolTip("拖到另一张卡片可交换位置")
        self.setCursor(Qt.CursorShape.OpenHandCursor)

    def mousePressEvent(self, event):
        self.origin = event.position()
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and hasattr(self, "origin") and (
                event.position() - self.origin).manhattanLength() > 8:
            self.setDown(False)
            board = self.designer.board
            target = board.childAt(self.mapTo(board, event.position().toPoint()))
            if isinstance(target, CardButton) and target is not self:
                self.designer.exchange(self.key, target.key)
                return
        super().mouseReleaseEvent(event)


class Designer(QDialog):
    def __init__(self, editor, button, label, combo_type=QComboBox, dialog_file=None):
        super().__init__(editor)
        self.setWindowTitle("概览排版与控件")
        self.setMinimumWidth(750)
        self.editor = editor
        self.spec = deepcopy(editor.draft.get("layout", default_layout()))
        self.selected = "cpu"
        self.history = []
        root = QVBoxLayout(self)
        root.setContentsMargins(20, 16, 20, 16)
        root.setSpacing(12)
        bar = QHBoxLayout()
        bar.addWidget(label("概览排版", "section"))
        bar.addStretch()
        for title, mode in [("默认", 0), ("性能优先", 1), ("双列监控", 2)]:
            bar.addWidget(button(title, lambda _, m=mode: self.preset(m)))
        self.back = button("撤销", self.undo)
        bar.addWidget(self.back)
        root.addLayout(bar)
        content = QHBoxLayout()
        content.setSpacing(16)
        root.addLayout(content, 1)
        self.board = QFrame()
        self.board.setObjectName("board")
        self.board.setMinimumWidth(425)
        p = editor.draft[editor.mode]
        self.board_style = """
            #board {{background:{bg}; border-radius:12px}}
            #board QPushButton {{color:{text}; background:{card}; border:1px solid {line}; border-radius:9px; padding:4px}}
            #board QPushButton:hover {{border-color:{accent}}}
            #board QPushButton:checked {{background:{selection}; color:{accent}; border:2px solid {accent}}}
        """.format(**p)
        self.rows = QVBoxLayout(self.board)
        self.rows.setContentsMargins(12,12,12,12)
        content.addWidget(self.board, 1)
        tools = QVBoxLayout()
        tools.setSpacing(8)
        content.addLayout(tools)
        self.title = label("", "section")
        tools.addWidget(self.title)
        self.actions = []
        for pair in [("左移","右移"),("整行上移","整行下移"),("单独成行","合并相邻行")]:
            line = QHBoxLayout()
            for title in pair:
                index = len(self.actions)
                b = button(title, lambda _, i=index: self.move(i))
                self.actions.append(b)
                line.addWidget(b, 1)
            tools.addLayout(line)
        self.labels = {}
        for key, low, high in [("width",2,5),("gap",4,22)]:
            self.labels[key] = label("")
            tools.addWidget(self.labels[key])
            slider = QSlider(Qt.Orientation.Horizontal)
            slider.setObjectName(key)
            slider.setRange(low, high)
            slider.valueChanged.connect(lambda n, k=key: self.adjust(k,n))
            setattr(self, key+"Control", slider)
            tools.addWidget(slider)
        for key, title, options in [("highlight","选中高亮",["默认","纯色","描边","胶囊"]),
                                    ("switch","开关",["圆形","圆角方形","刻线"]),
                                    ("marker","风扇控制点",["圆形","方形","菱形","雪花"])]:
            line = QHBoxLayout()
            line.addWidget(label(title))
            combo = combo_type()
            combo.setObjectName(key)
            combo.addItems(options)
            combo.currentIndexChanged.connect(lambda n, k=key: self.adjust(k,n))
            setattr(self, key+"Control", combo)
            line.addWidget(combo,1)
            tools.addLayout(line)
        tools.addStretch()
        self.note = label("", "muted")
        root.addWidget(self.note)
        footer = QHBoxLayout()
        footer.addWidget(button("还原全部", self.reset))
        from face_editor import customize
        footer.addWidget(button("图标与文字", lambda: headings(self, button, label, combo_type)))
        footer.addWidget(button("状态表情", lambda: customize(self, button, label, combo_type, dialog_file)))
        footer.addStretch()
        footer.addWidget(button("取消", self.reject))
        footer.addWidget(button("完成", self.accept, primary=True))
        root.addLayout(footer)
        self.refresh()

    def locate(self):
        rows = self.spec["rows"]
        i = next(i for i, row in enumerate(rows) if self.selected in row)
        return i, rows[i].index(self.selected)

    def remember(self):
        self.history = self.history[-29:] + [deepcopy(self.spec)]

    def undo(self):
        if self.history:
            self.spec = self.history.pop()
            self.refresh()

    def reset(self):
        self.remember()
        self.spec = default_layout()
        self.refresh()

    def preset(self, mode):
        self.remember()
        base = default_layout()
        rows = base["rows"]
        if mode == 1:
            rows.insert(1,rows.pop(2))
        elif mode == 2:
            rows[1:2] = [["cpu","gpu"],["memory"]]
        self.spec.update(rows=rows, widths=base["widths"])
        self.refresh()

    def select(self, key):
        self.selected = key
        self.refresh()

    def adjust(self, key, value):
        self.remember()
        if key == "width":
            self.spec["widths"][self.selected] = value
        else:
            if key == "highlight" and not value:
                self.spec.pop(key, None)
            else:
                self.spec[key] = value
        self.refresh()

    def exchange(self, source, target):
        rows = self.spec["rows"]
        a = next(i for i, row in enumerate(rows) if source in row)
        b = next(i for i, row in enumerate(rows) if target in row)
        self.remember()
        if source in METRICS and target in METRICS:
            i, j = rows[a].index(source), rows[b].index(target)
            rows[a][i], rows[b][j] = target, source
        else:
            rows[a], rows[b] = rows[b], rows[a]
        self.selected = source
        self.refresh()

    def move(self, action):
        self.remember()
        rows = self.spec["rows"]
        i,j = self.locate()
        row = rows[i]
        if action < 2:
            k = j + (-1 if action == 0 else 1)
            row[k],row[j] = row[j],row[k]
        elif action < 4:
            k = i + (-1 if action == 2 else 1)
            rows[k],rows[i] = rows[i],rows[k]
        elif action == 4:
            rows.insert(i+1,[row.pop(j)])
        else:
            k = self.merge_index
            rows[k:k+2] = [rows[k]+rows[k+1]]
        self.refresh()

    def refresh(self):
        check_layout(self.spec)
        palette = self.editor.draft[self.editor.mode]
        skin = highlight_style(palette, self.spec.get("highlight", 0), 9)
        self.board.setStyleSheet(self.board_style + "#board QPushButton:checked {" + skin + "}")
        while self.rows.count():
            line = self.rows.takeAt(0).layout()
            while line.count():
                widget = line.takeAt(0).widget()
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
            line.deleteLater()
        rows = self.spec["rows"]
        widths = self.spec["widths"]
        self.rows.setSpacing(self.spec["gap"]//2)
        for row in rows:
            line = QHBoxLayout()
            line.setSpacing(self.spec["gap"]//2)
            for key in row:
                b = CardButton(self, key)
                mode = self.spec["headers"].get(key,0)
                if mode >= 3 and key in self.editor.draft.get("layers",{}) and mode % 3 != 2:
                    lang.put(b, "")
                    b.setAccessibleName(CARDS[key])
                    b.setToolTip(CARDS[key])
                b.setAutoDefault(False)
                b.setObjectName("card_"+key)
                b.setCheckable(True)
                b.setChecked(key == self.selected)
                b.clicked.connect(lambda _, k=key: self.select(k))
                art = self.editor.draft.get("layers",{}).get(key)
                if art and mode % 3 != 2:
                    b.setIcon(QIcon(picture(art["image"])))
                    b.setIconSize(QSize(25,25))
                b.setMinimumWidth(0)
                b.setMinimumHeight(44 if key in METRICS else 32)
                b.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
                line.addWidget(b, widths.get(key,1))
            self.rows.addLayout(line, 3 if row[0] in METRICS else 1)
        i,j = self.locate()
        metric = self.selected in METRICS
        self.merge_index = next((k for k in (i-1,i) if 0 <= k < len(rows)-1
                                 and rows[k][0] in METRICS and rows[k+1][0] in METRICS),None)
        for b, enabled in zip(self.actions, [j>0,j<len(rows[i])-1,i>0,i<len(rows)-1,
                                            len(rows[i])>1,self.merge_index is not None]):
            b.setEnabled(enabled)
        lang.put(self.title, CARDS[self.selected]+"  ·  #"+str(i+1))
        self.back.setEnabled(bool(self.history))
        self.widthControl.setEnabled(metric and len(rows[i])>1)
        lang.put(self.labels["width"], "相对宽度   "+(str(widths[self.selected]) if self.widthControl.isEnabled() else "整行"))
        lang.put(self.labels["gap"], f'卡片间距   {self.spec["gap"]} px')
        for key in ("width","gap","switch","marker","highlight"):
            control = getattr(self,key+"Control")
            control.blockSignals(True)
            if key == "width":
                control.setValue(widths.get(self.selected,3))
            elif key == "gap":
                control.setValue(self.spec[key])
            else:
                control.setCurrentIndex(self.spec.get(key, 0))
            control.blockSignals(False)
        lang.put(self.note, "点击左侧卡片调整位置。拆行后小窗可能需要滚动，完成后可整页预览。" if len(rows)>4
                          else "拖动交换监控卡片，拖到整行卡片可交换整行。点击卡片可微调。")


def configure(editor, button, label, combo_type, dialog_file):
    dialog = Designer(editor, button, label, combo_type, dialog_file)
    lang.translate_tree(dialog)
    if dialog.exec():
        editor.draft = apply_layout(editor.draft, dialog.spec)
        editor.render()
    dialog.deleteLater()


def headings(designer, button, label, combo_type):
    from PySide6.QtWidgets import QCheckBox, QGridLayout, QLabel
    dialog = QDialog(designer)
    dialog.setWindowTitle("图标与文字")
    box = QVBoxLayout(dialog)
    box.setContentsMargins(20,18,20,18)
    box.setSpacing(14)
    box.addWidget(label("监控卡片", "section"))
    grid = QGridLayout()
    grid.setSpacing(10)
    box.addLayout(grid)
    controls = {}
    for i,key in enumerate(METRICS):
        mode = designer.spec["headers"][key]
        preview = QLabel()
        art = designer.editor.draft.get("layers",{}).get(key)
        if art:
            preview.setPixmap(picture(art["image"]).scaledToWidth(40,Qt.TransformationMode.SmoothTransformation))
        else:
            lang.put(preview, "无图")
        choice = combo_type()
        choice.setObjectName(key)
        choice.addItems(["原图标 + 右侧装饰", "用角色替换原图标", "只用原图标"])
        choice.setCurrentIndex(mode % 3)
        hidden = QCheckBox("隐藏标题")
        hidden.setObjectName("hide_"+key)
        hidden.setChecked(mode >= 3)
        controls[key] = choice,hidden
        for j,w in enumerate((preview,label(CARDS[key]),choice,hidden)):
            grid.addWidget(w,i,j)
    def replace():
        for choice,hidden in controls.values():
            choice.setCurrentIndex(1)
    box.addWidget(button("全部替换为角色图标",replace))
    box.addWidget(label("在「角色与纹理」导入对应图片。缺图时使用原图标。","muted"))
    box.addWidget(label("其他区域", "section"))
    extras = {}
    for key,caption in [("nav_icons","侧栏仅显示图标"),("mode_icons","性能模式仅显示表情，缺图时保留文字")]:
        check = QCheckBox(caption)
        check.setObjectName(key)
        check.setChecked(designer.spec[key])
        extras[key] = check
        box.addWidget(check)
    box.addWidget(label("隐藏的名称可悬停查看。数值、警告与操作说明始终保留。","muted"))
    footer = QHBoxLayout()
    footer.addStretch()
    footer.addWidget(button("取消",dialog.reject))
    footer.addWidget(button("保存显示方式",dialog.accept,primary=True))
    box.addLayout(footer)
    lang.translate_tree(dialog)
    if dialog.exec():
        designer.remember()
        for key,(choice,hidden) in controls.items():
            designer.spec["headers"][key] = choice.currentIndex()+3*int(hidden.isChecked())
        for key,check in extras.items():
            designer.spec[key] = check.isChecked()
        designer.refresh()
    dialog.deleteLater()
