# QDeck theme editor

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> Machine translation. Refer to the Chinese original for technical details.

Theme format v1 for QDeck 5.36.9 and above. The editor runs independently and can be closed after completion.

![theme editor](../../../preview.png)

## First time making

1. Run QDeckThemeEditor.exe and select "Get Color from Image" or click on a set of presets. Available in PNG, JPG, BMP, up to 32 million pixels. The image is only colored locally, and the original image will not be written to the theme.
2. Toggle light and dark preview. Selecting the main color will regenerate two sets of color matching. It is recommended to decide on the main color first and then adjust the colors separately. Both modes update together when you adjust spacing, titles, rounded corners, and dynamic effects.
3. "Icon and Pop-up Window" can replace a single PNG and adjust the background, border and rounded corners of the pop-up window. "Done" returns to the editor. Resetting will clear all substitutions in the draft, please export the version you want to keep first.
4. After changing the name, click "Export Theme" and save it as .theme.json. Open in QDeck's Settings → Theme and Color Matching → Import Theme. The file can be re-imported in the editor in the future to continue modifications. Please export before closing the editor, the draft will not be automatically saved.
5. Click the light to dark switch at the top of QDeck to view two versions of the same work. Select the built-in light color, dark color or follow the system to exit the theme. If a same-name replacement or low-contrast prompt appears during import, please check the preview first.

## Examples and sharing

"My Theme" is the basic template. "Pine Forest" uses breathing, "Iris" uses light floating, and the rest are static by default. When publishing your work, it is recommended to attach two screenshots, shallow and dark, applicable versions, dynamic effect description, author, material source and license. Please only share icons that you have permission to use. Users only need the theme JSON file.

## Making interface v1

UTF-8 JSON file limit is 256 KiB. The required fields are version (integer 1), name (1 to 24 printable characters), light, dark, style, and icons. Unknown fields or scripts will not be loaded. Can be used directly[Basic template](../../../../templates/我的主题.theme.json)。

The numbers 0, 1, and 2 of corners, density, type, and popup in style correspond to the three gears from small to large. Motion uses 0 to represent static, 1 to represent the selected navigation icon breathing, and 2 to represent light floating. The animation updates every 50 milliseconds, a cycle of approximately 3.2 seconds. The animation will be paused when retracting the tray or closing the interface. The theme does not support scripts, videos, and external resource references.

Light and dark each contain the colors below in the format #RRGGBB. Pop-up windows refer to QDeck’s self-drawn pop-up windows and prompt bars. Windows system windows are managed by the system.

| Field | Purpose |
|---|---|
| popup_bg | Pop-up background |
| popup_line | Pop-up window border |
| bg | Page |
| card | card |
| soft | Control |
| line | divider |
| text | Text |
| muted | Auxiliary text |
| accent | accent color |
| on_accent | button text |
| selection | Select background |
| warning | warning |
| cpu | CPU curve |
| gpu | GPU and video memory |
| ram | physical memory |
| pagefile | virtual memory |
| ram_track | Memory bottom slot |
| pagefile_track | virtual trough |
| gpu_track | Memory bottom slot |

## Optional button icon

icons can be an empty object. Each of the following items can be replaced independently. Unspecified icons use the default style. It is recommended to use a square PNG with a transparent background and a maximum width and height of 4096 pixels. The icon is scaled and centered and exported as a 48 × 48, line-by-line Base64 string of RGBA8888 raw pixels. Light and dark shared icons, it is recommended to check the visibility on both backgrounds.

| Field | location |
|---|---|
| layout-dashboard | Overview |
| fan | fan |
| keyboard | peripherals |
| chart-no-axes-combined | history |
| settings | settings |
| circle-question-mark | Description |
| search | Search |
| sun | switch to light color |
| moon | switch to dark |
| fullscreen | full screen |
| compact | small window |
| model | Device details |
| ec | EC diagnosis |
| disclosure | Fan solution |
| touchpad | touchpad |
| camera | camera |

## Standalone build

Using Python 3.13, PySide6, and PyInstaller 6 on Windows x64. Run the following command.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

The generated dist/QDeckThemeEditor.exe can be run independently. The source code is licensed under the accompanying MIT license. Please also be aware of the licenses for Qt, PySide6, and other third-party components when distributing the finished product.
