# Assegna in sequenza a utente/gruppo

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_assign_doc_decision_table_sequential_v2-it-it.png" alt="Assegna in sequenza a utente/gruppo, Versione 2" width="634"><figcaption><p>Versione 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_assign_doc_decision_table_sequential_no_variables_v2-it-it.png" alt="Assegnare il documento in modo sequenziale all&#x27;utente/gruppo in base alla tabella delle decisioni. — Versione 2" width="634"><figcaption><p>Assegnare il documento in modo sequenziale all'utente/gruppo in base alla tabella delle decisioni. — Versione 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-sequential-dt/v1/it.mp4" %}

**Video:** Scheda: Assegna in sequenza in base a una tabella decisionale · 0:44 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-sequential-dt/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Assegna in sequenza in base a una tabella decisionale** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-sequential-dt/v1/it.mp4#t=0.25)

La scheda Assegna in sequenza in base a una tabella decisionale dà il documento, uno dopo l'altro, agli utenti e ai gruppi restituiti da una tabella decisionale. La scheda non ha impostazioni: tutto viene dalla tabella.

**Che cosa serve alla scheda** · [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-sequential-dt/v1/it.mp4#t=14.85)

Le serve prima una scheda tabella decisionale che salvi i dati restituiti. Prende tutti gli utenti e i gruppi restituiti dalla tabella, e la priorità più bassa riceve il documento per prima. Le righe senza priorità contano come priorità uno. Se la tabella non ha restituito nessuno, la scheda prende la sua uscita di errore.

**Esempio: due approvatori a turno** · [0:32](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-sequential-dt/v1/it.mp4#t=32.65)

Per esempio, la tabella Example approvers restituisce due approvatori con priorità uno e due. La fattura va al primo e, dopo la sua approvazione, al secondo.

</details>

## **Scopo**

La scheda di workflow "**Assegnare il documento in sequenza all'utente/gruppo in base alla tabella decisionale**" assegna dinamicamente i documenti a un utente o a un gruppo, a seconda della valutazione della decision table. Ciò garantisce che i documenti vengano instradati in modo appropriato in base a regole predefinite.

## **Componenti della scheda**

La scheda esiste in due varianti. **Assign the document sequentially to User / Group based on decision table.** non ha impostazioni; l'ordine deriva solo dalla tabella, come descrive il transcript del video sopra. **Assign the document sequentially to <Assignee Type> based on decision table, with priority of <Value>.** aggiunge il campo seguente.

1. **Priority (Value)**
   * **Descrizione**: Specifica il livello di priorità per le assegnazioni, dove i numeri più bassi rappresentano una priorità più alta.
   * **Dettaglio**: Un campo di input numerico in cui è possibile impostare il valore di priorità per controllare la sequenza di assegnazione.

## **Funzionalità**

* **Valutazione della decision table**:\
  La decision table valuta condizioni predefinite per decidere se il documento viene assegnato a un utente o a un gruppo.
* **Assegnazione del documento**:
  * Se la decision table restituisce un utente, il documento viene assegnato direttamente a tale utente.
  * Se la decision table restituisce un gruppo, il documento viene assegnato al gruppo in modo sequenziale, rispettando il valore di priorità specificato.

## **Configurazione e impostazione**

1. Aggiungi la scheda **Assign the Document Sequentially** al tuo workflow.
2. Configura il campo **Priority (Value)**:
   * Inserisci un valore numerico per impostare la priorità di assegnazione.
3. Salva e attiva il workflow per applicare la configurazione.

## **Conclusione**

La scheda di workflow "**Assegnare il documento in sequenza all'utente/gruppo in base alla tabella decisionale**" garantisce un instradamento dei documenti efficiente e dinamico. Sfruttando la logica della decision table e i valori di priorità, la scheda facilita un'assegnazione accurata a un utente o a un gruppo, semplificando i workflow documentali.

<!-- workflow-card-practical-example-20261021 -->

## Esempio pratico

**Quando utilizzarlo:** Utilizzare una tabella decisionale per selezionare un assegnatario del documento con priorità.

**Configurazione:** Configura una regola della tabella decisionale demo corrispondente che restituisce l'utente o il gruppo desiderato, quindi seleziona quella tabella sulla scheda.

**Risultato atteso e controesempio:** L'assegnatario restituito viene utilizzato per l'assegnazione sequenziale dei documenti. In assenza di una restituzione corrispondente, non presupporre un assegnatario predefinito; controllare il risultato e il comportamento di fallback configurato di questa versione.

Questa è una configurazione illustrativa e il risultato atteso. Utilizza campi, utenti e gruppi configurati nella tua organizzazione di test; non si afferma che questo esempio sia stato eseguito.

**Guide correlate** · [P1: distinguere assegnazione, attività e approvazione sequenziale](../../../workflow-learning-path/assignment-task-sequential.md) · [Registri dei flussi di lavoro](../../../workflow-logs.md)
