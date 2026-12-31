---
description: >-
  Usare la scheda Change Status to in modo che un cambio di stato non avvii di
  nuovo lo stesso Workflow.
---

# Cambiare lo stato senza riavviare il Workflow

Quando un documento riceve un nuovo stato, DocBits avvia i Workflow previsti per quello stato. Tra questi può esserci il Workflow che ha appena cambiato lo stato. Se le sue condizioni corrispondono ancora, viene eseguito di nuovo e crea una seconda attività o una seconda esportazione.

Questa pagina mostra come configurare il Workflow in modo che ogni documento lo attraversi una sola volta.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4" %}

**Video:** Scheda Change status e prevenzione dei cicli · 0:44 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4#t=0.25)

La scheda Change status imposta sul documento un nuovo stato, per esempio Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4#t=10.116)

Trigger workflows decide cosa succede dopo. Se è attivo e il nuovo stato è uno stato che avvia Workflow, come Ready for validation, i Workflow vengono eseguiti di nuovo per questo documento.

**Disattivato: nessun ciclo** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4#t=23.05)

Se un Workflow imposta uno stato che riavvia lo stesso Workflow, può entrare in un ciclo. Disattivare trigger workflows quando il cambio di stato non deve avviare nessun Workflow.

**Esempio: rifiuto, nessun nuovo avvio** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/it.mp4#t=35.416)

Per esempio: un controllo non va a buon fine, questa scheda imposta lo stato su Rejected con trigger workflows disattivato, così non si avvia più nulla.

</details>

## L’impostazione che conta

La scheda [Change Status to](../cards-overview/then/status/change-status-to.md) imposta il nuovo stato. La sua impostazione **Trigger Workflows** decide se questo cambio di stato può avviare Workflow:

* **false:** non viene avviato nessun Workflow. Usare questo valore a meno che un altro Workflow non debba proseguire con il documento.
* **true:** DocBits avvia i Workflow le cui condizioni corrispondono al documento nel suo nuovo stato. Tra questi può esserci il Workflow che ha effettuato il cambio.

La pagina della scheda descrive tutti gli stati e le versioni della scheda.

## Quali Workflow si avviano dopo un cambio di stato

Con **Trigger Workflows** impostato su **true**, DocBits esamina ogni Workflow abilitato e controlla le sue condizioni su tipo di documento e stato, per esempio una scheda **Document status**. Un Workflow si avvia se il documento, con il suo nuovo stato, corrisponde.

Un Workflow che non controlla lo stato corrisponde a **ogni** stato. Quindi, se è il Workflow stesso a cambiare lo stato, il nuovo stato lo avvia di nuovo.

Cambiare un documento allo stato che ha già non produce alcun effetto: lo stato resta e non si avvia nessun Workflow.

## Esempio: si avvia una volta o due volte

La regola: una volta che il Workflow ha fatto il suo lavoro, le sue condizioni non devono più corrispondere.

<figure><img src="../../../.gitbook/assets/status-change-runs-once-vs-twice-it.png" alt="Two workflows, both with Trigger Workflows set to true. Left: the condition checks Type is Invoice and status is Ready for validation. After the change to Pending Approval the condition no longer matches, the workflow is not started again, result 1 task. Right: the condition only checks Type is Invoice. The new status starts the workflow a second time, it creates a second task and sets Pending Approval again, which changes nothing. Result 2 tasks." width="800"><figcaption><p>Lo stesso Workflow con e senza una condizione sullo stato</p></figcaption></figure>

A destra il Workflow viene eseguito una seconda volta e crea un’attività duplicata. Si ferma solo perché il secondo cambio di stato imposta uno stato che il documento ha già.

**Due Workflow possono avviarsi a vicenda.** Se un Workflow imposta **Pending Approval** e un altro riporta il documento a **Ready for validation**, entrambi con **true**, continuano ad avviarsi l’un l’altro. Assegnare a ogni Workflow una condizione sullo stato da cui parte e usare **true** solo dove serve.

## Configurazione passo per passo

1. **Usare la versione 3 di Change Status to.** Le versioni precedenti non hanno l’impostazione **Trigger Workflows** (vedere [Card versions](../cards-overview/then/status/change-status-to.md#versioni-della-scheda)).
2. **Controllare lo stato di partenza.** Aggiungere la scheda **And** **Document status** (in **And → Status**) e impostarla su **Is** **Ready for validation**. Vedere [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md). Se il solo stato non indica se il passaggio è concluso, controllare anche un campo che il Workflow compila al termine.
3. **Aggiungere l’azione**, per esempio creare un’attività o esportare il documento.
4. **Aggiungere Change Status to** e scegliere lo stato successivo, per esempio **Pending Approval**.
5. **Scegliere Trigger Workflows.** Partire da **false**. Scegliere **true** solo se un altro Workflow deve proseguire con il nuovo stato.
6. **Provarlo con un documento reale.** Verificare che sia stata creata esattamente un’attività o un’esportazione e che il documento abbia il nuovo stato.

{% hint style="info" %}
I test nel designer dei Workflow simulano soltanto il cambio di stato. Lo stato non viene salvato e non si avvia nessun altro Workflow. Per vedere il comportamento reale, usare un documento reale.
{% endhint %}

## Protezione integrata

DocBits limita i danni quando i Workflow si avviano ripetutamente l’un l’altro:

* **Un’esecuzione di Workflow alla volta per documento.** Le esecuzioni sullo stesso documento si attendono a vicenda e ciascuna vede il documento come l’ha lasciato la precedente.
* **Limite di esecuzioni.** Per impostazione predefinita, lo stesso Workflow viene eseguito al massimo 50 volte su un documento. Dopo di che, DocBits smette di avviarlo per questo documento.

Questi limiti fermano prima o poi la ripetizione, ma a quel punto possono esistere già molte attività o esportazioni. È una condizione sullo stato a impedirla. Se un duplicato sarebbe un problema reale, controllarlo anche prima di agire, per esempio se per il documento esiste già un’attività aperta.

## Contenuti correlati

* [Change Status to](../cards-overview/then/status/change-status-to.md): la scheda, i suoi stati e le versioni
* [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md): controllare lo stato del documento in una condizione
* [Quando viene eseguito il Workflow?](workflow-execution-model.md)
* [Percorso dal principiante all’esperto](./)
