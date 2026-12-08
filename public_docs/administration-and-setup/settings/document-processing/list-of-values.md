# Elenchi di valori

## Panoramica

Un elenco di valori fornisce opzioni predefinite per un campo, ad esempio tipi di fattura o valute. Ogni voce ha un **Valore** memorizzato e può avere **Sinonimi** ed **Etichette** tradotte. Usa gli elenchi quando configuri i menu a discesa nei [Campi](../global-settings/document-types/fields/README.md) e la validazione dei campi.

Elenchi e voci possono essere limitati a una sotto-organizzazione. Le traduzioni controllano l'etichetta mostrata per una lingua; il valore sottostante resta lo stesso.

Modifica un elenco quando cambiano i tuoi dati anagrafici, ad esempio quando viene introdotto un nuovo tipo di fattura. I campi e le regole di validazione che fanno riferimento a un elenco ne leggono le voci: controlla dove viene usato un elenco prima di rinominare o eliminare le sue voci.

## Come accedere

Apri **Impostazioni → Elaborazione Documenti** (gruppo **Elaborazione Documenti** della barra laterale), espandi **Ricerca di dati anagrafici** e seleziona **Elenco dei valori**.

Usa **Cerca negli elenchi** nel pannello di sinistra per trovare un elenco, poi selezionane il nome. Le sue voci compaiono a destra. Un numero accanto al nome dell'elenco indica quante voci sono state caricate. L'icona della cartella con una stella identifica un elenco definito dal sistema.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-it.png" alt="Vista iniziale degli elenchi di valori con Cerca negli elenchi e Nuovo, prima di selezionare un elenco; i nomi configurati sono nascosti."><figcaption><p>Trova e seleziona un elenco nel pannello di sinistra per aprirne le voci. In questa panoramica i nomi configurati sono nascosti.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/list-of-values-toolbar-20261207-it.png" alt="Invoice Type selezionato nel pannello di sinistra; la barra degli strumenti mostra Ordina per: Valore con A-Z e Z-A, Importa CSV e Aggiungi riga sopra la tabella con Valore, Sotto-Organizzazione, Sinonimi, Lingua ed Etichetta"><figcaption><p>La selezione di un elenco apre la tabella delle voci. La barra degli strumenti offre l'ordinamento, <strong>Importa CSV</strong> e <strong>Aggiungi riga</strong>.</p></figcaption></figure>

### La tabella delle voci

La barra degli strumenti sopra la tabella offre **Ordina per: Valore** con **A-Z** e **Z-A**, **Importa CSV** e **Aggiungi riga**. La tabella ha le colonne **Valore**, **Sotto-organizzazione**, **Sinonimi**, **Lingua** ed **Etichetta**, oltre a un menu **Azioni** per ogni riga.

- Seleziona l'intestazione **Valore**, **Sotto-organizzazione** o **Sinonimi** per ordinare in base a quella colonna.
- Trascina l'intestazione di una colonna per cambiare l'ordine delle colonne. L'ordine viene ricordato solo nel tuo browser, quindi non cambia per gli altri utenti.
- Usa la casella di controllo in una riga, oppure la casella nell'intestazione per selezionare tutte le righe. Con righe selezionate compare sopra la tabella un controllo di copia per **Duplica**.

## Come aggiungere o eliminare un elenco

### Creare un nuovo elenco di valori

1. Seleziona **Nuovo** sopra i nomi degli elenchi nel pannello di sinistra.
2. Inserisci un **Nome**. Il nome può contenere solo lettere e trattini bassi e deve essere univoco; un nome già esistente viene rifiutato con il messaggio "Already exists".
3. Facoltativamente, seleziona le **Sotto-organizzazioni** per limitare l'ambito dell'elenco. Lascia vuoto il campo se l'elenco deve essere disponibile a tutta l'organizzazione.
4. Seleziona **Salva** per crearlo. Chiudi la finestra con **X** per uscire senza creare un elenco.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-it-20261031.png" alt="Finestra vuota Crea nuovo elenco con Nome, Sotto-organizzazioni, il comando di chiusura e Salva"><figcaption><p>Nuovo apre questa finestra. Nome identifica l'elenco; Sotto-organizzazioni ne limita l'ambito. Salva crea l'elenco.</p></figcaption></figure>

### Come eliminare un elenco

Per un elenco creato dalla tua organizzazione, apri il menu a tre punti accanto al nome e seleziona **Elimina**. Una finestra di conferma chiede se rimuoverlo. Conferma solo l'elenco previsto. Gli elenchi definiti dal sistema non hanno il menu di eliminazione.

## Come aggiungere, modificare o rimuovere valori di un elenco esistente

### Aggiungere valori manualmente

1. Seleziona l'elenco nel pannello di sinistra.
2. Seleziona **Aggiungi riga** sopra la tabella. Il modulo **Creare valori** si apre sotto la tabella.
3. Inserisci il **Valore** memorizzato e, se necessario, la sua **Sotto-organizzazione**.
4. Facoltativamente aggiungi dei **Sinonimi**. Premi **Invio** dopo ciascuno perché diventi un chip.
5. In **Traduzioni**, seleziona una **Lingua** e inserisci un'**Etichetta** non vuota. Una nuova voce richiede almeno una traduzione completa.
6. Seleziona **Salva** per memorizzare la voce, oppure **Annulla** per chiudere il modulo senza salvarla.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-it-20261031.png" alt="Il modulo vuoto Creare valori aperto da Aggiungi riga, con Valore, Sotto-organizzazione, Sinonimi, Lingua, Etichetta, Aggiungi traduzione, Annulla e Salva"><figcaption><p>Aggiungi riga apre il modulo della voce sotto la tabella. Inserisci il valore e almeno un'etichetta di lingua prima di salvare; Annulla chiude il modulo senza memorizzare una voce.</p></figcaption></figure>

### Modificare i valori esistenti

Seleziona una riga per aprire il suo modulo **Edit Value** sotto la tabella, oppure usa **Modifica** nel menu **Azioni** della riga. Aggiorna i campi modificabili e seleziona **Save Changes**. **Annulla** o la **X** di chiusura nell'intestazione del modulo scarta la modifica non salvata. Selezionando di nuovo la stessa riga, il modulo si chiude. I campi protetti restano di sola lettura; anche il Valore memorizzato può essere bloccato quando esistono già traduzioni.

Il menu della riga offre anche **Duplica**. Per duplicare più voci, seleziona le loro caselle e usa il controllo di copia sopra la tabella. La duplicazione crea voci aggiuntive.

### Eliminare i valori

Per una voce creata dalla tua organizzazione, il menu **Azioni** della riga include **Elimina**. **Elimina** rimuove la voce immediatamente. Non c'è alcuna finestra di conferma e non è possibile annullare, quindi scegli questa azione solo per una voce che intendi rimuovere. (L'eliminazione di un intero elenco, invece, chiede una conferma.) Le voci definite dal sistema non offrono questa azione.

## Importare valori da CSV

Usa **Importa CSV** per aggiungere o aggiornare molte voci dell'elenco selezionato in una sola volta, invece di inserirle una per una con **Aggiungi riga**. Usalo per il caricamento iniziale di un grande elenco di dati anagrafici o per aggiornamenti periodici in blocco da un altro sistema.

1. Seleziona l'elenco nel pannello di sinistra e seleziona **Importa CSV** nella barra degli strumenti. Si apre la finestra **Importa valori da CSV** per quell'elenco.
2. Se ti serve un modello, scarica **CSV di esempio: una lingua** oppure **CSV di esempio: più lingue** nella finestra.
3. Scegli il **File** (un file `.csv`).
4. Imposta il **Delimitatore**. Il valore predefinito è `;`; è disponibile anche `,`. Scegli quello effettivamente usato dal tuo file, altrimenti l'intestazione non viene riconosciuta.
5. Facoltativamente seleziona una **Sotto-organizzazione** (mostrata solo se la tua organizzazione ha sotto-organizzazioni) a cui assegnare le voci importate.
6. Per un vecchio file a lingua singola con una colonna `label`, imposta **Lingua della colonna label**. Il valore predefinito è l'inglese; non serve per i file con una colonna per lingua.
7. Seleziona **Importa CSV**. Il pulsante resta disattivato finché non viene scelto un file. **Chiudere** chiude la finestra senza importare.

<figure><img src="../../../.gitbook/assets/list-of-values-import-csv-20261207-it.png" alt="Finestra Importa valori da CSV con i collegamenti ai CSV di esempio, File, Delimitatore, Sotto-organizzazione e Lingua della colonna label, Chiudere e Importa CSV"><figcaption><p>La finestra <strong>Importa valori da CSV</strong> per l'elenco selezionato. Non è stato scelto alcun file, quindi <strong>Importa CSV</strong> è ancora disattivato.</p></figcaption></figure>

**Formato del file**

- La prima riga indica i nomi delle colonne. I nomi non distinguono tra maiuscole e minuscole e l'ordine non conta.
- `value` è obbligatorio. Aggiungi almeno una colonna di lingua usando i codici lingua `en-us`, `de`, `fr`, `es-es`, `it`, `nl` o `zh`. Una colonna `synonyms` è facoltativa.
- Vengono scritte solo le celle compilate. Una cella vuota, o una colonna di lingua assente dal file, lascia invariata l'etichetta esistente in quella lingua, quindi un file a lingua singola non rimuove mai le etichette in altre lingue.
- Le voci già presenti nell'elenco vengono aggiornate invece di essere duplicate; lo stesso valore non deve comparire due volte nello stesso file.
- Un valore può avere al massimo 100 caratteri e un'etichetta al massimo 255 caratteri.

Dopo l'importazione la finestra indica quanti valori ed etichette sono stati creati e aggiornati. Se il file viene rifiutato, la finestra elenca le righe interessate con il motivo, ad esempio una colonna `value` mancante, una colonna di lingua non supportata o un valore duplicato, e del file non viene memorizzato nulla. Correggi le righe e importa di nuovo.

## Aggiungere traduzioni ai tuoi valori

Nel modulo della voce scegli la **Lingua** e inserisci la sua **Etichetta**. Le lingue disponibili sono inglese, tedesco, francese, spagnolo, italiano, olandese e cinese. Seleziona **Aggiungi traduzione** per un'altra lingua e un'altra etichetta. Completa o rimuovi le righe di traduzione vuote aggiuntive prima di salvare. Quando è presente una riga di traduzione rimovibile, il suo cestino rimuove quella traduzione dal modulo; salva il modulo per memorizzare la modifica.

## Elenchi e righe definiti dal sistema

Gli elenchi di sistema sono contrassegnati da un'icona di cartella con una stella e non possono essere eliminati. Possono contenere voci aggiuntive create dalla tua organizzazione.

Le voci definite dal sistema e le traduzioni ereditate hanno campi protetti. Usa i controlli modificabili per le voci e le traduzioni della tua organizzazione. L'assenza dell'azione Elimina identifica una voce protetta; un elenco di sistema può contenere sia voci protette sia voci create dall'organizzazione.

## Video tutorial: dati anagrafici ed elenchi di valori

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/it.mp4" %}
Fonti dei dati anagrafici, elenchi di valori e impostazioni dei dati anagrafici in DocBits
{% endembed %}

Il video mostra le fonti dei dati anagrafici, gli elenchi di valori e le impostazioni dei dati anagrafici di un tipo di documento.
