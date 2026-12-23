# QDeck theme editor

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> Machine translation. Refer to the Chinese original for technical details.


Select the interface language in the upper right corner. Please use QDeck 5.37 and above for layout, controls and status icons.

The current source code version is **Theme Editor 1.1.0**。[Typography, icons and status emoticons v3](en/docs/Theme-v3.md) · [Layer Theme Creation and Compatibility Guide](en/docs/Theme-v2.md) · The version on the download page is subject to the Release mark.

for [QDeck](https://github.com/youjin304/QDeck) Make themes for version 5.36.9 and above. The editor runs standalone and supports Windows x64. Pictures are only colored locally.

[Download editor](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Download six sets of templates](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Making Tutorials and Icon Lists](en/docs/README.md) · [Version and checksum](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Light preview of Pine Forest theme](../preview.png)

## [Aiyin's Christmas · v3 presentation template](en/templates/anon-christmas/README.md)

Download the standard version, breathing version or pure icon version, and then import it to experience card layout, character icon replacement, status expressions and snowflake control points. An editor and main program that supports v3 are required. The examples are unofficial fan works, and the character art does not apply to the repository's MIT source code license.

## Make your first theme

1. Open QDeckThemeEditor.exe, click "Pick Color from Image" or select a preset.
2. Toggle light and dark preview. You can modify 19 colors of each mode, replace PNG icons in 16 positions, and set pop-up windows, rounded corners, spacing, titles, and navigation animations.
3. Fill in the theme name, click "Export Theme" and save it as .theme.json. After the editor is closed, the exported file can be reopened for modification.
4. Select the file in "Settings → Theme and Color → Import Theme" in QDeck. When sharing, just send this file.

## Choose a template

| [Template](../../templates) | Navigation effect |
|---|---|
| my topic | Default colors and static icons |
| pine forest | Breathe |
| iris | float lightly |
| Evening Sakura, Bay, Caramel | static |

Topic formats v1 to v3 contain data only. Dynamic effects are played by QDeck and the theme cannot load scripts or access hardware. Turn off QDeck interface animation to pause.

## Run from source

Using Windows x64 and Python 3.13, run the following command at the root of the repository.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

The executable file is generated in `dist/QDeckThemeEditor.exe`. Welcome to share templates through Pull Request. Please attach a shallow and dark preview, applicable version and material authorization instructions.

## license

Project source code adopted [MIT](../../LICENSE). test icon follow [Lucide License](../../data/icons/lucide/LICENSE.txt)。[Third-party component description](en/THIRD_PARTY.md)。
