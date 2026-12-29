# Colonne e correzioni

[AI Table](README.md) · [Structured Output per le tabelle](structured-output.md)

## Modificare una colonna

### Scegliere la colonna giusta (rimappatura)

Usa questa funzione quando un valore si trova nella colonna sbagliata, ad esempio l'importo netto è in *Importo totale* oppure *Quantità* è vuota anche se la fattura la riporta.

1. Fai clic sul **nome della colonna** nell'intestazione.
2. Scegli la colonna della tabella configurata a cui i valori appartengono davvero.

<figure><img src="../../../.gitbook/assets/ai-table-map-column-it.png" alt="L'elenco dei nomi di colonna aperto sopra la colonna Descrizione"><figcaption><p>Fai clic sul nome della colonna e scegli quale colonna deve essere. Scorri l'elenco per vedere tutte le colonne della tabella configurate.</p></figcaption></figure>

DocBits riformatta subito la tabella, solo per questo documento. Se la colonna scelta è già usata da un'altra colonna, una finestra di dialogo *Rimappare "…"?* avvisa che l'altra colonna diventerà non mappata. Conferma per continuare; l'altra colonna mostra allora l'icona di errore *Selezionare una colonna da mappare dal menu a tendina*, così puoi scegliere una colonna anche per essa.

### Il menu con i tre puntini

<figure><img src="../../../.gitbook/assets/ai-table-column-menu-it.png" alt="Menu con i tre puntini con Cancellare la colonna ed Extract From"><figcaption><p>Il menu con i tre puntini di una colonna, qui Descrizione. Si apre verso sinistra, sotto i tre puntini di quella colonna.</p></figcaption></figure>

| Voce | Cosa fa |
| --- | --- |
| **Cancellare la colonna** | Nasconde la colonna. Una conferma indica *Le modifiche saranno scartate*; scegli **Fatto**. La tabella viene ricostruita senza la colonna. Usa **Ripristino della colonna della tabella** nella barra degli strumenti a piè di pagina per riportare le colonne nascoste. |
| **Disattivare la colonna** | Per una colonna che hai aggiunto tu: la nasconde senza rieseguire l'AI. |
| **Formattazione degli importi** | Solo per le colonne di importo. Scegli come vengono letti i numeri (separatori dei decimali e delle migliaia). **Auto** lascia decidere a DocBits. |
| **Extract From** | Indica all'AI di prendere il valore dalla riga **Above** (sopra) o **Below** (sotto) l'etichetta della colonna. Lascialo vuoto se il valore si trova nella posizione normale. |

### Barra degli strumenti a piè di pagina

<figure><img src="../../../.gitbook/assets/ai-table-footer-toolbar-it.png" alt="Icone della barra degli strumenti a piè di pagina per la tabella"><figcaption><p>Le icone della tabella nel piè di pagina della schermata di validazione, da sinistra a destra.</p></figcaption></figure>

| Icona (tooltip) | Cosa fa |
| --- | --- |
| **Vai alla vista di estrazione della tabella** | Apre l'addestramento classico della tabella. Se il documento ha una tabella AI, DocBits avvisa: *La tabella è già stata estratta dall'IA. Vuoi addestrarla manualmente? Una volta salvate le regole, queste vengono utilizzate per prime e l'IA estrae la tabella solo se non trova righe. Le regole di tabella salvate si applicano a tutti i documenti di questo tipo presenti nella tua organizzazione che DocBits riconosce come aventi lo stesso layout, anche se provengono da altri fornitori.* |
| **Aggiungere colonne mappate vuote** | Apre **Impostazioni delle colonne** per aggiungere le colonne configurate che l'AI non ha compilato, così puoi digitare i valori a mano. |
| **Mostra le colonne non mappate** / **Nascondere le colonne non mappate** | Mostra o nasconde le colonne restituite dall'AI che non sono mappate a una colonna configurata. Per impostazione predefinita sono nascoste. La scelta viene salvata con il documento. Finché queste colonne sono visibili, una colonna non mappata che contiene valori può trattenere il documento. Mappa la colonna, nascondi di nuovo le colonne non mappate oppure usa **Ignorare la convalida della tabella**. Le colonne vuote e quelle che hai eliminato non bloccano. |
| **Estrazione della tabella dei blocchi per questo fornitore** | Disattiva l'estrazione della tabella per questo layout, non per il nome del fornitore. Il blocco vale per tutti i documenti dello stesso tipo di documento della tua organizzazione che DocBits assegna a questo layout, compresi quelli di altri fornitori. |
| **Cancellare la tabella** | Svuota la tabella nell'editor. |
| **Aggiungere una nuova colonna alla tabella** | Aggiunge una colonna personalizzata. Solo amministratori. |
| **Aggiungere una nuova riga di tabella** | Aggiunge una riga vuota. |
| **Ignorare la convalida della tabella** | Ignora la convalida della tabella per questo documento. |
| **Ripristino della colonna della tabella** | Riporta tutte le colonne che hai eliminato. |

<figure><img src="../../../.gitbook/assets/ai-table-columns-settings-it.png" alt="Finestra Impostazioni delle colonne con due elenchi"><figcaption><p>Impostazioni delle colonne: sposta le colonne da <em>Colonne disponibili</em> a <em>Colonne della tabella</em> con i pulsanti a freccia, poi scegli <strong>Fatto</strong>.</p></figcaption></figure>

**Come controllo una colonna spostata?** · [Controllo del documento](../../../practice/50-cases.md#set-2)
