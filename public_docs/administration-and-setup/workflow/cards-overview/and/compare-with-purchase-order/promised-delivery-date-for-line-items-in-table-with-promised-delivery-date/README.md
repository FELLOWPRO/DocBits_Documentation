# Data di consegna promessa per le righe del documento nella tabella con data di consegna promessa

<figure><img src="../../../../../../.gitbook/assets/workflow_card_condition_promised_delivery_date_to_current_v2-it-it.png" alt="Data di consegna promessa per le righe del documento nella tabella con data di consegna promessa, Versione 2" width="634"><figcaption><p>Versione 2</p></figcaption></figure>

Il modo in cui viene calcolata la finestra di tolleranza, con esempi come "oggi o domani", è spiegato in [Date Tolerances](../../../date-tolerances.md).

## Scopo:

Questa scheda di workflow è progettata per validare la **data di consegna promessa delle righe articolo** rispetto alla **data di consegna promessa sull'ordine d'acquisto**, utilizzando operatori di confronto e regole di tolleranza configurabili. Consente ai workflow di rilevare automaticamente date di consegna conformi, anticipate o in ritardo e di reagire di conseguenza.

## Componenti della scheda:

1. **Operatore**
   * **Descrizione:**\
     Definisce come la data di consegna promessa della riga articolo viene confrontata con la data di consegna promessa dell'ordine d'acquisto.
   * **Opzioni:**
     * **Uguale (=):** La data della riga articolo deve rientrare nella finestra di tolleranza.
     * **Diverso (≠):** La data della riga articolo deve ricadere al di fuori della finestra di tolleranza.
     * **Maggiore di (>):** La data della riga articolo deve essere successiva alla finestra di tolleranza.
     * **Maggiore o uguale (≥):** La data della riga articolo deve essere all'inizio della finestra di tolleranza o successiva.
     * **Minore di (<):** La data della riga articolo deve essere precedente alla finestra di tolleranza.
     * **Minore o uguale (≤):** La data della riga articolo deve essere alla fine della finestra di tolleranza o precedente.<br>
2. **Giorni di tolleranza**
   * **Descrizione:**\
     Specifica il numero di giorni utilizzati per calcolare la finestra di tolleranza accettabile attorno alla data di consegna promessa dell'ordine d'acquisto.
   * **Dettaglio:**\
     Questo valore è un intero e definisce quanti giorni prima e dopo la data dell'ordine d'acquisto vengono considerati durante la validazione.<br>
3. **Giorni di tolleranza consentiti**
   * **Descrizione:**\
     Definisce quali giorni della settimana vengono conteggiati nel calcolo dei giorni di tolleranza.
   * **Dettaglio:**\
     Gli utenti possono selezionare giorni della settimana specifici (ad esempio, da lunedì a venerdì). Solo i giorni selezionati vengono inclusi nel calcolo della finestra di tolleranza.

### Funzionalità:

* **Valutazione della condizione:** Il sistema calcola una finestra di tolleranza attorno alla data di consegna promessa dell'ordine d'acquisto in base ai **Giorni di tolleranza** e agli **Giorni di tolleranza consentiti** configurati.\
  La data di consegna promessa di ciascuna riga articolo viene quindi confrontata con questa finestra utilizzando l'operatore selezionato.
* Esecuzione dell'azione:
  * **Condizione vera:** Se la differenza tra le date di consegna rientra nell'intervallo di tolleranza e soddisfa la condizione impostata dall'operatore, il workflow prosegue.
  * **Condizione falsa:** Se la condizione non è soddisfatta, il workflow non continuerà.

### Configurazione e impostazione:

* Seleziona l'operatore di confronto appropriato.
* Inserisci il numero di giorni di tolleranza.
* Scegli quali giorni della settimana devono essere conteggiati come giorni di tolleranza.

### Conclusione:

La scheda di workflow **Confrontare con Ordine di acquisto: data di consegna promessa per le voci** offre un modo flessibile per applicare le regole sulle date di consegna. Combinando gli operatori con una gestione della tolleranza basata sui giorni della settimana, consente una validazione precisa degli impegni di consegna riducendo al contempo i controlli manuali e le eccezioni.
