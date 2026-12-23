# Edytor motywów QDeck

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Italiano](../../it/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md)

> Tłumaczenie automatyczne. Zobacz chiński oryginał.

Format motywu v1 dla QDeck 5.36.9 i nowszych. Edytor działa samodzielnie i po jego zakończeniu można go zamknąć.

![redaktor tematu](../../../preview.png)

## Robienie po raz pierwszy

1. Uruchom QDeckThemeEditor.exe i wybierz opcję „Uzyskaj kolor z obrazu” lub kliknij zestaw gotowych ustawień. Dostępne w formacie PNG, JPG, BMP, do 32 milionów pikseli. Obraz jest kolorowany tylko lokalnie, a oryginalny obraz nie zostanie zapisany w motywie.
2. Przełącz podgląd jasnego i ciemnego. Wybranie koloru głównego spowoduje ponowne wygenerowanie dwóch zestawów dopasowania kolorów. Zaleca się najpierw zdecydować o kolorze głównym, a następnie dopasować kolory osobno. Obydwa tryby aktualizują się razem po dostosowaniu odstępów, tytułów, zaokrąglonych narożników i efektów dynamicznych.
3. „Ikona i wyskakujące okno” może zastąpić pojedynczy plik PNG i dostosować tło, obramowanie i zaokrąglone rogi wyskakującego okna. „Gotowe” wraca do edytora. Zresetowanie usunie wszystkie podstawienia w wersji roboczej. Najpierw wyeksportuj wersję, którą chcesz zachować.
4. Po zmianie nazwy kliknij „Eksportuj motyw” i zapisz go jako .theme.json. Otwórz w Ustawieniach QDeck → Dopasowanie motywu i koloru → Importuj motyw. W przyszłości plik będzie można ponownie zaimportować do edytora, aby kontynuować modyfikacje. Proszę wyeksportować przed zamknięciem edytora, wersja robocza nie zostanie automatycznie zapisana.
5. Kliknij przełącznik od jasnego do ciemnego u góry QDeck, aby wyświetlić dwie wersje tej samej pracy. Wybierz wbudowany jasny, ciemny kolor lub postępuj zgodnie z instrukcjami systemu, aby wyjść z motywu. Jeśli podczas importowania pojawi się monit o zamianę tej samej nazwy lub komunikat o niskim kontraście, najpierw sprawdź podgląd.

## Przykłady i udostępnianie

„Mój motyw” to szablon podstawowy. „Pine Forest” wykorzystuje oddychanie, „Iris” wykorzystuje unoszenie się światła, a reszta domyślnie jest statyczna. Publikując swoją pracę, zaleca się załączenie dwóch zrzutów ekranu, płytkiego i ciemnego, odpowiednich wersji, opisu efektu dynamicznego, autora, źródła materiału i licencji. Udostępniaj tylko ikony, na których użycie masz pozwolenie. Użytkownicy potrzebują tylko pliku JSON motywu.

## Tworzenie interfejsu v1

Limit rozmiaru pliku JSON w formacie UTF-8 wynosi 256 KiB. Wymagane pola to wersja (liczba całkowita 1), nazwa (od 1 do 24 znaków drukowalnych), jasny, ciemny, styl i ikony. Nieznane pola lub skrypty nie zostaną załadowane. Można używać bezpośrednio[Podstawowy szablon](../../../../templates/我的主题.theme.json)。

Liczby 0, 1 i 2 narożników, gęstość, typ i styl wyskakującego okienka odpowiadają trzem biegom, od małego do dużego. Ruch używa wartości 0 do reprezentowania statycznego, 1 do reprezentowania wybranej ikony nawigacyjnej oddychającej, a 2 do reprezentowania lekkiego unoszenia się. Animacja jest aktualizowana co 50 milisekund, czyli w cyklu trwającym około 3,2 sekundy. Animacja zostanie wstrzymana podczas wysuwania tacy lub zamykania interfejsu. Motyw nie obsługuje skryptów, filmów i odniesień do zasobów zewnętrznych.

Jasne i ciemne zawierają poniższe kolory w formacie #RRGGBB. Wyskakujące okna odnoszą się do samodzielnie rysowanych wyskakujących okien i pasków podpowiedzi QDeck. Okna systemu Windows zarządzane są przez system.

| Pole | Cel |
|---|---|
| popup_bg | Wyskakujące tło |
| popup_line | Obramowanie okna wyskakującego |
| bg | Strona |
| card | karta |
| soft | Kontrola |
| line | rozdzielacz |
| text | Tekst |
| muted | Tekst pomocniczy |
| accent | kolor akcentujący |
| on_accent | tekst przycisku |
| selection | Wybierz tło |
| warning | ostrzeżenie |
| cpu | Krzywa procesora |
| gpu | Karta graficzna i pamięć wideo |
| ram | pamięć fizyczna |
| pagefile | pamięć wirtualna |
| ram_track | Dolne gniazdo pamięci |
| pagefile_track | wirtualny korytko |
| gpu_track | Dolne gniazdo pamięci |

## Opcjonalna ikona przycisku

ikony mogą być pustym obiektem. Każdy z poniższych elementów można wymienić niezależnie. Nieokreślone ikony używają stylu domyślnego. Zaleca się użycie kwadratowego pliku PNG z przezroczystym tłem i maksymalną szerokością i wysokością 4096 pikseli. Ikona jest skalowana, wyśrodkowana i eksportowana jako ciąg znaków Base64 linia po linii o wymiarach 48 × 48, składający się z surowych pikseli RGBA8888. Jasne i ciemne wspólne ikony, zaleca się sprawdzenie widoczności na obu tłach.

| Pole | lokalizacja |
|---|---|
| layout-dashboard | Przegląd |
| fan | fan |
| keyboard | urządzenia peryferyjne |
| chart-no-axes-combined | historia |
| settings | ustawienia |
| circle-question-mark | Opis |
| search | Szukaj |
| sun | zmień kolor na jasny |
| moon | przełącz na ciemność |
| fullscreen | pełny ekran |
| compact | małe okno |
| model | Szczegóły urządzenia |
| ec | Diagnoza EC |
| disclosure | Rozwiązanie wentylatorowe |
| touchpad | touchpad |
| camera | aparat |

## Samodzielna konstrukcja

Korzystanie z Pythona 3.13, PySide6 i PyInstaller 6 w systemie Windows x64. Uruchom następujące polecenie.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

Wygenerowany plik dist/QDeckThemeEditor.exe można uruchomić niezależnie. Kod źródłowy jest objęty dołączoną licencją MIT. Podczas dystrybucji gotowego produktu należy również pamiętać o licencjach na Qt, PySide6 i inne komponenty stron trzecich.
