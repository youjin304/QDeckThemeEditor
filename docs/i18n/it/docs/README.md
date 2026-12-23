# Editor di temi QDeck

[简体中文](../../../README.md) · [繁體中文](../../zh-TW/docs/README.md) · [English](../../en/docs/README.md) · [日本語](../../ja/docs/README.md) · [한국어](../../ko/docs/README.md) · [Deutsch](../../de/docs/README.md) · [Français](../../fr/docs/README.md) · [Español](../../es/docs/README.md) · [Português (Brasil)](../../pt-BR/docs/README.md) · [Русский](../../ru/docs/README.md) · [Türkçe](../../tr/docs/README.md) · [Bahasa Indonesia](../../id/docs/README.md) · [Tiếng Việt](../../vi/docs/README.md) · [Polski](../../pl/docs/README.md)

> Traduzione automatica. Consultare l’originale cinese.

Formato tema v1 per QDeck 5.36.9 e versioni successive. L'editor funziona in modo indipendente e può essere chiuso una volta completato.

![redattore del tema](../../../preview.png)

## Prima volta che lo faccio

1. Esegui QDeckThemeEditor.exe e seleziona "Ottieni colore dall'immagine" o fai clic su una serie di preimpostazioni. Disponibile in PNG, JPG, BMP, fino a 32 milioni di pixel. L'immagine viene colorata solo localmente e l'immagine originale non verrà scritta nel tema.
2. Attiva/disattiva l'anteprima chiara e scura. La selezione del colore principale rigenererà due set di corrispondenza dei colori. Si consiglia di decidere prima il colore principale e poi regolare i colori separatamente. Entrambe le modalità si aggiornano insieme quando regoli la spaziatura, i titoli, gli angoli arrotondati e gli effetti dinamici.
3. "Icona e finestra pop-up" può sostituire un singolo PNG e regolare lo sfondo, il bordo e gli angoli arrotondati della finestra pop-up. "Fatto" ritorna all'editor. Il ripristino cancellerà tutte le sostituzioni nella bozza, esporta prima la versione che desideri conservare.
4. Dopo aver modificato il nome, fai clic su "Esporta tema" e salvalo come .theme.json. Apri nelle Impostazioni di QDeck → Corrispondenza temi e colori → Importa tema. Il file potrà essere reimportato nell'editor in futuro per continuare le modifiche. Si prega di esportare prima di chiudere l'editor, la bozza non verrà salvata automaticamente.
5. Fai clic sull'interruttore da chiaro a scuro nella parte superiore di QDeck per visualizzare due versioni della stessa opera. Seleziona il colore chiaro integrato, il colore scuro o segui il sistema per uscire dal tema. Se durante l'importazione viene visualizzata una sostituzione con lo stesso nome o un messaggio a basso contrasto, controllare prima l'anteprima.

## Esempi e condivisioni

"Il mio tema" è il modello di base. "Pine Forest" utilizza la respirazione, "Iris" utilizza la luce fluttuante e il resto è statico per impostazione predefinita. Quando pubblichi il tuo lavoro, ti consigliamo di allegare due screenshot, superficiale e scuro, versioni applicabili, descrizione dell'effetto dinamico, autore, fonte del materiale e licenza. Condividi solo le icone che sei autorizzato a utilizzare. Gli utenti necessitano solo del file JSON del tema.

## Realizzare l'interfaccia v1

Il limite del file JSON UTF-8 è 256 KiB. I campi obbligatori sono versione (numero intero 1), nome (da 1 a 24 caratteri stampabili), chiaro, scuro, stile e icone. I campi o gli script sconosciuti non verranno caricati. Può essere utilizzato direttamente[Modello di base](../../../../templates/我的主题.theme.json)。

I numeri 0, 1 e 2 degli angoli, della densità, del tipo e del popup in stile corrispondono alle tre marce da piccola a grande. Il movimento utilizza 0 per rappresentare la staticità, 1 per rappresentare la respirazione dell'icona di navigazione selezionata e 2 per rappresentare la luce fluttuante. L'animazione si aggiorna ogni 50 millisecondi, un ciclo di circa 3,2 secondi. L'animazione verrà messa in pausa quando si ritrae il vassoio o si chiude l'interfaccia. Il tema non supporta script, video e riferimenti a risorse esterne.

Chiaro e scuro contengono ciascuno i colori seguenti nel formato #RRGGBB. Le finestre pop-up si riferiscono alle finestre pop-up autodisegnate e alle barre di richiesta di QDeck. Le finestre del sistema Windows sono gestite dal sistema.

| Campo | Scopo |
|---|---|
| popup_bg | Sfondo a comparsa |
| popup_line | Bordo della finestra pop-up |
| bg | Pagina |
| card | carta |
| soft | Controllo |
| line | divisore |
| text | Testo |
| muted | Testo ausiliario |
| accent | colore d'accento |
| on_accent | testo del pulsante |
| selection | Seleziona lo sfondo |
| warning | avvertimento |
| cpu | Curva della CPU |
| gpu | GPU e memoria video |
| ram | memoria fisica |
| pagefile | memoria virtuale |
| ram_track | Slot inferiore per memoria |
| pagefile_track | trogolo virtuale |
| gpu_track | Slot inferiore per memoria |

## Icona del pulsante opzionale

le icone possono essere un oggetto vuoto. Ciascuno dei seguenti elementi può essere sostituito in modo indipendente. Le icone non specificate utilizzano lo stile predefinito. Si consiglia di utilizzare un PNG quadrato con sfondo trasparente e larghezza e altezza massime di 4096 pixel. L'icona viene ridimensionata, centrata ed esportata come stringa Base64 riga per riga di pixel grezzi RGBA8888 48 × 48. Icone condivise chiare e scure, si consiglia di verificare la visibilità su entrambi gli sfondi.

| Campo | posizione |
|---|---|
| layout-dashboard | Panoramica |
| fan | ventilatore |
| keyboard | periferiche |
| chart-no-axes-combined | storia |
| settings | impostazioni |
| circle-question-mark | Descrizione |
| search | Cerca |
| sun | passare al colore chiaro |
| moon | passare al buio |
| fullscreen | schermo intero |
| compact | piccola finestra |
| model | Dettagli del dispositivo |
| ec | Diagnosi CE |
| disclosure | Soluzione con ventola |
| touchpad | touchpad |
| camera | fotocamera |

## Costruzione autonoma

Utilizzo di Python 3.13, PySide6 e PyInstaller 6 su Windows x64. Esegui il comando seguente.

```powershell
python -m pip install -r requirements.txt
python qdeck_theme_editor.py
python -m PyInstaller QDeckThemeEditor.spec
```

Il dist/QDeckThemeEditor.exe generato può essere eseguito in modo indipendente. Il codice sorgente è concesso in licenza in base alla licenza MIT allegata. Tieni inoltre presente le licenze per Qt, PySide6 e altri componenti di terze parti quando distribuisci il prodotto finito.
