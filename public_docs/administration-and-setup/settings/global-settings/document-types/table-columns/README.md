# Colonne della tabella

Le colonne della tabella definiscono quali colonne ha la tabella delle voci di riga di un tipo di documento: cosa DocBits estrae in ogni colonna, cosa vede l'utente nella schermata di validazione e cosa viene inviato all'ERP in fase di esportazione.

**Dove:** Impostazioni → Elaborazione documenti → Tipi di documento → scheda del tipo di documento → link **Tabelle** (la pagina si intitola *Table columns*). Solo gli amministratori possono aprirla. Questa pagina configura le colonne della tabella delle voci di riga, non le colonne del cruscotto.

<figure><img src="../../../../../.gitbook/assets/table-columns-use-ai-20261207-it.png" alt="L’elenco Colonne della tabella del tipo di documento Fattura con il menu Utilizzare l’IA di una colonna aperto: Predefinito, Sì e No"><figcaption><p>L’elenco Table columns. Il menu Utilizzare l’IA di una colonna offre Predefinito, Sì e No.</p></figcaption></figure>

## Cosa vedi

Ogni riga è una colonna di una tabella. L'elenco mostra:

| Colonna | Significato |
|---|---|
| **Nome colonna** | Nome tecnico, generato dal titolo (maiuscole, trattini bassi). Viene usato negli script, nelle mappature di esportazione e nell'API. Non può essere modificato in seguito. |
| **Titolo** | Etichetta mostrata nella schermata di validazione. Fai clic sul titolo per modificarlo direttamente, oppure usa l'icona di traduzione nella colonna *Azioni* (*Aggiorna chiave di traduzione*). |
| **Tipo di colonna** | Amount, STRING, Date, Number o BOOLEAN. Determina la validazione e la formattazione. |
| **Nome tabella** | La tabella a cui appartiene la colonna, ad esempio `INVOICE_TABLE`. |
| **Obbligatoria** | Il documento non può essere approvato finché questa colonna è vuota in una qualsiasi riga. |
| **Read Only** | Gli utenti vedono il valore ma non possono modificarlo. |
| **Hidden** | La colonna non viene né mostrata né esportata. Serve per disattivare le colonne predefinite che non ti servono. |
| **Use AI** | Scelta a tre stati: Predefinito eredita la selezione AI del tipo di documento, Sì richiede esplicitamente la colonna e No la esclude dallo schema base. È separata da Obbligatoria, Sola lettura e Nascosta. Vedi [Use AI: Predefinito, Sì o No](editing-and-deleting-columns.md#use-ai-predefinito-si-o-no). |
| **Azioni** | Icona di traduzione: apre la finestra *Aggiorna chiave di traduzione*. Icona info: da dove proviene l'etichetta mostrata (la tua traduzione, il valore predefinito, la chiave). Menu a tre punti: *Delete*, solo per le colonne create dalla tua organizzazione; le colonne predefinite possono solo essere nascoste. |

Sopra l'elenco, un **campo di ricerca** filtra le righe (cerca in tutte le celle). Le colonne dell'elenco si possono riordinare con il trascinamento; questo ordine viene memorizzato solo nel tuo browser. Due pulsanti:

* **Crea nuova tabella**: una seconda tabella di voci di riga per il tipo di documento (ad esempio una tabella degli oneri accanto alla tabella degli articoli). La finestra chiede un *Table name*: viene memorizzato in maiuscolo, può contenere lettere, numeri, trattino e trattino basso (senza spazi) e deve essere univoco.
* **Aggiungi nuova colonna della tabella**: apre la finestra di dialogo descritta in [Aggiungere una nuova colonna](adding-a-new-column.md).

## Colonne predefinite e colonne personalizzate

Ogni tipo di documento viene fornito con un set di colonne predefinite (per le fatture: numero articolo, descrizione, quantità, prezzo unitario, importo totale, imposta, …). Appartengono a DocBits, non alla tua organizzazione, quindi non possono essere eliminate: nascondile invece. Le colonne che aggiungi tu appartengono alla tua organizzazione e possono essere eliminate.

{% hint style="info" %}
**Le modifiche valgono solo per i nuovi documenti.** Una colonna che aggiungi, nascondi o elimini compare sui documenti caricati o riavviati dopo la modifica. I documenti già presenti nella dashboard mantengono la tabella così come è stata estratta. Riavvia un documento per applicare la nuova configurazione.
{% endhint %}

## Pagine correlate

* [Scopo e utilizzo](purpose-and-use.md): dove compaiono le colonne della tabella
* [Aggiungere una nuova colonna](adding-a-new-column.md)
* [Modifica ed eliminazione delle colonne](editing-and-deleting-columns.md)
* [Buone pratiche](best-practices-2.md)
* [Risoluzione dei problemi](troubleshooting-1.md)
* [Campi di addestramento Linee/Tabella di addestramento](../../../../setup/document-training/training-line-fields-table-training/README.md): insegna a DocBits dove si trova la tabella di un fornitore
* [Tabella AI](../../../../../end-user-and-partner-section/end-user-section/ai-table/README.md): cosa vede l'utente nella schermata di validazione
* [Structured Output per le tabelle](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md): come l'AI usa le colonne
