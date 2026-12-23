from copy import deepcopy
import qdeck_i18n as lang
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog,QVBoxLayout,QHBoxLayout,QLabel,QSlider,QSpinBox
from PySide6.QtGui import QPainter
from qdeck_theme_pack import SLOTS, picture, validate
from layer_tools import encode


def configure(editor, ComboBox, button, label, dialog_file):
    dialog=QDialog(editor)
    dialog.setWindowTitle("角色与纹理")
    dialog.setMinimumWidth(470)
    layers=deepcopy(editor.draft.get("layers",{}))
    box=QVBoxLayout(dialog)
    box.setContentsMargins(22,18,22,18)
    box.setSpacing(12)
    box.addWidget(label("角色与纹理", "section"))
    target=ComboBox()
    for key,title in SLOTS.items():target.addItem(title,key)
    box.addWidget(target)
    canvas=QLabel()
    canvas.setFixedHeight(200)
    palette=editor.draft[editor.mode]
    canvas.setStyleSheet("background:"+palette["card"]+";color:"+palette["muted"]+";border-radius:12px")
    canvas.setAlignment(Qt.AlignmentFlag.AlignCenter)
    box.addWidget(canvas)
    def row(title,control):
        line=QHBoxLayout()
        line.addWidget(label(title))
        line.addWidget(control,1)
        box.addLayout(line)
    align=ComboBox()
    align.addItems(["靠左","居中","靠右"])
    size=QSpinBox();size.setRange(20,200);size.setSuffix(" px")
    opacity=QSpinBox();opacity.setRange(1,100);opacity.setSuffix(" %")
    row("区域内对齐",align)
    row("目标尺寸",size)
    row("不透明度",opacity)
    source=ComboBox()
    source.addItems(["整张 PNG","三联图 · 左","三联图 · 中","三联图 · 右"])
    row("素材来源",source)
    note=label("","muted")
    note.setWordWrap(True)
    box.addWidget(note)
    def refresh():
        from PySide6.QtGui import QPixmap
        key=target.currentData()
        item=layers.get(key)
        for control in (size,opacity,align):control.setEnabled(bool(item))
        align.setEnabled(bool(item) and key!='tile')
        for i,k in enumerate(SLOTS):
            target.setItemText(i,lang.tr(SLOTS[k])+("   ✓" if k in layers else ""))
        if not item:
            lang.put(canvas, "导入透明 PNG，最多 4096 边长、800 万像素")
            lang.put(note, "未放置素材。装饰区自动收起。")
            return
        item.update(size=size.value(),opacity=opacity.value(),align=align.currentIndex())
        out=QPixmap(412,200)
        out.fill(Qt.GlobalColor.transparent)
        image=picture(item['image'])
        n=item['size']
        with QPainter(out) as p:
            p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
            if key=='tile':
                p.setOpacity(min(.13,item['opacity']/100))
                for x in range(0,412,n):
                    for y in range(0,200,n):p.drawPixmap(x,y,n,n,image)
            else:
                p.setOpacity(item['opacity']/100)
                p.drawPixmap((412-n)*align.currentIndex()//2,(200-n)//2,n,n,image)
        canvas.setPixmap(out)
        lang.put(note, "纹理最多 13% 不透明度。" if key=='tile' else "实际尺寸受安全区域限制。点击整页预览检查布局。")
    def select():
        item=layers.get(target.currentData(),{})
        for control,method,val in ((size,size.setValue,item.get("size",56)),(opacity,opacity.setValue,item.get("opacity",100)),(align,align.setCurrentIndex,item.get("align",1))):
            control.blockSignals(True);method(val);control.blockSignals(False)
        refresh()
    def pick():
        path=dialog_file(dialog,"选择装饰",filters="PNG (*.png)")
        if path:
            try:
                pixels=encode(path,source.currentIndex())
                key=target.currentData()
                layers.setdefault(key,dict(size=56,opacity=100,align=1))['image']=pixels
                select()
            except (ValueError,OSError) as e:lang.put(note, str(e))
    def remove():
        layers.pop(target.currentData(),None)
        select()
    target.currentIndexChanged.connect(select)
    align.currentIndexChanged.connect(refresh)
    size.valueChanged.connect(refresh)
    opacity.valueChanged.connect(refresh)
    footer=QHBoxLayout()
    footer.addWidget(button("导入 PNG",pick))
    footer.addWidget(button("移除",remove))
    footer.addStretch()
    footer.addWidget(button("取消",dialog.reject))
    footer.addWidget(button("完成",dialog.accept,primary=True))
    box.addLayout(footer)
    select()
    lang.translate_tree(dialog)
    if dialog.exec():
        if "layout" in editor.draft:
            editor.draft.update(version=3,layers=layers)
        elif layers:editor.draft.update(version=2,layers=layers)
        else:
            editor.draft.pop("layers",None)
            editor.draft["version"]=1
        editor.render()
    dialog.deleteLater()


def launch(editor):
    from pathlib import Path
    import sys,tempfile,subprocess,json,os
    root=Path(sys.executable if getattr(sys,"frozen",False) else __file__).resolve().parent
    exe=root/"QDeck"/"QDeck.exe"
    if not exe.is_file():
        lang.put(editor.hint, "请将编辑器放在实验包的 QDeck 文件夹旁边。")
        return
    try:
        theme=editor.snapshot()
        folder=Path(tempfile.mkdtemp(prefix="QDeckPreview-"))
        cfg=folder/"config.json"
        cfg.write_text(json.dumps(dict(version=8,ui=dict(themes=[theme],active_theme=theme["name"],
            language=lang.current,theme_variant=editor.mode,color_mode="custom")),ensure_ascii=False),"utf8")
        subprocess.Popen([str(exe),"--sim","--config",str(cfg)],cwd=folder,
                         env={**os.environ,"APPDATA":str(folder),"LOCALAPPDATA":str(folder),
                              "PYINSTALLER_RESET_ENVIRONMENT":"1"})
        lang.put(editor.hint, "已打开独立模拟窗口。可切换页面、悬停或按下控件检查。")
    except (OSError,ValueError) as e:lang.put(editor.hint, str(e))
