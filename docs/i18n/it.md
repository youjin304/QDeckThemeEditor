# Editor di temi QDeck

[简体中文](../../README.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Deutsch](de.md) · [Français](fr.md) · [Español](es.md) · [Português (Brasil)](pt-BR.md) · [Русский](ru.md) · [Türkçe](tr.md) · [Bahasa Indonesia](id.md) · [Tiếng Việt](vi.md) · [Polski](pl.md)

> Traduzione automatica. Consultare l’originale cinese.


Seleziona la lingua dell'interfaccia nell'angolo in alto a destra. Utilizzare QDeck 5.37 e versioni successive per layout, controlli e icone di stato.

L'attuale versione del codice sorgente è **Editor di temi 1.1.0**。[Tipografia, icone ed emoticon di stato v3](it/docs/Theme-v3.md) · [Guida alla creazione e alla compatibilità dei temi dei livelli](it/docs/Theme-v2.md) · La versione nella pagina di download è soggetta al marchio Release.

per [QDeck](https://github.com/youjin304/QDeck) Crea temi per la versione 5.36.9 e successive. L'editor funziona in modo autonomo e supporta Windows x64. Le immagini sono colorate solo localmente.

[Scarica editore](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeckThemeEditor.exe) · [Scarica sei serie di modelli](https://github.com/youjin304/QDeckThemeEditor/releases/latest/download/QDeck-Themes-v1.zip) · [Creazione di tutorial ed elenchi di icone](it/docs/README.md) · [Versione e checksum](https://github.com/youjin304/QDeckThemeEditor/releases/latest)

![Anteprima leggera del tema Pineta](../preview.png)

## [Modello di presentazione natalizio di Aiyin · v3](it/templates/anon-christmas/README.md)

Scarica la versione standard, la versione con respirazione o la versione con icone pure, quindi importala per sperimentare il layout delle carte, la sostituzione delle icone dei personaggi, le espressioni di stato e i punti di controllo dei fiocchi di neve. Sono richiesti un editor e un programma principale che supporti la v3. Gli esempi sono lavori dei fan non ufficiali e la grafica dei personaggi non si applica alla licenza del codice sorgente MIT del repository.

## Crea il tuo primo tema

1. Apri QDeckThemeEditor.exe, fai clic su "Scegli colore dall'immagine" o seleziona un predefinito.
2. Attiva/disattiva l'anteprima chiara e scura. Puoi modificare 19 colori di ciascuna modalità, sostituire le icone PNG in 16 posizioni e impostare finestre pop-up, angoli arrotondati, spaziatura, titoli e animazioni di navigazione.
3. Inserisci il nome del tema, fai clic su "Esporta tema" e salvalo come .theme.json. Dopo aver chiuso l'editor, il file esportato può essere riaperto per modifiche.
4. Seleziona il file in "Impostazioni → Tema e colore → Importa tema" in QDeck. Durante la condivisione, invia semplicemente questo file.

## Scegli un modello

| [Modello](../../templates) | Effetto di navigazione |
|---|---|
| il mio argomento | Colori predefiniti e icone statiche |
| pineta | Respira |
| iride | galleggiare leggermente |
| Serata Sakura, Baia, Caramello | statico |

I formati degli argomenti da v1 a v3 contengono solo dati. Gli effetti dinamici vengono riprodotti da QDeck e il tema non può caricare script o accedere all'hardware. Disattiva l'animazione dell'interfaccia QDeck per mettere in pausa.

## Esegui dalla fonte

Utilizzando Windows x64 e Python 3.13, esegui il comando seguente nella root del repository.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m unittest discover -s tests
python -m PyInstaller QDeckThemeEditor.spec
```

Il file eseguibile viene generato in `dist/QDeckThemeEditor.exe`. Benvenuto nella condivisione dei modelli tramite Pull Request. Si prega di allegare un'anteprima superficiale e scura, la versione applicabile e le istruzioni per l'autorizzazione del materiale.

## licenza

Adottato il codice sorgente del progetto [MIT](../../LICENSE). segue l'icona di prova [Licenza Lucida](../../data/icons/lucide/LICENSE.txt)。[Descrizione dei componenti di terze parti](it/THIRD_PARTY.md)。
