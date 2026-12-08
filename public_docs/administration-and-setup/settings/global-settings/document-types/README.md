# Tipi di documento

Un tipo di documento indica a DocBits che tipo di documento sta elaborando (ad esempio una fattura o una conferma d'ordine) e come: quali campi e colonne di tabella vengono estratti, come i valori vengono corretti e controllati, quale layout vede chi esegue la revisione e quali script vengono eseguiti. Ogni tipo di documento viene configurato separatamente.

**Dove:** Impostazioni → Elaborazione dei documenti → Tipi di Documento (gruppo **Elaborazione dei documenti** nella barra laterale). È necessario l'accesso come amministratore.

{% embed url="https://youtu.be/pFz_6tvNlU4" %}
DocBits Document Types Explained: Create, Configure & Assign Processing Settings
{% endembed %}

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-it.png" alt="La pagina Tipi di documento con la sezione Tipi di documento predefiniti: le schede Fattura, Nota di credito, Nota di consegna, Conferma dell’ordine, Contratto e Ritenuta d’acconto totale, ciascuna con il badge Standard, gli interruttori Attivare ed Estrazione, un ingranaggio delle impostazioni e i collegamenti di configurazione come Layout, Campi, Tabelle e Sottotipi di documento"><figcaption><p>La pagina Tipi di documento. Ogni scheda contiene gli interruttori Attivare ed Estrazione, l'ingranaggio delle impostazioni e i collegamenti di configurazione descritti di seguito.</p></figcaption></figure>

## Panoramica

La pagina Tipi di Documento elenca tutti i tipi di documento riconosciuti ed elaborati da DocBits. È suddivisa in due sezioni:

* **Tipi di documento predefiniti**: tipi preconfigurati forniti da DocBits (ad esempio Invoice, Credit Note, Delivery Note, Order Confirmation, Purchase Order e Contract; l'elenco esatto dipende dalla tua organizzazione). Ogni scheda riporta un badge **Standard**. Questi tipi non possono essere eliminati. I tipi non disponibili per il tuo gruppo di utenti non vengono mostrati.
* **Tipi di documento personalizzati**: tipi che crei per le tue esigenze aziendali specifiche. Una scheda personalizzata mostra inoltre un'icona del cestino per eliminare il tipo. Un tipo personalizzato non può essere rinominato dopo la creazione.

<figure><img src="../../../../.gitbook/assets/doctypes-custom-overview-20261207-it.png" alt="La sezione Tipi di documenti personalizzati della pagina Tipi di documento con il pulsante Nuovo; ogni scheda personalizzata mostra gli interruttori Attivare ed Estrazione, l’ingranaggio delle impostazioni e l’icona del cestino"><figcaption><p>La sezione Tipi di documenti personalizzati. A differenza dei tipi predefiniti, ogni scheda personalizzata ha l'icona del cestino.</p></figcaption></figure>

## Controlli per tipo di documento

Ogni scheda di un tipo di documento mostra:

| Controllo | Descrizione |
|---------|-------------|
| **Attiva** | Interruttore che abilita o disabilita questo tipo di documento per l'elaborazione. Vedi [Attivare o disattivare un tipo di documento](activation.md). |
| **Estrazione** | Interruttore che seleziona la modalità di estrazione, **Flex** o **Fix**. Non attiva né disattiva l'estrazione. La modalità può essere modificata solo per i tipi di documento personalizzati; per i tipi predefiniti la modifica viene rifiutata con un messaggio di errore. |
| **Impostazioni** (icona a ingranaggio) | Apre [Altre impostazioni](more-settings/README.md) per questo tipo di documento, ad esempio Regole di convalida personalizzate, Regole di trasformazione e Rilevamento dei duplicati. |
| **Elimina** (icona del cestino, solo tipi personalizzati) | Elimina il tipo di documento personalizzato dopo una conferma. Vedi [Eliminare un tipo di documento personalizzato](#eliminare-un-tipo-di-documento-personalizzato). |

## Collegamenti di configurazione

Sotto gli interruttori Attiva ed Estrazione, ogni scheda contiene collegamenti alle aree di configurazione di quel tipo di documento. **Layout**, **Campi**, **Tabelle**, **Addestramento del modello** e **Sottotipi di documento** sono sempre visibili. **Regole di convalida**, **Regole di trasformazione**, **Script**, **E-Doc** e **Registri** compaiono solo quando la funzione corrispondente è attivata per il tipo o per l'organizzazione, quindi una scheda può mostrare meno collegamenti rispetto all'elenco seguente.

| Collegamento | Cosa configuri | Guida |
|------|--------------------|-------|
| **Layout** | Dove si trovano i campi sull'immagine del documento nella vista di convalida. | [Layout Manager](layout-manager/README.md) |
| **Campi** | I campi dati che DocBits estrae da questo tipo di documento. | [Campi](fields/README.md) |
| **Tabelle** | Le colonne della tabella delle righe. | [Colonne della tabella](table-columns/README.md) |
| **Regole di convalida** | Le tue regole per i valori che devono essere corretti prima che un documento possa essere esportato. | [Regole di convalida personalizzate](custom-validation-rules.md) |
| **Regole di trasformazione** | Passaggi che correggono i valori dopo l'estrazione e prima della convalida. | [Regole di trasformazione](transformation-rules/README.md) |
| **Script** | Script che vengono eseguiti durante l'elaborazione di un documento. | [Script](script/README.md) |
| **Addestramento del modello** | I dati di addestramento e il modello per questo tipo di documento. | [Addestramento del modello](model-training/README.md) |
| **E-Doc** | Standard di documenti elettronici come XRechnung, ZUGFeRD, EDI e FatturaPA. | [E-Doc](edi/README.md) |
| **Sottotipi di documento** | Sottocategorie di questo tipo di documento, ad esempio una per ogni modello di fornitore. | [Sottotipi di documento](document-sub-types.md) |
| **Registri** | Una voce per ogni valutazione di una regola di convalida, di trasformazione o di selezione del layout, inclusa la traccia delle condizioni. | [Registri](custom-validation-rules.md#logs) |

## Regole di convalida personalizzate

Le regole di convalida personalizzate sono regole che **scrivi tu** per un singolo tipo di documento. Controllano valori che i controlli standard dei campi non possono coprire, ad esempio un codice fiscale del fornitore richiesto solo per le fatture tedesche superiori a 250 EUR, oppure una data di scadenza che non deve essere anteriore alla data della fattura. Ogni regola ha una condizione che decide se si applica, un controllo che deve essere vero e una gravità che decide se una violazione blocca il documento (Error) o mostra solo un messaggio (Warning).

Due aspetti da sapere prima di utilizzarle:

* Le regole vengono attivate **per tipo di documento**, non per l'intera organizzazione. Apri l'ingranaggio delle impostazioni della scheda, apri il pannello **Regole di convalida personalizzate** e attiva l'interruttore. La scheda mostra quindi il collegamento **Regole di convalida**.
* Finché l'interruttore è attivo, i controlli integrati sugli importi (importo totale = netto + imposta e i controlli sugli importi di riga) vengono sostituiti dalle tue regole. Ricrea come regole i controlli su cui fai affidamento prima di attivarlo.

Il collegamento sulla scheda apre l'elenco delle regole del tipo di documento, dove crei, attivi, modifichi, testi ed elimini le regole.

{% hint style="info" %}
Per copiare una regola invece di ricostruirla, segui [Duplicare una regola di convalida personalizzata](duplicate-a-custom-validation-rule.md).
{% endhint %}

[Regole di convalida personalizzate](custom-validation-rules.md) spiega l'intero flusso di lavoro: attivazione, elenco delle regole, i tre livelli (campo di testata, riga di tabella, intera tabella), i controlli (Required, Formula, Pattern, Range, Compare fields, Allowed values, List of Values), il passaggio della condizione [Condizioni della regola (Si applica quando)](rule-conditions-applies-when.md), il test di una regola su un documento, i [Registri](custom-validation-rules.md#logs) di esecuzione, ricette pronte all'uso e la risoluzione dei problemi.

## Campi e informazioni obbligatorie

Il collegamento **Campi** di una scheda apre la configurazione dei campi del tipo di documento: gruppo, nome tecnico del campo, etichetta di visualizzazione, obbligatorio, sola lettura, nascosto e soglie OCR e Match Score. Un'etichetta di visualizzazione leggibile è un'impostazione separata dal nome tecnico del campo; modificarla non crea un nuovo campo. Contrassegnare un campo come obbligatorio significa che deve essere fornito un valore. Non inventa un valore mancante e non garantisce un'estrazione corretta. Vedi [Campi](fields/README.md) e [Aggiungere e modificare i campi](fields/adding-and-editing-fields.md).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/it.mp4" %}
Configurare i campi di un tipo di documento
{% endembed %}

[Guarda con i sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/it.html)

Prima di utilizzare una configurazione modificata in produzione, testala con documenti rappresentativi.

## Creare un tipo di documento personalizzato

1. Scorri fino alla sezione **Tipi di documento personalizzati**.
2. Fai clic su **+ Nuovo**.
3. Inserisci un nome chiaro per il nuovo tipo di documento. Il nome può contenere lettere, cifre, spazi, trattini e trattini bassi. DocBits converte gli spazi in trattini bassi e il nome in maiuscolo, e il nome non deve coincidere con un tipo predefinito o personalizzato esistente. Il nome non può essere modificato in seguito.
4. Completa i passaggi di configurazione offerti per la modalità di estrazione prevista, i campi, i gruppi e le eventuali tabelle.
5. Al termine, attiva **Attiva** sulla nuova scheda. **Un nuovo tipo di documento è inattivo per impostazione predefinita** e non elabora alcun documento finché non lo attivi.

L'addestramento del modello e la configurazione dell'estrazione sono separati dal semplice salvataggio di un'impostazione di campo obbligatorio.

## Eliminare un tipo di documento personalizzato

Solo i tipi di documento personalizzati possono essere eliminati. I tipi predefiniti non hanno l'icona del cestino.

1. Sulla scheda del tipo personalizzato, fai clic sull'icona del cestino.
2. Conferma la finestra di dialogo **Siete sicuri? Confermate la vostra selezione!** con **Cancellare**. Nell'interfaccia non è possibile annullare l'operazione.

<figure><img src="../../../../.gitbook/assets/doctypes-delete-dialog-20261207-it.png" alt="La finestra di conferma «Siete sicuri? Confermate la vostra selezione!» con i pulsanti Annulla e Cancellare sopra la pagina Tipi di documento"><figcaption><p>L'eliminazione di un tipo personalizzato richiede una conferma. Annulla lascia il tipo invariato.</p></figcaption></figure>

L'eliminazione rimuove il tipo insieme ai suoi gruppi di campi, campi, regole di convalida dei campi, tabelle e colonne di tabella. Non verifica se esistono documenti di questo tipo e i documenti esistenti non vengono modificati né rimossi. Se vuoi solo interrompere l'elaborazione, disattiva il tipo invece di eliminarlo: la disattivazione mantiene tutta la configurazione (vedi [Attivare o disattivare un tipo di documento](activation.md)).

{% hint style="info" %}
Vedi [Configurare un tipo di documento](../../../setup/document-types/) per la procedura di configurazione dettagliata.
{% endhint %}
