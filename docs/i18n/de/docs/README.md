# QDeck-Theme-Editor

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> Maschinelle Übersetzung. Maßgeblich ist das chinesische Original.

Theme-Format v1 für QDeck 5.36.9 und höher. Der Editor läuft selbstständig und kann nach Abschluss geschlossen werden.

![Theme-Editor](../../../preview.png)

## Zum ersten Mal gemacht

1. Führen Sie QDeckThemeEditor.exe aus und wählen Sie „Farbe aus Bild abrufen“ oder klicken Sie auf eine Reihe von Voreinstellungen. Verfügbar in PNG, JPG, BMP, bis zu 32 Millionen Pixel. Das Bild wird nur lokal eingefärbt und das Originalbild wird nicht in das Thema geschrieben.
2. Hell-Dunkel-Vorschau umschalten. Wenn Sie die Hauptfarbe auswählen, werden zwei Farbanpassungssätze neu generiert. Es empfiehlt sich, sich zunächst für die Hauptfarbe zu entscheiden und dann die Farben separat anzupassen. Beide Modi werden gemeinsam aktualisiert, wenn Sie Abstände, Titel, abgerundete Ecken und dynamische Effekte anpassen.
3. „Symbol und Popup-Fenster“ kann ein einzelnes PNG ersetzen und den Hintergrund, den Rand und die abgerundeten Ecken des Popup-Fensters anpassen. Mit „Fertig“ gelangen Sie zurück zum Editor. Durch das Zurücksetzen werden alle Ersetzungen im Entwurf gelöscht. Bitte exportieren Sie zuerst die Version, die Sie behalten möchten.
4. Nachdem Sie den Namen geändert haben, klicken Sie auf „Design exportieren“ und speichern Sie es als .theme.json. Öffnen Sie in QDecks Einstellungen → Design und Farbanpassung → Design importieren. Die Datei kann in Zukunft erneut in den Editor importiert werden, um die Änderungen fortzusetzen. Bitte exportieren Sie, bevor Sie den Editor schließen. Der Entwurf wird nicht automatisch gespeichert.
5. Klicken Sie oben in QDeck auf den Hell-Dunkel-Schalter, um zwei Versionen desselben Werks anzuzeigen. Wählen Sie die integrierte helle oder dunkle Farbe aus oder folgen Sie dem System, um das Design zu verlassen. Wenn während des Imports eine gleichnamige Ersetzung oder eine Eingabeaufforderung mit geringem Kontrast erscheint, überprüfen Sie bitte zuerst die Vorschau.

## Beispiele und Teilen

„Mein Theme“ ist die Grundvorlage. „Pine Forest“ verwendet Atmung, „Iris“ verwendet Lichtschweben und der Rest ist standardmäßig statisch. Bei der Veröffentlichung Ihrer Arbeit wird empfohlen, zwei Screenshots (flach und dunkel), anwendbare Versionen, Beschreibung des dynamischen Effekts, Autor, Materialquelle und Lizenz beizufügen. Bitte geben Sie nur Symbole weiter, zu deren Verwendung Sie berechtigt sind. Benutzer benötigen nur die Theme-JSON-Datei.

## Schnittstelle v1 erstellen

Das UTF-8-JSON-Dateilimit beträgt 256 KiB. Die erforderlichen Felder sind Version (Ganzzahl 1), Name (1 bis 24 druckbare Zeichen), Hell, Dunkel, Stil und Symbole. Unbekannte Felder oder Skripte werden nicht geladen. Kann direkt verwendet werden[Grundvorlage](../../../../templates/我的主题.theme.json)。

Die Zahlen 0, 1 und 2 für Ecken, Dichte, Typ und Popup-Stil entsprechen den drei Zahnrädern von klein nach groß. Motion verwendet 0, um statisch darzustellen, 1, um das Atmen des ausgewählten Navigationssymbols darzustellen, und 2, um leichtes Schweben darzustellen. Die Animation wird alle 50 Millisekunden aktualisiert, ein Zyklus von etwa 3,2 Sekunden. Die Animation wird angehalten, wenn das Fach eingefahren oder die Schnittstelle geschlossen wird. Das Thema unterstützt keine Skripte, Videos und externen Ressourcenverweise.

Hell und Dunkel enthalten jeweils die unten aufgeführten Farben im Format #RRGGBB. Popup-Fenster beziehen sich auf die selbst erstellten Popup-Fenster und Eingabeaufforderungsleisten von QDeck. Windows-Systemfenster werden vom System verwaltet.

| Feld | Zweck |
|---|---|
| popup_bg | Popup-Hintergrund |
| popup_line | Rand des Popup-Fensters |
| bg | Seite |
| card | Karte |
| soft | Kontrolle |
| line | Teiler |
| text | Text |
| muted | Hilfstext |
| accent | Akzentfarbe |
| on_accent | Schaltflächentext |
| selection | Hintergrund auswählen |
| warning | Warnung |
| cpu | CPU-Kurve |
| gpu | GPU und Videospeicher |
| ram | physisches Gedächtnis |
| pagefile | virtueller Speicher |
| ram_track | Speichersteckplatz unten |
| pagefile_track | virtueller Trog |
| gpu_track | Speichersteckplatz unten |

## Optionales Schaltflächensymbol

Symbole können ein leeres Objekt sein. Jeder der folgenden Artikel kann unabhängig ersetzt werden. Nicht spezifizierte Symbole verwenden den Standardstil. Es wird empfohlen, ein quadratisches PNG mit transparentem Hintergrund und einer maximalen Breite und Höhe von 4096 Pixeln zu verwenden. Das Symbol wird skaliert und zentriert und als zeilenweise Base64-Zeichenfolge mit RGBA8888-Rohpixeln im Format 48 × 48 exportiert. Helle und dunkle gemeinsame Symbole. Es wird empfohlen, die Sichtbarkeit auf beiden Hintergründen zu überprüfen.

| Feld | Standort |
|---|---|
| layout-dashboard | Übersicht |
| fan | Ventilator |
| keyboard | Peripheriegeräte |
| chart-no-axes-combined | Geschichte |
| settings | Einstellungen |
| circle-question-mark | Beschreibung |
| search | Suchen |
| sun | auf helle Farbe umschalten |
| moon | auf dunkel schalten |
| fullscreen | Vollbild |
| compact | kleines Fenster |
| model | Gerätedetails |
| ec | EG-Diagnose |
| disclosure | Lüfterlösung |
| touchpad | Touchpad |
| camera | Kamera |

## Standalone-Build

Verwendung von Python 3.13, PySide6 und PyInstaller 6 unter Windows x64. Führen Sie den folgenden Befehl aus.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

Die generierte dist/QDeckThemeEditor.exe kann unabhängig ausgeführt werden. Der Quellcode ist unter der beiliegenden MIT-Lizenz lizenziert. Bitte beachten Sie beim Vertrieb des fertigen Produkts auch die Lizenzen für Qt, PySide6 und andere Komponenten von Drittanbietern.
