# Approvare o rifiutare una fattura

[Verificare una fattura in 5 minuti](../../practice/invoice-check.md) · [Diagnosi per sintomo](../../practice/diagnosis.md) · [Stato dei documenti](dashboard/document-status.md)

## Ciò che segue una decisione di approvazione aziendale

<figure><img src="../../.gitbook/assets/process-approval-it-20261028.png" alt="Approvare o rifiutare la fattura: Distinguere verifica, decisione e trasmissione successiva."><figcaption><p>Distinguere verifica, decisione e trasmissione successiva. Il diagramma è schematico; le impostazioni attive della tua organizzazione determinano il comportamento effettivo.</p></figcaption></figure>

La validazione tecnica verifica i dati del documento; l'approvazione registra la decisione commerciale di un revisore autorizzato. Anche una fattura tecnicamente valida può comunque richiedere una o più approvazioni.

1. **Verifica responsabilità:** Apri la fattura assegnata e verifica su quale livello di approvazione puoi decidere.
2. **Esamina la fattura:** confronta i valori dell'intestazione, delle voci e delle imposte con il documento originale e i requisiti della tua azienda.
3. **Decisione sul documento:** Approvare una fattura corretta o rifiutarla con una motivazione specifica. Attendi la risposta e poi controlla la cronologia delle approvazioni.
4. **Identificare il passaggio successivo:** Se sono configurate fasi di approvazione aggiuntive, la fattura attende le loro decisioni. Dopo il rifiuto, il chiarimento, la correzione e l'eventuale reinvio, seguire il processo configurato. Il processo di esportazione separato determina se i dati hanno raggiunto il sistema di destinazione.

### Tre affermazioni che non significano la stessa cosa

| dichiarazione | Ciò che non dimostra automaticamente |
| --- | --- |
| **I dati sono validati.** | Che un revisore aziendale autorizzato lo abbia approvato. |
| **Un revisore ha approvato.** | Che tutte le fasi di approvazione richieste sono state completate. |
| **Le approvazioni sono state completate.** | Che la fattura è già stata esportata o registrata in ERP. |

Utilizza [Attività di documento](tasks.md) per elaborare il lavoro assegnato e [Stato del documento](dashboard/document-status.md) per classificare lo stato attuale.

Il video mostra l’approvazione dal punto di vista di una verificatrice.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-customer/v1/it.mp4" %}
Approvare o rifiutare una fattura
{% endembed %}

[Guarda il video con i sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-customer/v1/it.html)

Viene mostrata l'applicazione reale; la formulazione delle opzioni può dipendere dalla versione distribuita.

Usa l’approvazione per registrare la tua decisione dopo aver verificato il contenuto di una fattura già validata. Hai bisogno dell'accesso al documento e dell'autorizzazione per la sua attuale fase di approvazione. Il video utilizza un normale account di verifica.

## Rivedi e decidi

1. Apri la fattura a te assegnata e controlla l'attuale fase di approvazione.
2. Confronta il numero di fattura, il fornitore, le date e il totale con l'originale. Controlla anche le righe della fattura e l’imposta. La convalida tecnica non sostituisce la tua valutazione del contenuto.
3. Registra una nota di revisione chiara. Approva una fattura corretta o rifiutala con un motivo specifico quando necessita di chiarimenti. Attendi il completamento dell'operazione.
4. Riapri il documento e ispeziona la sua cronologia di approvazione. Controlla che il verificatore, l’ora, la decisione e la nota completa siano stati salvati correttamente.

<figure><img src="../../.gitbook/assets/customer-check-it-1c5362ed2b6b.png" alt="Modulo fattura compilato rispetto all&#x27;originale."><figcaption><p>Modulo fattura compilato rispetto all&#x27;originale.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/customer-rejected-it-1c5362ed2b6b.png" alt="Rifiuto salvato con la relativa motivazione."><figcaption><p>Rifiuto salvato con la relativa motivazione.</p></figcaption></figure>

### Scaricare il file originale

Il link **DOWNLOAD** in maiuscolo a destra nell'intestazione del pannello del documento salva il file importato sul computer. Sugli schermi piccoli il link è nascosto e la barra di stato è il modo per scaricare. Nella barra di stato in basso, l'icona di download accanto al nome del file fa lo stesso.

Il file salvato mantiene il nome e il formato che aveva all'arrivo. Una fattura XML resta un file XML, un PDF resta un PDF. Scarica il file quando l'anteprima non basta, per esempio per leggere la struttura originale della fattura elettronica, le righe delle imposte non elaborate o un valore che l'anteprima mostra in modo diverso.

Un download non modifica né il documento né la sua fase di approvazione.

## Controlla la fase successiva

Quando è configurata una seconda approvazione, la tua prima approvazione lascia la fattura in attesa di un altro verificatore autorizzato. Non è ancora completamente approvata. Un rifiuto necessita di chiarimenti sul contenuto; la correzione e la nuova presentazione seguono il processo configurato.

Una voce nella cronologia di approvazione non dimostra che i dati abbiano raggiunto un sistema ERP. In questo esempio isolato, il canale di recupero non ha una destinazione ERP esterna. Lo stato tecnico `pending_data_fetch`, quando visualizzato, significa che il documento è in attesa del recupero dei dati.

## Pagine correlate

- [Schermata di convalida](validation-screen/README.md)
- [Attività sui documenti](tasks.md)
