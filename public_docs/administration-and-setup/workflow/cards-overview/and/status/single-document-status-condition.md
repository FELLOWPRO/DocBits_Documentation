# Condizione di stato del singolo documento

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_v2-it-it.png" alt="Condizione di stato del singolo documento, Versione 2" width="634"><figcaption><p>Versione 2</p></figcaption></figure>

**Scopo**

Questa scheda di workflow è concepita per gestire le operazioni sui documenti in base a un singolo stato del documento specificato. Semplificando la condizione a un solo stato, la scheda si concentra su trigger di workflow molto specifici, rendendola ideale per attività mirate di elaborazione dei documenti all'interno di un sistema ERP.

**Componenti della scheda**

1. **Operatore**
   * **Descrizione**: Specifica il metodo per valutare lo stato del documento rispetto alla condizione selezionata.
   * **Opzioni**:
     * **È**: Attiva l'operazione se lo stato corrente del documento corrisponde allo stato selezionato.
     * **Non è**: Attiva l'operazione se lo stato corrente del documento non corrisponde allo stato selezionato.
2. **Stato**
   * **Descrizione**: Consente la selezione di un singolo stato del documento per impostare la condizione.
   * **Stati selezionabili**: Errore, Errore di esportazione, Completato, Rifiutato, Pronto per la revisione, Pronto per la convalida, In attesa di approvazione, In attesa della seconda approvazione, Esportato e IMPOSTA VERTICALE RESPINTA.
   * **Dettaglio**: Gli utenti scelgono uno stato da un menu a discesa o da un set di pulsanti di opzione. Questo stato funge quindi da criterio per l'operazione della scheda.

**Funzionalità**

* **Identificazione dello stato del documento**: Identifica lo stato corrente di un documento mentre viene elaborato attraverso il sistema ERP.
* **Valutazione della condizione**:
  * In base all'operatore selezionato (**È** o **Non è**), la scheda verifica se lo stato corrente del documento è allineato al criterio di stato scelto.
* **Esecuzione dell'azione**:
  * **Condizione vera**: Se lo stato corrisponde (o non corrisponde, a seconda dell'operatore), viene avviata l'azione corrispondente. Potrebbe trattarsi di instradamento per ulteriore elaborazione, generazione di notifiche o altri workflow predefiniti.
  * **Condizione falsa**: Se la condizione non è soddisfatta, non viene intrapresa alcuna azione, oppure viene attivato un percorso alternativo.
* **Integrazione con altri workflow**: Anche se è progettata per la valutazione di un singolo stato, questa scheda può essere integrata efficacemente in sequenze di workflow più ampie per garantire una gestione precisa dei documenti.

**Interazioni dell'utente**

* **Configurazione e impostazione**: Gli utenti configurano la scheda selezionando un operatore e poi scegliendo uno stato tra le opzioni disponibili. Questo processo di selezione è semplice e progettato per prevenire confusione.
* **Monitoraggio e reporting**: Consente il monitoraggio tramite report o dashboard generati dal sistema che tracciano l'elaborazione dei documenti in base al loro stato, aiutando a supervisionare l'efficacia dei workflow implementati.
* **Gestione degli errori e notifiche**: Configurabile per avvisare gli utenti di eventuali anomalie di elaborazione o per segnalare i documenti che non soddisfano le condizioni impostate, garantendo attenzione e risoluzione tempestive.

#### Conclusione

La scheda di workflow "Single Document Status Condition" semplifica la gestione dei documenti concentrandosi su singole condizioni di stato. Questa specifica è utile nei casi in cui è necessario un controllo preciso sui flussi documentali, specialmente in ambienti con criteri di elaborazione rigorosi. Documentare chiaramente questa versione della scheda garantirà che gli utenti ne comprendano appieno l'applicazione e possano integrarla efficacemente nelle operazioni quotidiane, migliorando sia la conformità che l'efficienza nell'elaborazione dei documenti.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot -->

### Esempio di stato singolo

**Configurazione:** Scegli l'operatore **È** e lo stato `In attesa di approvazione`. Aggiungi una successiva azione di revisione appropriata per quello stato.

**Risultato atteso e controesempio:** La condizione è vera per un documento attualmente `In attesa di approvazione`; è falso per un documento con stato `Pronto per la convalida`. Utilizza lo stato effettivo selezionato dalla tua versione. La modifica di uno stato non comporta di per sé l'esportazione del documento.

Questa è una configurazione di test illustrativa e il risultato atteso; non è stato eseguito. Utilizza dati e destinatari configurati nella tua organizzazione di test.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/it.mp4" %}

**Video:** Scheda: Stato del documento è / non è · 0:35 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Stato del documento è / non è** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/it.mp4#t=0.25)

La scheda Stato del documento controlla lo stato del documento quando il Workflow viene eseguito. Scegli È o Non è e poi uno stato, per esempio Pronto per la convalida. Non è corrisponde a ogni altro stato.

**Esempio: assegnare solo se pronto per la convalida** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/it.mp4#t=17.083)

Per esempio, le fatture vengono assegnate solo finché sono pronte per la convalida: la scheda Quando per le fatture, poi Stato del documento è Pronto per la convalida, poi la scheda di assegnazione. In qualsiasi altro stato il documento non arriva all'assegnazione.

</details>

**Guide correlate** · [Cambiare lo stato senza riavviare il Workflow](../../../workflow-learning-path/status-and-reentry.md) · [Quando viene eseguito il mio workflow?](../../../workflow-learning-path/workflow-execution-model.md)
