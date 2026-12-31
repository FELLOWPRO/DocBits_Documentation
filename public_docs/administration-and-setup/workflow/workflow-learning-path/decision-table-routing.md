---
description: 'P1: seguire la tabella decisionale fino all’assegnazione'
---

# P1: seguire la tabella decisionale fino all’assegnazione

Una tabella decisionale decide **chi gestisce un documento** in un Workflow. Confronta i campi del documento con le proprie regole e restituisce utenti, gruppi o entrambi. Le schede del Workflow usano poi questi risultati per assegnare il documento o creare attività.

Funziona in **due passaggi**:

1. Una **scheda AND** esegue la tabella decisionale e memorizza i risultati restituiti.
2. Le **schede THEN** leggono i risultati memorizzati e assegnano il documento o creano attività.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4" %}

**Video:** Tabelle decisionali nelle schede di assegnazione · 1:59 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Tabelle decisionali in due passaggi** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=0.25)

Le tabelle decisionali decidono chi gestisce un documento. In un Workflow funzionano in due passaggi. Una scheda And esegue la tabella decisionale e conserva ciò che restituisce. Le schede Then usano questi risultati per assegnare il documento o per creare attività.

**Success, Failed condition o Error** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=16.15)

La scheda And riesce quando la tabella restituisce almeno una corrispondenza per il documento. Senza una corrispondenza termina come failed condition e segue il percorso arancione failed condition. Senza una tabella selezionata, o se la tabella non può essere eseguita, termina come error.

**Eseguire la tabella e memorizzare i risultati restituiti** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=31.25)

Aggiungere la scheda And Decision table has returns e scegliere la tabella decisionale. Poi impostarla per memorizzare i dati restituiti. Senza questa impostazione, le schede successive non hanno nulla su cui lavorare.

**Il primo utente riceve il documento, a tutti un’attività** · [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=46.283)

Sul percorso success, la scheda Then Assign the document based on the first user return assegna il documento al primo utente restituito dalla tabella. Ogni utente restituito, compreso il primo, riceve un’attività o una notifica. Assegnare all’attività un titolo, una descrizione e una priorità e scegliere se inviare anche un’e-mail. I gruppi presenti nei risultati restituiti vengono ignorati.

**Nessun campo: tutto dalla tabella** · [1:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=76.483)

La scheda Assign the document sequentially to User or Group based on decision table, invece, non ha alcun campo. Prende utenti e gruppi dalla tabella, ciascuno con la priorità restituita dalla tabella o con un valore predefinito. Alla fine dell’esecuzione, la voce con il numero di priorità più basso riceve il documento, a meno che un’altra scheda non l’abbia già assegnato direttamente.

**Quale scheda per quale compito** · [1:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=98.916)

In breve: per dare il documento a una persona e informare tutte le altre, usare la scheda del primo utente. Per lasciare che la tabella decida tutto, comprese le priorità, usare la scheda sequenziale senza campi. Per creare solo attività, usare la scheda delle attività per i risultati della tabella decisionale.

</details>

---

## Esempio usato in questa pagina

Le fatture vengono instradate per centro di costo e importo:

| Regola | Cost center | Total amount   | Restituisce      |
| ---- | ----------- | ------------ | ----------------- |
| 1    | 4711        | fino a 1,000.00 | Reviewer A (utente) |
| 2    | 4711        | oltre 1,000.00 | Reviewer B (utente) |

Assicurarsi che le regole **non si sovrappongano**, in modo che ogni documento corrisponda esattamente a una regola. Usare utenti che esistono nella propria organizzazione.

---

## Passaggio 1: eseguire la tabella decisionale (scheda AND)

Aggiungere la scheda AND **"Decision table … has returns for the document or supplier organisation. Store returned data for use in subsequent cards."**

| Impostazione   | Cosa scegliere                                           |
| -------------- | -------------------------------------------------------- |
| Decision table | La tabella da eseguire, ad es. *Approval by cost center* |
| Returned data  | **Store**                                                |

> ⚠️ **Importante:** se si sceglie *Do not store*, le schede THEN successive non hanno nulla su cui lavorare e non assegneranno nessuno.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-en.png" alt="Workflow builder: una condizione When su document type Invoice porta alla scheda Logic Decision table, con Returned data impostato su Store." width="800"><figcaption><p>La scheda AND esegue la tabella e ne memorizza i risultati restituiti</p></figcaption></figure>

### I tre percorsi di esito

| Percorso                      | Quando si verifica                                   | Cosa collegare                            |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Success**                   | La tabella restituisce almeno una corrispondenza per il documento | La scheda di assegnazione o di attività (Passaggio 2) |
| **Failed condition** (arancione) | Nessuna regola corrisponde al documento               | Un ripiego, ad es. l’assegnazione a un gruppo predefinito |
| **Error** (rosso)             | Nessuna tabella decisionale è selezionata o la tabella non può essere eseguita | Un ripiego e una notifica a un amministratore |

> ℹ️ Collegare sempre i percorsi **Failed condition** e **Error**. Altrimenti il documento resta non assegnato e nessuno viene avvisato.

---

## Passaggio 2: scegliere cosa fare con i risultati restituiti (scheda THEN)

Collegare una di queste schede al percorso **Success**:

| Obiettivo                                                   | Scheda                                                                                                | Cosa fa                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Una persona è responsabile del documento, tutte le altre vengono informate** | *Assign the document based on the first user return of the decision table and create a task for all* | Assegna il documento al **primo** utente restituito. **Ogni** utente restituito, compreso il primo, riceve un’attività o una notifica. I gruppi presenti nei risultati restituiti vengono ignorati.                                                                                        |
| **La tabella decide tutto, comprese le priorità**           | *Assign the document sequentially to User / Group based on decision table*                            | Non ha campi. Prende utenti e gruppi dalla tabella, ciascuno con la priorità restituita dalla tabella o con un valore predefinito. Alla fine dell’esecuzione, la voce con il **numero di priorità più basso** riceve il documento, a meno che un’altra scheda non l’abbia già assegnato direttamente. |
| **Creare solo attività, senza assegnazione**               | *Assign task with title … to user/group return of decision table*                                   | Crea un’attività o una notifica per ogni utente o gruppo restituito. Il documento stesso non viene assegnato.                                                                                                                                                        |
| **Assegnare a un utente o a un gruppo**                     | *Assign document to user/group based on decision table*                                              | Assegna il documento all’utente o al gruppo restituito. Se più regole corrispondono, vince l’**ultima** corrispondenza.                                                                                                                                                        |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-en.png" alt="Workflow builder con la scheda Decision table collegata sul percorso Success alla scheda Assignee Assign the document based on the first user return of the decision table and create a task for all." width="800"><figcaption><p>La scheda del primo utente sul percorso Success</p></figcaption></figure>

### Impostazioni dell’attività

| Impostazione        | Significato                                      |
| ------------------- | ------------------------------------------------ |
| Task / Notification | Un’attività richiede un intervento; una notifica informa soltanto |
| Title / Description | Mostrati all’utente nella sua lista di attività  |
| Priority            | Low / Medium / High                              |
| Notify via email    | Avvisa l’utente anche via e-mail                 |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-en.png" alt="Workflow builder: la scheda del primo utente compilata con titolo Check invoice, descrizione Check the invoice and approve it, priorità High e notifica via e-mail attiva, più una seconda scheda Assignee Assign the document sequentially to User / Group based on decision table senza campi." width="800"><figcaption><p>La scheda del primo utente compilata, più la scheda sequenziale senza campi</p></figcaption></figure>

### Altre schede della tabella decisionale

| Scheda                                                                                                  | Uso                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| *Assign the document sequentially to user/group based on decision table, with priority of …*          | Come la scheda sequenziale precedente, ma la priorità si imposta direttamente sulla scheda |
| *Assign the document to and create a task … return of decision table. Set an assignment priority of …* | Assegnazione sequenziale più attività in un’unica scheda                     |
| *Assign the first returned user of the decision table to the supplier*                                 | Workflow dei fornitori: imposta l’utente responsabile del fornitore          |

---

## Quando più regole corrispondono

Chi riceve il documento dipende dalla scheda:

| Scheda                         | Chi riceve il documento                     |
| ------------------------------ | -------------------------------------------- |
| First user return + tasks      | Il **primo** utente restituito               |
| Assign based on decision table | L’**ultimo** utente o gruppo restituito       |
| Sequential (user and/or group) | La voce con il **numero di priorità più basso** |

> ⚠️ Più corrispondenze **non** significano che tutti questi utenti debbano approvare. Non affidarsi all’ordine delle righe nella tabella. Se l’ordine è importante, impostare le priorità nella tabella e usare la scheda sequenziale.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-en.png" alt="Tre schede Then confrontate: assegnare al primo utente e creare attività, assegnare sequenzialmente senza campi e creare attività dai risultati restituiti, ciascuna con una descrizione di una riga." width="800"><figcaption><p>Quale scheda Then per quale compito</p></figcaption></figure>

---

## Collaudare la configurazione

Collaudare solo con utenti di test e documenti di test. La scheda AND esegue realmente la tabella decisionale, anche in modalità di test.

| #   | Test                                   | Risultato atteso                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1   | Cost center 4711, importo 1,000.00       | Reviewer A                                          |
| 2   | Cost center 4711, importo 1,000.01       | Reviewer B                                          |
| 3   | Cost center 9999 (nessuna regola corrisponde)      | Percorso arancione → ripiego                              |
| 4   | Entrambe le regole corrispondono (importi sovrapposti)  | Dipende dalla scheda (vedi "Quando più regole corrispondono") |
| 5   | Returned data impostato su *Do not store*     | Non viene assegnato nulla                                 |
| 6   | L’utente restituito è stato eliminato           | Error → ripiego                                    |

Controllare il risultato sul documento stesso (assegnatario e attività) e nel registro del Workflow.

[Continuare il percorso](./) · [Kit di formazione](workflow-training-kit.md)
