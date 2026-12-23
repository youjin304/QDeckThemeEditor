# Edytor motywów QDeck

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Italiano](it.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md)

> Tłumaczenie automatyczne. Zobacz chiński oryginał.


Wybierz język interfejsu w prawym górnym rogu. Aby uzyskać układ, elementy sterujące i ikony stanu, użyj QDeck 5.37 i nowszych wersji.

Obecna wersja kodu źródłowego to **Edytor motywów 1.1.0**。[Typografia, ikony i emotikony statusu v3](pl/docs/Theme-v3.md) · [Przewodnik dotyczący tworzenia motywów warstw i zgodności](pl/docs/Theme-v2.md) · Wersja na stronie pobierania podlega oznaczeniu wydania.

dla [QDeck](https://github.com/youjin304/QDeck) Twórz motywy dla wersji 5.36.9 i nowszych. Edytor działa samodzielnie i obsługuje system Windows x64. Zdjęcia są kolorowane tylko lokalnie.

[Pobierz edytor](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Pobierz sześć zestawów szablonów](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Tworzenie samouczków i list ikon](pl/docs/README.md) · [Wersja i suma kontrolna](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Lekki podgląd motywu Lasu Sosnowego](../preview.png)

## [Boże Narodzenie Aiyin · Szablon prezentacji v3](pl/templates/anon-christmas/README.md)

Pobierz wersję standardową, wersję oddychającą lub wersję z czystą ikoną, a następnie zaimportuj ją, aby poznać układ kart, wymianę ikon postaci, wyrażenia statusu i punkty kontrolne płatka śniegu. Wymagany jest edytor i program główny obsługujący wersję 3. Przykłady są nieoficjalnymi dziełami fanów, a grafika postaci nie ma zastosowania do licencji na kod źródłowy MIT repozytorium.

## Stwórz swój pierwszy motyw

1. Otwórz plik QDeckThemeEditor.exe, kliknij „Wybierz kolor z obrazu” lub wybierz ustawienie wstępne.
2. Przełącz podgląd jasnego i ciemnego. Możesz modyfikować 19 kolorów każdego trybu, zamieniać ikony PNG w 16 pozycjach i ustawiać wyskakujące okna, zaokrąglone rogi, odstępy, tytuły i animacje nawigacji.
3. Wpisz nazwę motywu, kliknij „Eksportuj motyw” i zapisz go jako .theme.json. Po zamknięciu edytora wyeksportowany plik można ponownie otworzyć w celu modyfikacji.
4. Wybierz plik w „Ustawienia → Motyw i kolor → Importuj motyw” w QDeck. Podczas udostępniania po prostu wyślij ten plik.

## Wybierz szablon

| [Szablon](../../templates) | Efekt nawigacji |
|---|---|
| mój temat | Domyślne kolory i ikony statyczne |
| las sosnowy | Oddychaj |
| irys | unosić się lekko |
| Wieczorna Sakura, Zatoka, Karmel | statyczny |

Formaty tematów od v1 do v3 zawierają tylko dane. Efekty dynamiczne są odtwarzane przez QDeck, a motyw nie może ładować skryptów ani uzyskać dostępu do sprzętu. Wyłącz animację interfejsu QDeck, aby ją wstrzymać.

## Uruchom ze źródła

Używając systemu Windows x64 i języka Python 3.13, uruchom następujące polecenie w katalogu głównym repozytorium.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

Plik wykonywalny jest generowany w `dist/QDeckThemeEditor.exe`. Zapraszamy do udostępniania szablonów za pośrednictwem żądania ściągnięcia. Proszę załączyć płytki i ciemny podgląd, odpowiednią wersję oraz instrukcje autoryzacji materiału.

## licencja

Przyjęto kod źródłowy projektu [MIT](../../LICENSE). ikona testu, postępuj zgodnie z nią [Licencja Lucide](../../data/icons/lucide/LICENSE.txt)。[Opis komponentów innej firmy](pl/THIRD_PARTY.md)。
