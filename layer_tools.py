"""Normalize local artwork into fixed-size, data-only theme slots."""
import base64
from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QImageReader,QPainter
from qdeck_theme_pack import SIDE

def encode(path, column=0):
    from pathlib import Path
    if Path(path).stat().st_size > 32 * 1024 * 1024:
        raise ValueError("PNG 文件不能超过 32 MiB")
    reader=QImageReader(str(path), b"png")
    reader.setAutoDetectImageFormat(False)
    size=reader.size()
    if bytes(reader.format())!=b'png' or size.isEmpty() or max(size.width(),size.height())>4096 or size.width()*size.height()>8000000:
        raise ValueError("仅接受 PNG，单边不超过 4096，最多 800 万像素")
    image=reader.read()
    if image.isNull(): raise ValueError("无法解码素材")
    if column:
        width=image.width()//3
        if width < 1: raise ValueError("三联图过窄")
        image=image.copy((column-1)*width,0,width,image.height())
    image=image.scaled(SIDE,SIDE,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation)
    canvas=QImage(SIDE,SIDE,QImage.Format.Format_RGBA8888)
    canvas.fill(Qt.GlobalColor.transparent)
    with QPainter(canvas) as p:
        p.drawImage((SIDE-image.width())//2,(SIDE-image.height())//2,image)
    data=bytes(canvas.constBits())
    if not any(data[3::4]):raise ValueError("素材完全透明")
    return base64.b64encode(data).decode("ascii")
