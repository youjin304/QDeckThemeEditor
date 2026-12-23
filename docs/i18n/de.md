# QDeck-Theme-Editor

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> Maschinelle Übersetzung. Maßgeblich ist das chinesische Original.


Wählen Sie in der oberen rechten Ecke die Sprache der Benutzeroberfläche aus. Bitte verwenden Sie QDeck 5.37 und höher für Layout, Steuerelemente und Statussymbole.

Die aktuelle Quellcodeversion ist **Theme-Editor 1.1.0**。[Typografie, Symbole und Status-Emoticons v3](de/docs/Theme-v3.md) · [Leitfaden zur Erstellung und Kompatibilität von Ebenenthemen](de/docs/Theme-v2.md) · Die Version auf der Download-Seite unterliegt dem Release-Zeichen.

für [QDeck](https://github.com/youjin304/QDeck) Erstellen Sie Designs für Version 5.36.9 und höher. Der Editor läuft eigenständig und unterstützt Windows x64. Bilder sind nur lokal koloriert.

[Editor herunterladen](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Laden Sie sechs Vorlagensätze herunter](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Erstellen von Tutorials und Symbollisten](de/docs/README.md) · [Version und Prüfsumme](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Leichte Vorschau des Pine Forest-Themas](../preview.png)

## [Aiyins Weihnachten · v3-Präsentationsvorlage](de/templates/anon-christmas/README.md)

Laden Sie die Standardversion, die Atmungsversion oder die reine Symbolversion herunter und importieren Sie sie dann, um das Kartenlayout, das Ersetzen von Charaktersymbolen, Statusausdrücke und Schneeflockenkontrollpunkte zu erleben. Es sind ein Editor und ein Hauptprogramm erforderlich, die v3 unterstützen. Bei den Beispielen handelt es sich um inoffizielle Fanwerke und die Charaktergrafiken gelten nicht für die MIT-Quellcodelizenz des Repositorys.

## Erstellen Sie Ihr erstes Thema

1. Öffnen Sie QDeckThemeEditor.exe, klicken Sie auf „Farbe aus Bild auswählen“ oder wählen Sie eine Voreinstellung aus.
2. Hell-Dunkel-Vorschau umschalten. Sie können 19 Farben jedes Modus ändern, PNG-Symbole an 16 Positionen ersetzen und Popup-Fenster, abgerundete Ecken, Abstände, Titel und Navigationsanimationen festlegen.
3. Geben Sie den Theme-Namen ein, klicken Sie auf „Theme exportieren“ und speichern Sie es als .theme.json. Nachdem der Editor geschlossen wurde, kann die exportierte Datei zur Änderung erneut geöffnet werden.
4. Wählen Sie die Datei unter „Einstellungen → Thema und Farbe → Thema importieren“ in QDeck aus. Beim Teilen senden Sie einfach diese Datei.

## Wählen Sie eine Vorlage

| [Vorlage](../../templates) | Navigationseffekt |
|---|---|
| mein Thema | Standardfarben und statische Symbole |
| Kiefernwald | Atme |
| Iris | leicht schweben |
| Abend-Sakura, Lorbeer, Karamell | statisch |

Die Themenformate v1 bis v3 enthalten nur Daten. Dynamische Effekte werden von QDeck abgespielt und das Theme kann keine Skripte laden oder auf Hardware zugreifen. Schalten Sie die Animation der QDeck-Benutzeroberfläche aus, um sie anzuhalten.

## Von der Quelle ausführen

Führen Sie unter Windows x64 und Python 3.13 den folgenden Befehl im Stammverzeichnis des Repositorys aus.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

Die ausführbare Datei wird in generiert `dist/QDeckThemeEditor.exe`. Willkommen beim Teilen von Vorlagen über Pull Request. Bitte fügen Sie eine flache und dunkle Vorschau, die entsprechende Version und Anweisungen zur Materialautorisierung bei.

## Lizenz

Quellcode des Projekts übernommen [MIT](../../LICENSE). Testsymbol folgen [Lucide-Lizenz](../../data/icons/lucide/LICENSE.txt)。[Beschreibung der Komponenten von Drittanbietern](de/THIRD_PARTY.md)。
