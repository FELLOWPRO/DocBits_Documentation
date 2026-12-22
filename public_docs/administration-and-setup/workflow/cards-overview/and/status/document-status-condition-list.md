# Elenco delle condizioni dello stato del documento

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_in_list_v2-it-it.png" alt="Elenco delle condizioni dello stato del documento, Versione 2" width="634"><figcaption><p>Versione 2</p></figcaption></figure>

**Scopo**

Questa scheda è progettata per controllare le azioni del workflow in base allo stato corrente di un documento, utilizzando una logica condizionale per attivare o limitare determinati processi. Garantisce che i documenti procedano attraverso i workflow solo quando soddisfano criteri di stato predefiniti.

**Componenti della scheda**

1. **Operatore**
   * **Descrizione**: Determina come lo stato del documento verrà valutato rispetto a una condizione specificata.
   * **Opzioni**:
     * **È**: Attiva le azioni associate se lo stato corrente del documento corrisponde a uno degli stati specificati.
     * **Non è**: Attiva le azioni se lo stato del documento non corrisponde a nessuno degli stati specificati.
2. **Stato (Lista)**
   * **Descrizione**: Elenca gli stati specifici con cui verrà confrontato lo stato corrente del documento.
   * **Stati selezionabili**: Errore, Errore di esportazione, Completato, Rifiutato, Pronto per la revisione, Pronto per la convalida, In attesa di approvazione, In attesa della seconda approvazione, Esportato e IMPOSTA VERTICALE RESPINTA. È possibile selezionarne più di uno.

**Funzionalità**

* **Identificazione dello stato**: Identifica automaticamente lo stato corrente di un documento mentre attraversa il workflow del sistema ERP.
* **Valutazione della condizione**: Applica l'operatore scelto (**È** o **Non è**) allo stato del documento confrontandolo con gli stati elencati:
  * Con **È**, verifica se lo stato del documento corrisponde a uno stato qualsiasi nell'elenco.
  * Con **Non è**, verifica se lo stato del documento non compare nell'elenco.
* **Esecuzione dell'azione**: A seconda dell'esito della valutazione della condizione:
  * **True**: Esegue azioni o workflow predefiniti se la condizione è soddisfatta.
  * **False**: Salta o attiva workflow alternativi se la condizione non è soddisfatta.
* **Integrazione nel workflow**: Si integra perfettamente con gli altri componenti del workflow, garantendo che la gestione dei documenti sia coordinata in tutto il sistema.

**Interazioni dell'utente**

* **Configurazione e impostazione**: Gli utenti configurano la scheda selezionando l'operatore e specificando gli stati pertinenti. Questa configurazione può comportare semplici menu a discesa o caselle di controllo per selezionare stati e operatori.
* **Monitoraggio e gestione**: Gli utenti possono tracciare l'attività della scheda tramite una dashboard, che fornisce informazioni sulle condizioni di stato monitorate e sulle azioni intraprese in base a tali condizioni.
* **Gestione degli errori e avvisi**: Supporta la configurazione di avvisi per i fallimenti di processo o le discrepanze negli stati attesi dei documenti, consentendo risposte rapide ai problemi operativi.

#### Conclusione

La scheda di workflow "Document Status Condition" è fondamentale per garantire che i documenti vengano elaborati correttamente in base al loro stato corrente, migliorando il controllo e l'efficienza all'interno del sistema ERP. Documentare chiaramente questa scheda nel manuale del sistema aiuterà gli utenti a implementarla e gestirla efficacemente, sfruttandone la funzionalità per mantenere workflow documentali fluidi e conformi. Questa scheda è particolarmente utile per gestire i cicli di vita dei documenti e garantire che solo i documenti che soddisfano criteri specifici avanzino alle fasi successive dei processi aziendali.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot_in_list -->

### Esempio di elenco di stati

**Configurazione:** Scegli l'operatore che richiede che lo stato corrente sia all'interno della lista. Selezionare `In attesa di approvazione` e `In attesa della seconda approvazione` nell'elenco degli stati.

**Risultato previsto e controesempio:** La condizione è vera per un documento con uno degli stati selezionati. È falso per un documento con stato `Pronto per la convalida`. Con l'operatore che richiede che lo stato sia esterno all'elenco, queste condizioni risultano invertite. Esaminare l'elenco effettivo anziché confrontare un valore di testo libero separato da virgole.

Questa è una configurazione di test illustrativa e il risultato atteso; non è stato eseguito. Utilizza dati e destinatari configurati nella tua organizzazione di test.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/it.mp4" %}

**Video:** Scheda: Stato del documento: uno di un elenco · 0:35 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Stato del documento: uno di un elenco** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/it.mp4#t=0.25)

La scheda Stato del documento in un elenco confronta lo stato del documento con più stati insieme. Scegli È o Non è e poi gli stati. È vale quando il documento ha uno di essi.

**Esempio: due stati, un promemoria** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/it.mp4#t=17.783)

Per esempio, il promemoria parte finché una fattura è Pronto per la convalida o In attesa di approvazione: la scheda Quando per le fatture, poi Stato del documento in questo elenco, poi il promemoria. In qualsiasi altro stato il documento non arriva al promemoria.

</details>

**Guide correlate** · [Cambiare lo stato senza riavviare il Workflow](../../../workflow-learning-path/status-and-reentry.md) · [Quando viene eseguito il mio workflow?](../../../workflow-learning-path/workflow-execution-model.md)
