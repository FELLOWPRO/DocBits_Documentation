# Assegna documento all'utente

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_user_assign_v1-it-it.png" alt="Assegna documento all&#x27;utente, Versione 1" width="634"><figcaption><p>Versione 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_user_assign_v2-it-it.png" alt="Assegna documento all&#x27;utente, Versione 2" width="634"><figcaption><p>Versione 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_user_assign_v3-it-it.png" alt="Assegna documento all&#x27;utente, Versione 3" width="634"><figcaption><p>Versione 3</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/it.mp4" %}

**Video:** Scheda: Assegna il documento a un utente · 0:53 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Assegna il documento a un utente** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/it.mp4#t=0.25)

La scheda Assegna il documento all'utente dà il documento a un utente: scegli l'utente. La versione tre, scelta con l'etichetta della versione, aggiunge una seconda impostazione: se una tabella delle decisioni può scegliere l'utente al suo posto.

**Albero decisionale: prima l'utente della tabella** · [0:21](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/it.mp4#t=21.75)

Con l'albero decisionale attivo, la scheda prende il primo utente restituito da una scheda tabella delle decisioni precedente nel Workflow. Se la tabella non ha restituito alcun utente, l'utente sulla scheda riceve il documento. La versione due assegna sempre l'utente sulla scheda.

**Esempio: approvatore dalla tabella, riserva sulla scheda** · [0:39](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/it.mp4#t=39.383)

Per esempio, una tabella delle decisioni restituisce l'approvatore per l'importo della fattura, e la scheda di assegnazione lo usa. Se la tabella non trova nessuno, Alex Example riceve la fattura.

</details>

## **Scopo:**

La scheda di workflow **"Assign Document to User"** consente agli utenti di assegnare un documento a un utente specifico, garantendo una gestione fluida del workflow instradando i documenti alla persona appropriata. La Versione 3 aggiunge la possibilità di utilizzare una decision tree per determinare dinamicamente l'assegnazione dell'utente in base alle condizioni disponibili.

## **Componenti della scheda:**

1. **Utente**
   * **Descrizione:** Specifica l'utente a cui verrà assegnato il documento.
   * **Dettaglio:** Viene fornito un menu a discesa con tutti gli utenti disponibili per la selezione. All'utente selezionato verrà assegnato il documento per l'ulteriore azione.

## **Componenti aggiuntivi nella Versione 3:**

1. **Utilizza albero decisionale**
   * **Descrizione:** Se abilitata, la scheda utilizza una decision tree per determinare dinamicamente l'assegnazione dell'utente.
   * **Opzioni:**
     * **True:** Utilizza la decision tree per l'assegnazione dinamica dell'utente.
     * **False:** Assegna il documento all'utente selezionato senza utilizzare la decision tree.

## **Funzionalità:**

* **Valutazione della condizione:**\
  La scheda esegue la sua azione solo se sia la sezione **"Quando"** che la sezione **"E"** risultano vere.
* **Assegnazione del documento:**\
  La scheda assegna il documento all'utente selezionato, garantendo che l'attività venga instradata alla persona appropriata per l'azione. Ciò favorisce la responsabilità e una gestione documentale efficace.
* **Albero decisionale (Versione 3):**\
  Se la decision tree è abilitata, la scheda valuta le condizioni definite all'interno dell'albero per selezionare dinamicamente l'utente per l'assegnazione del documento.

## **Configurazione e impostazione:**

* **Seleziona l'utente:**\
  Scegli l'**utente** dal menu a discesa a cui verrà assegnato il documento.
* **Utilizza albero decisionale (Versione 3):**\
  Abilita o disabilita l'utilizzo della decision tree per selezionare dinamicamente l'utente.

## **Conclusione:**

La scheda di workflow **"Assign Document to User"** facilita un instradamento efficiente dei documenti assegnandoli all'utente selezionato, con la flessibilità aggiuntiva nella Versione 3 di determinare dinamicamente l'utente tramite una decision tree. Ciò garantisce un processo di workflow più adattivo ed efficiente.

<!-- workflow-card-practical-example-20261021 -->

## Esempio pratico

**Quando utilizzarlo:** Invia le fatture che necessitano di revisione manuale a una persona responsabile.

**Configurazione:** Seleziona l'utente configurato `Demo Reviewer A`.

**Risultato atteso e controesempio:** Il documento viene assegnato a quell'utente. Confermare l'assegnazione del documento risultante; questa scheda non crea di per sé un'attività di revisione separata.

Questa è una configurazione illustrativa e il risultato atteso. Utilizza campi, utenti e gruppi configurati nella tua organizzazione di test; non si afferma che questo esempio sia stato eseguito.

**Guide correlate** · [P1: distinguere assegnazione, attività e approvazione sequenziale](../../../workflow-learning-path/assignment-task-sequential.md) · [Registri dei flussi di lavoro](../../../workflow-logs.md)
