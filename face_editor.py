"""Import local PNGs and bounded GIFs. Only fixed-size pixels leave the editor."""
import base64
from copy import deepcopy
from pathlib import Path
import qdeck_i18n as lang
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QImageReader, QPainter
from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel
from qdeck_theme_pack import FACES, SLOTS, ICON_SIZE, picture, decode_icon


def encode(image):
    if image.isNull():
        raise ValueError("读取帧失败")
    n = ICON_SIZE
    image = image.scaled(n,n,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation)
    canvas = QImage(n,n,QImage.Format.Format_RGBA8888)
    canvas.fill(Qt.GlobalColor.transparent)
    with QPainter(canvas) as p:
        p.drawImage((n-image.width())//2,(n-image.height())//2,image)
    data = bytes(canvas.constBits())
    if not any(data[3::4]):
        raise ValueError("请移除完全透明帧")
    return base64.b64encode(data).decode("ascii")


def read_frames(path, limit):
    path = Path(path)
    if path.stat().st_size > 4*1024*1024:
        raise ValueError("文件不能超过 4 MiB")
    with path.open("rb") as f:
        head = f.read(8)
    if head.startswith((b"GIF87a", b"GIF89a")):
        fmt = b"gif"
    elif head == b"\x89PNG\r\n\x1a\n":
        fmt = b"png"
    else:
        raise ValueError("请选择 PNG 或 GIF")
    reader = QImageReader(str(path),fmt)
    reader.setAutoDetectImageFormat(False)
    size = reader.size()
    if size.isEmpty() or max(size.width(),size.height()) > (512 if fmt==b"gif" else 2048):
        raise ValueError("GIF 最大 512 × 512，PNG 最大 2048 × 2048")
    frames = []
    while reader.canRead():
        if len(frames) >= limit:
            raise ValueError(f"这个位置最多支持 {limit} 帧，请先精简素材")
        frames.append(encode(reader.read()))
        if fmt == b"png":
            break
    if not frames:
        raise ValueError("无法读取图片")
    return frames


def customize(designer, button, label, combo_type, dialog_file):
    dialog = QDialog(designer)
    dialog.setWindowTitle("状态表情")
    dialog.setMinimumWidth(465)
    box = QVBoxLayout(dialog)
    box.setContentsMargins(20,16,20,16)
    box.setSpacing(12)
    faces = deepcopy(designer.spec["faces"])
    layers = designer.editor.draft.get("layers",{})
    box.addWidget(label("状态表情","section"))
    target = combo_type()
    target.setObjectName("faceTarget")
    for key,title in FACES.items():
        target.addItem(title,key)
    box.addWidget(target)
    canvas = QLabel()
    canvas.setAlignment(Qt.AlignmentFlag.AlignCenter)
    canvas.setFixedHeight(102)
    p = designer.editor.draft[designer.editor.mode]
    canvas.setStyleSheet("background:"+p["card"]+";color:"+p["text"]+";border-radius:12px")
    box.addWidget(canvas)
    info = label("", "muted")
    box.addWidget(info)
    options = QHBoxLayout()
    source = combo_type()
    source.setObjectName("source")
    for key in layers:
        source.addItem(SLOTS[key], key)
    options.addWidget(source,1)
    box.addLayout(options)
    timer = QTimer(dialog, interval=160)
    icons = []
    index = 0

    def draw():
        nonlocal index
        if icons:
            canvas.setPixmap(icons[index].pixmap(48,48))
            index = (index+1)%len(icons)

    def refresh():
        nonlocal icons,index
        timer.stop()
        key = target.currentData()
        icons = [decode_icon(f) for f in faces.get(key,[])]
        index = 0
        for i,k in enumerate(FACES):
            target.setItemText(i,lang.tr(FACES[k])+("   ✓" if k in faces else ""))
        lang.put(info, "开关仅支持静态图，实际显示 14 px。" if key.startswith("switch")
                     else "选中时显示 24 px。支持 PNG 或最多 6 帧 GIF，每帧 160 ms。")
        if icons:
            draw()
            if len(icons)>1:
                timer.start()
        else:
            lang.put(canvas, "未设置")

    def reuse():
        faces[target.currentData()] = [encode(picture(layers[source.currentData()]["image"]).toImage())]
        refresh()

    def pick():
        key = target.currentData()
        single = key.startswith("switch")
        path = dialog_file(dialog,"选择表情",filters="PNG (*.png)" if single else "图片 (*.png *.gif)")
        if path:
            try:
                faces[key] = read_frames(path,1 if single else 6)
                refresh()
            except (ValueError,OSError) as error:
                lang.put(info, str(error))

    def remove():
        faces.pop(target.currentData(), None)
        refresh()

    reuse_button = button("复用图层",reuse)
    reuse_button.setEnabled(bool(layers))
    options.addWidget(reuse_button)
    bottom = QHBoxLayout()
    bottom.addWidget(button("导入图片",pick))
    bottom.addWidget(button("移除",remove))
    bottom.addStretch()
    bottom.addWidget(button("取消",dialog.reject))
    bottom.addWidget(button("保存表情",dialog.accept,primary=True))
    box.addLayout(bottom)
    target.currentIndexChanged.connect(refresh)
    refresh()
    lang.translate_tree(dialog)
    if dialog.exec():
        designer.remember()
        designer.spec["faces"] = faces
        designer.refresh()
    timer.stop()
    dialog.deleteLater()
