# Schermo di validazione

[Videoteca](../../../video-library.md) · Utenti · 1:35 · [Capitoli e sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/it.html) · [Trascrizione](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/it.txt)

Confronta il testo OCR con l’originale e individua la regola che ha segnalato il campo.

[La prima fattura in 15 minuti](../../../practice/first-invoice.md) · [Controllo dei campi di intestazione: da dove provengono i dati](header-field-check.md) · [Log di esecuzione delle regole](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Correggere e salvare una fattura come revisora

Confronta la fattura originale con i campi e le tre righe, correggi il numero, salva e ricarica per verificare il valore memorizzato. Il video usa una fattura elettronica sintetica e un normale account di revisione. Salvare questa correzione è distinto dall’addestramento dell’estrazione, dall’approvazione e dall’esportazione.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/it.mp4" %}

[Guarda con i sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/it.html)

## Controllare una fattura e completare la verifica

Segui una fattura dalla dashboard al passaggio successivo: confronta fornitore, date, numero, importi e valuta con l’originale e leggi un avviso relativo a un campo obbligatorio. Seleziona il numero direttamente nel documento, conferma l’associazione e conserva la regola di estrazione con **Salva le regole**. In questo esempio, la fattura verificata viene poi inoltrata per approvazione. Le azioni disponibili dipendono dai tuoi permessi e dal processo aziendale.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/it.mp4" %}

## Aprire e usare la schermata di validazione

Apri un documento dalla dashboard. Nella vista **Convalida del campo**, confronta i campi modificabili con l’originale visualizzato accanto. Il tipo di documento e il layout configurato determinano campi, tabelle e pulsanti disponibili. Sposta il divisore per dare più spazio ai campi o al documento.

Per un documento di più pagine usa i comandi di pagina; usa lo zoom per leggere i caratteri piccoli. Le frecce in basso passano da un documento all’altro e sono distinte dai comandi di pagina.

### Origine del documento

Controlla l’**Origine del documento** prima di date e importi. Determina l’interpretazione dei formati di data e numero; non traduce il documento e non cambia la lingua dell’interfaccia. Scegli l’origine corrispondente al documento e confronta i valori con l’originale.

La modifica dell’origine apre una finestra di conferma. Se prosegui, l’elaborazione del documento riparte. Al termine, controlla i valori estratti nuovamente.

## Correggere un campo e insegnare a DocBits dove leggerlo

Se il numero di fattura non è stato letto correttamente:

1. Seleziona il campo **Numero di fattura**.
2. Fai doppio clic sul numero completo nell’originale oppure seleziona l’area che lo contiene.
3. Controlla il campo proposto e conferma l’associazione con il segno di spunta, se richiesto.
4. Verifica il valore e l’area di origine evidenziata. Ripeti la selezione se il numero è incompleto o associato al campo sbagliato.
5. Salva il documento. Per conservare l’apprendimento di estrazione, usa anche **Salva le regole** e conferma la finestra.

<figure><img src="../../../.gitbook/assets/validation-source-selection-it-2026.png" alt="Il numero selezionato sull’originale e la sua associazione al campo. Conferma l’associazione prima di salvare la regola."><figcaption><p>Il numero selezionato sull’originale e la sua associazione al campo. Conferma l’associazione prima di salvare la regola.</p></figcaption></figure>

{% hint style="info" %}
Digitare un valore sostitutivo corregge questo documento, ma non crea l’associazione all’area di origine necessaria per questo apprendimento. Seleziona il valore sull’originale, conferma l’associazione e salva la regola per riutilizzarla sui documenti che DocBits assegna allo stesso layout. Di solito provengono dallo stesso fornitore. L’apprendimento dall’immagine non è disponibile per i documenti letti direttamente come dati di fattura elettronica.
{% endhint %}

### I pulsanti nella finestra del valore del campo

Selezionando un’area sul documento si apre una piccola finestra con pulsanti rotondi sopra la selezione. Passa il puntatore su un pulsante per leggere che cosa fa: eliminare il valore estratto, svuotarlo o confermare l’associazione. Il tooltip compare dopo un breve ritardo e usa lo stesso testo del nome accessibile del pulsante.

## Salvare, conservare le regole e proseguire

| Azione | Effetto |
| --- | --- |
| **Salva** — dischetto sopra i campi | Memorizza le modifiche al documento corrente. Da sola non lo approva né lo esporta. |
| **Salva le regole** | Conserva le regole di estrazione a partire dal documento e dalle associazioni alle aree di origine. È distinto dal salvataggio dei valori. |
| **Esportazione**, approvazione o altra azione configurata | Invia il documento alla fase successiva configurata dopo i controlli pertinenti. L’azione e lo stato risultante dipendono dal processo e dai permessi. |

Nel video la fattura verificata viene inviata per approvazione. Un pulsante **Esportazione** non garantisce che la fattura sia già arrivata nell’ERP di destinazione. Controlla il nuovo stato nella dashboard ed eventuali errori di elaborazione.

## Campi obbligatori e messaggi di controllo

Un bordo rosso o un’icona di avviso richiama l’attenzione su un campo. Leggi il messaggio informativo: manca un valore obbligatorio, occorre verificare l’estrazione oppure un controllo configurato è fallito? La presenza di un valore non ne dimostra da sola la validità.

Confronta fornitore, numero, date, importi e valuta con l’originale. Per i totali controlla i campi di intestazione interessati e le eventuali righe. Correggi la causa indicata prima di proseguire.

Alcuni messaggi provengono da una regola con la gravità **Avvertimento**. Non scompaiono da soli: seleziona **Riconoscere** sotto il campo per confermare il valore; il messaggio viene sostituito dalla nota **Ricevuto. La modifica del valore richiede nuovamente l'operazione.** Se in seguito modifichi il valore, l’avviso ritorna e occorre riconoscerlo di nuovo. Un campo che mostra un errore bloccante va invece corretto: per esso non esiste alcun pulsante.

Se solo gli avvisi impediscono un salvataggio o un’esportazione, la schermata mostra il testo di avviso del campo in un riquadro color ambra con il pulsante **Riconoscere** e scorre fino a quel campo. Lo stesso pulsante conferma in una sola volta tutti i campi con avvisi, come il link sotto un campo. Un errore reale produce comunque il messaggio rosso **Uno o più campi devono essere convalidati.**

I controlli dipendono dal tipo di documento e dalla configurazione dell’organizzazione; vedi [Controlli automatici](automatic-checks-on-the-validation-screen.md).

## Usare l’assistente

Il pulsante **Assistente** sopra i campi mostra i problemi di validazione aperti. Aprilo e usa **Vai al campo** per controllare il campo interessato. Domande e suggerimenti IA dipendono dall’attivazione per l’organizzazione e dai tuoi permessi. Se non sono disponibili, leggi il messaggio nel pannello. I suggerimenti modificano il modulo: controllali e salva il documento per conservare le modifiche.

## Selezionare i dati anagrafici

I campi con una ricerca configurata possono consultare fornitori, ordini d’acquisto o altri dati anagrafici. Apri la ricerca del campo, filtra i risultati e seleziona il record corretto. La selezione può compilare più campi collegati: controllali a loro volta. I valori provengono dall’anagrafica e possono differire dal testo stampato. Vedi [Dati fuzzy](fuzzy-data.md).

### Campi di sola lettura

Un campo di sola lettura non offre il controllo di ricerca. La sola lettura può derivare da un documento bloccato, dai permessi sui campi o dalla configurazione del campo stesso. Un campo di questo tipo conserva il valore scritto da una regola o dal layout; controlla quel valore invece di cercarlo di nuovo.

## Righe della fattura nella schermata di validazione: verificare la tabella estratta <a id="review-line-items"></a>

La tabella nella schermata di validazione mostra le righe della fattura che DocBits ha letto dal documento. Confronta righe, descrizioni, quantità, prezzi e importi con l’originale.

<figure><img src="../../../.gitbook/assets/ai-table-overview-it.png" alt="Area della tabella con le schede AI Tabella estratta e Tabella estratta e quattro righe"><figcaption><p>L’area della tabella: in alto le schede, sotto le intestazioni di colonna e una riga per ogni posizione.</p></figcaption></figure>

### Schede sopra la tabella

* **AI Tabella estratta:** la tabella letta dall’IA. Si apre per prima quando il documento ha una tabella IA. Se la scheda è disattivata e mostra il tooltip *Tabella AI disattivata: È in uso una tabella addestrata su misura.*, questo documento non ha una tabella IA: o le regole salvate hanno prodotto la tabella, o l’IA non ne ha restituita nessuna.
* **Tabella estratta:** la tabella classica ottenuta dalle regole di tabella addestrate.
* **Numero d’ordine:** le righe di un ordine d’acquisto, se il layout include la tabella degli ordini.

Le schede visibili dipendono dai metodi di estrazione attivati e dal layout. Una scheda vuota o assente non basta a spiegare un problema di estrazione; vedi [Quale percorso di estrazione è stato usato?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).

### Correggere la tabella con la barra degli strumenti

Fai clic su una cella per modificarne il valore. Nella tabella IA, la **x** all’inizio di una riga rimuove la riga. Le icone della tabella si trovano nella barra in fondo alla schermata; passa il mouse su un’icona per leggerne il nome.

| Icona (tooltip) | Uso | Disponibile |
| --- | --- | --- |
| **Vai alla vista di estrazione della tabella** | Aprire l’addestramento delle tabelle per questo documento. | Sempre |
| **Aggiungere colonne mappate vuote** | Aggiungere colonne configurate che l’IA non ha compilato, per digitare i valori. | Tabella IA |
| **Mostra le colonne non mappate** / **Nascondere le colonne non mappate** | Mostrare o nascondere le colonne non associate a una colonna configurata. | Qualsiasi tabella |
| **Estrazione della tabella dei blocchi per questo fornitore** | Disattivare l’estrazione delle tabelle per il layout di questo documento. Svuota anche la sua tabella. | Sempre |
| **Cancellare la tabella** | Svuotare la tabella nell’editor. | Tabella IA |
| **Aggiungere una nuova colonna alla tabella** | Aggiungere una colonna personalizzata. | Tabella IA, solo amministratori |
| **Aggiungere una nuova riga di tabella** | Aggiungere una riga vuota. | Tabella IA |
| **Ignorare la convalida della tabella** | Ignorare i controlli della tabella per questo documento. | Sempre |
| **Ripristino della colonna della tabella** | Ripristinare le colonne eliminate. | Tabella IA |

Se l’estrazione delle tabelle è disattivata per il layout, la barra mostra *L'estrazione della tabella è disabilitata* e l’icona **Sbloccare il fornitore** al posto di queste icone.

Queste modifiche riguardano il documento corrente; salvalo per conservarle. L’addestramento riutilizzabile delle tabelle, i tag IA e l’addestramento dei campi di intestazione sono operazioni distinte. Vedi [Colonne e correzioni](../ai-table/columns-and-corrections.md), [Tag delle tabelle IA](../ai-table/ai-table-tags.md) e [Addestramento delle tabelle](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md). Per far rileggere la tabella all’IA, vedi [Estrarre di nuovo la tabella AI](../ai-table/README.md#re-extract-the-ai-table).

### Simboli nella tabella

* **Punto esclamativo rosso in una cella o all’inizio di una riga:** un valore o la riga non supera un controllo. Passa il mouse sopra per leggere il messaggio.
* **Segno di spunta verde o triangolo di avviso in una cella:** la ricerca ha trovato oppure no un record corrispondente nei dati anagrafici.
* **Piccolo simbolo accanto al nome di una colonna nella tabella IA:** indica come l’IA ha associato la colonna. Lo vedi solo se hai accesso alle analisi.
* **Addestramento applicato** o **Nessun addestramento applicato** sotto la tabella IA: indica se l’ultima esecuzione ha usato un addestramento salvato.

### Che cosa blocca l’approvazione

La tabella trattiene il documento in questi casi:

* Una colonna obbligatoria è vuota in una riga oppure una cella che richiede conferma non è stata confermata.
* Una data, un numero o un importo non può essere interpretato come tale.
* Il totale di riga non corrisponde a quantità, prezzo unitario, costi e sconto.
* Una colonna compilata non è associata mentre le colonne non associate sono visibili. Associa la colonna o nascondi le colonne non associate.

Se la somma dei totali di riga differisce dall’importo netto dell’intestazione, un avviso può trattenere il documento finché non selezioni **Riconoscere**.

**Ignorare la convalida della tabella** consente a questo solo documento di passare senza i controlli della tabella. Un amministratore può fare lo stesso per un intero tipo di documento con **Saltare la convalida della tabella** nelle impostazioni del tipo di documento. I messaggi possono comunque comparire nelle righe e i controlli dell’intestazione restano attivi. Per i messaggi e la loro soluzione vedi [Risoluzione dei problemi di estrazione delle tabelle](../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md).

Prima di applicare una nuova estrazione IA, leggi la conferma: gli abbinamenti esistenti agli ordini d’acquisto possono essere rimossi e vanno ricreati.

## Visualizzazione e collaborazione

Passa il puntatore su un’icona per leggerne il nome. Alcuni strumenti dipendono dai moduli, dal tipo di documento o dai permessi.

| Strumento | Uso |
| --- | --- |
| **Vetro d'ingrandimento** e zoom | Leggere i piccoli dettagli dell’originale. |
| **Aprire l'immagine in una nuova finestra** | Visualizzare la stessa immagine in una finestra separata, per esempio su un altro monitor. L’interfaccia la indica come funzione per Chrome. |
| **Scorciatoie da tastiera** | Aprire la guida; vedi [Scorciatoie da tastiera](keyboard-shortcuts.md). |
| **Compiti** | Creare e seguire incarichi interni assegnati a persone o gruppi. |
| **Flusso di attività** | Consultare le attività registrate sul documento. |
| **Storia dell'approvazione** | Consultare approvazioni e rifiuti se la funzione è attiva. |
| **Modalità di annotazione** | Aggiungere note sul documento se le annotazioni sono attive. |
| **Merge / add pages** | Unire documenti o aggiungere pagine mancanti tramite la finestra disponibile. Controllare le pagine selezionate prima di confermare. |
| **Vista OCR** | Consultare il testo già riconosciuto. L’apertura non avvia una nuova estrazione OCR. Non è disponibile per alcuni documenti elettronici. |
| **Creare un ticket** | Preparare una richiesta di assistenza con il contesto del documento e la descrizione del problema. Le attività interne sono gestite separatamente. |
| **Registri degli script** | Consultare i messaggi degli script del documento se il modulo è attivo. È una vista dei log, non un editor di script. |

## Altre opzioni e impostazioni amministrative

Per le fatture, **Altre opzioni → Flusso di documenti** apre il percorso di elaborazione. Secondo accesso e configurazione, il menu può anche offrire la divisione dei documenti, l’accesso al modello di layout e le impostazioni di estrazione per il layout di questo documento.

**Utilizzare il testo elettronico, se disponibile**, **Utilizzare l'estrazione strutturata (IA)** e **Modello AI** sono impostazioni di estrazione per il layout che DocBits ha riconosciuto in questo documento, non normali correzioni dei campi. Solo gli amministratori autorizzati possono modificarle. Segui la conferma di riavvio quando è necessaria una nuova elaborazione. Un modello di layout configura il modulo di validazione; non modifica l’aspetto stampato della fattura. Vedi [Modello IA per fornitore](supplier-specific-ai-model-for-field-and-table-extraction.md).

## Se non puoi modificare o proseguire

Leggi il motivo visualizzato: il documento può essere bloccato, in sola lettura, in un altro stato o limitato dal tuo ruolo. Risolvi i messaggi di controllo e chiedi alla persona responsabile o all’amministratore per accesso e configurazione. Se l’errore rimane, consulta la [Risoluzione dei problemi](troubleshooting/README.md) oppure prepara un ticket con il documento e il messaggio esatto.

Per l’organizzazione delle pagine, vedi [Dividere un PDF e organizzare le pagine](../dashboard/manual-pdf-splitting.md).
