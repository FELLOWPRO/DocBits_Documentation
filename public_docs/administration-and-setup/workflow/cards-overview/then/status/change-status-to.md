# Cambiare lo stato in

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v1.png" alt="Workflow card Status: Change Status to Status, version 1" width="634"><figcaption><p>Versione 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v2.png" alt="Workflow card Status: Change Status to Status, version 2" width="634"><figcaption><p>Versione 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v3.png" alt="Workflow card Status: Change Status to Status, trigger Workflows, version 3" width="634"><figcaption><p>Versione 3</p></figcaption></figure>

## Scopo

La scheda **Change Status to** imposta il documento su un nuovo stato, ad esempio per inviarlo all'approvazione o per contrassegnarlo come rifiutato. La trovi nel workflow designer in **Then → Status**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4" %}

**Video:** Scheda Change status e prevenzione dei loop · 0:44 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4#t=0.25)

La scheda Change status imposta il documento su un nuovo stato, ad esempio Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4#t=10.116)

Trigger workflows decide cosa succede dopo. Se è attivo e il nuovo stato è uno di quelli che avviano workflow, come Ready for validation, i workflow vengono eseguiti di nuovo per questo documento.

**Off: nessun loop** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4#t=23.05)

Se un workflow imposta uno stato che avvia di nuovo lo stesso workflow, può andare in loop. Disattiva Trigger Workflows quando il cambio di stato non deve avviare alcun workflow.

**Esempio: rifiuto, nessun nuovo avvio** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4#t=35.416)

Ad esempio: un controllo fallisce, questa scheda imposta lo stato su Rejected con Trigger Workflows disattivato, così nulla viene riavviato.

</details>

## Impostazioni

### Status

Lo stato che il documento riceve. Puoi scegliere:

| Status | Significato |
| --- | --- |
| **Error** | Il documento viene contrassegnato come in errore. |
| **Rejected** | Il documento viene rifiutato. |
| **Ready for validation** | Il documento attende che un utente lo controlli in validazione. |
| **Pending Approval** | Il documento attende l'approvazione. |
| **Pending second approval** | Il documento attende la seconda approvazione. |
| **Archived** | Il documento viene spostato nell'archivio. Quando viene ripristinato, riottiene lo stato precedente. |
| **Finished** | L'elaborazione del documento è completa. |
| **Exported** | Il documento è stato esportato ma resta aperto, ad esempio per poter essere ancora rinviato all'approvazione. |

Impostare uno stato non esegue il passaggio che vi sta dietro. Ad esempio, **Pending second approval** non significa che qualcuno abbia dato la prima approvazione.

### Trigger Workflows (solo versione 3)

Decide se il cambio di stato può avviare workflow.

* **false:** questo cambio di stato non avvia alcun workflow. Usalo a meno che non debba essere un altro workflow a continuare con il documento nel suo nuovo stato.
* **true:** DocBits avvia i workflow le cui condizioni corrispondono al documento nel suo nuovo stato. Vengono avviati dopo che il workflow corrente è terminato. La scheda non li attende e non mostra se hanno avuto successo; vedi i log dei workflow.

Scegli sempre un valore. Con **true**, assicurati che il workflow che contiene questa scheda non corrisponda esso stesso al nuovo stato, altrimenti viene eseguito una seconda volta. Vedi [Cambiare stato senza riavviare il workflow](../../../workflow-learning-path/status-and-reentry.md).

## Versioni della scheda

| Versione | Impostazioni | Avvia workflow dopo il cambio |
| --- | --- | --- |
| **1** | Status | Sì, sempre |
| **2** | Status | Sì, sempre |
| **3** | Status, Trigger Workflows | Solo con **Trigger Workflows** = **true** |

Le versioni 1 e 2 funzionano allo stesso modo. La versione 3 aggiunge **Trigger Workflows**, così puoi decidere se il nuovo stato avvia altri workflow. Usa la versione 3 per i nuovi workflow. Se riporti una scheda esistente dalla versione 3 a una versione precedente, **Trigger Workflows** non si applica più e ogni cambio di stato può avviare di nuovo workflow.

## Da sapere

* **Stesso stato, nessun effetto.** Se il documento ha già lo stato scelto, nulla cambia e nessun workflow viene avviato.
* **Archived non avvia mai workflow**, in nessuna versione.
* **I Webhooks non sono interessati.** I Webhooks per i cambi di stato vengono inviati qualunque cosa tu scelga per **Trigger Workflows**.
* **Un cambio può essere rifiutato.** Se la tua organizzazione blocca i documenti finiti, un documento **Finished** può essere spostato solo su **Archived** o **Error**. Qualsiasi altro cambio viene rifiutato, lo stato resta quello precedente e il Workflow log mostra un errore.
* **I test simulano soltanto.** In un card test o in Advanced Test nel workflow designer, le schede successive vedono il nuovo stato, ma lo stato non viene salvato e nessun workflow viene avviato.

## Esempio

**Obiettivo:** dopo i controlli, inviare una fattura all'approvazione.

1. Condizioni: **Document type** è _Invoice_ e **Document status** **Is** **Ready for validation**.
2. **Change Status to** (versione 3): **Status** = **Pending Approval**, **Trigger Workflows** = **false**.

**Risultato:** la fattura passa a **Pending Approval** e attende l'approvazione. Il cambio non avvia nessun altro workflow e questo workflow non viene eseguito di nuovo, perché il documento non è più **Ready for validation**.
