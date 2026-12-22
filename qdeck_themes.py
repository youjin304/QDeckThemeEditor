import base64
import math
from copy import deepcopy

from qdeck_desktop import DESKTOP
from qdeck_theme_pack import ICON_SIZE, MODES, STYLES, linear

PRESETS = {"松林": "#217867", "鸢尾": "#7955bc", "晚樱": "#b64f72", "焦糖": "#bb7228", "海湾": "#1778ac"}
def defaults():
    result = dict(version=1, name="我的主题", icons={}, style=dict.fromkeys(STYLES, 1),
                  **deepcopy(DESKTOP["themes"]))
    result["style"]["motion"] = 0
    for mode in MODES:
        result[mode].update(popup_bg=result[mode]["card"], popup_line=result[mode]["line"])
    return result


def oklab(rgb):
    r, g, b = linear(rgb)
    l = (.4122214708*r + .5363325363*g + .0514459929*b)**(1/3)
    m = (.2119034982*r + .6806995451*g + .1073969566*b)**(1/3)
    s = (.0883024619*r + .2817188376*g + .6299787005*b)**(1/3)
    return (.2104542553*l + .793617785*m - .0040720468*s,
            1.9779984951*l - 2.428592205*m + .4505937099*s,
            .0259040371*l + .7827717662*m - .808675766*s)


def oklch(light, chroma, hue):
    # Preserve lightness and hue by reducing chroma at the sRGB boundary.
    angle = math.radians(hue)
    for _ in range(65):
        a, b = chroma*math.cos(angle), chroma*math.sin(angle)
        l = (light + .3963377774*a + .2158037573*b)**3
        m = (light - .1055613458*a - .0638541728*b)**3
        s = (light - .0894841775*a - 1.291485548*b)**3
        rgb = (4.0767416621*l - 3.3077115913*m + .2309699292*s,
               -1.2684380046*l + 2.6097574011*m - .3413193965*s,
               -.0041960863*l - .7034186147*m + 1.707614701*s)
        if min(rgb) >= 0 and max(rgb) <= 1:
            break
        chroma *= .88
    def encode(v):
        return round(255 * (12.92*v if v <= .0031308 else 1.055*v**(1/2.4)-.055))
    return "#%02x%02x%02x" % tuple(map(encode, rgb))


def from_seed(seed, name):
    _, a, b = oklab([v/255 for v in bytes.fromhex(seed[1:])])
    hue = math.degrees(math.atan2(b, a))
    chroma = min(.165, math.hypot(a, b)*1.25)
    if chroma < .018:
        hue, chroma = 255, .025
    result = defaults()
    result["name"] = name
    # Keep data series distinguishable even with an achromatic source.
    for mode in MODES:
        dark = mode == "dark"
        def tone(light, night, c, offset=0):
            return oklch(night if dark else light, c, hue + offset)
        result[mode].update(
            bg=tone(.956, .19, .013), card=tone(.993, .247, .005 if not dark else .02),
            soft=tone(.93, .297, .019), line=tone(.87, .38, .029),
            text=tone(.237, .956, .024), muted=tone(.448, .78, .032),
            accent=tone(.445, .796, chroma), on_accent=tone(.998, .17, .002),
            selection=tone(.91, .34, .05),
            cpu=tone(.478, .79, max(.09, chroma)),
            gpu=tone(.475, .81, .124, -102), gpu_track=tone(.916, .361, .043, -102),
            ram=tone(.475, .79, max(.09, chroma)), ram_track=tone(.91, .36, .053),
            pagefile=tone(.473, .818, .129, 154), pagefile_track=tone(.92, .37, .054, 154))
        result[mode].update(popup_bg=result[mode]["card"], popup_line=result[mode]["line"])
    return result


def image_seeds(path):
    """Rank distinct hues by coverage and chroma. Ignore invisible pixels."""
    from PySide6.QtCore import QSize, Qt
    from PySide6.QtGui import QImageReader
    reader = QImageReader(str(path))
    size = reader.size()
    if bytes(reader.format()).lower() not in (b"png", b"jpg", b"jpeg", b"bmp") or size.isEmpty():
        raise ValueError("无法读取图片，请选择 PNG、JPG 或 BMP")
    if size.width() * size.height() > 32000000:
        raise ValueError("图片超过 3200 万像素，请先缩小图片")
    reader.setAutoTransform(True)
    size.scale(80, 80, Qt.AspectRatioMode.KeepAspectRatio)
    reader.setScaledSize(size.expandedTo(QSize(1, 1)))
    image = reader.read()
    if image.isNull():
        raise ValueError("图片解码失败，请更换图片")
    bins = {}
    for y in range(image.height()):
        for x in range(image.width()):
            color = image.pixelColor(x, y)
            if color.alpha() < 64:
                continue
            l, a, b = oklab(color.getRgbF()[:3])
            c = math.hypot(a, b)
            key = round(math.degrees(math.atan2(b, a))/20) % 18 if c > .025 else -1
            weight = (.009 + c) * (1 - abs(l-.57)) * color.alphaF()
            group = bins.setdefault(key, [0, 0, ""])
            group[0] += weight
            if weight > group[1]:
                group[1:] = [weight, color.name()]
    if not bins:
        raise ValueError("图片完全透明，请换一张图片")
    chosen = []
    for key in sorted(bins, key=lambda k: bins[k][0] * (.16 if k == -1 else 1), reverse=True):
        if all(-1 in (key, k) or 2 < (key-k) % 18 < 16 for k in chosen):
            chosen.append(key)
        if len(chosen) == 3:
            break
    return [bins[k][2] for k in chosen]


def encode_icon(path):
    from PySide6.QtCore import Qt, QSize
    from PySide6.QtGui import QImage, QImageReader, QPainter
    reader = QImageReader(str(path))
    size = reader.size()
    if (bytes(reader.format()).lower() != b"png" or size.isEmpty() or
            max(size.width(), size.height()) > 4096):
        raise ValueError("请选择宽高不超过 4096 像素的 PNG 图标")
    size.scale(ICON_SIZE, ICON_SIZE, Qt.AspectRatioMode.KeepAspectRatio)
    reader.setScaledSize(size.expandedTo(QSize(1, 1)))
    source = reader.read()
    if source.isNull():
        raise ValueError("无法读取 PNG")
    image = QImage(ICON_SIZE, ICON_SIZE, QImage.Format.Format_RGBA8888)
    image.fill(Qt.GlobalColor.transparent)
    with QPainter(image) as painter:
        painter.drawImage((ICON_SIZE-source.width())//2, (ICON_SIZE-source.height())//2, source)
    pixels = bytes(image.constBits())
    if not any(pixels[3::4]):
        raise ValueError("图标完全透明")
    return base64.b64encode(pixels).decode("ascii")
