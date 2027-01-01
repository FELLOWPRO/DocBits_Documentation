---
description: 'P1: seguire la tabella decisionale fino all’assegnazione'
---

# P1: seguire la tabella decisionale fino all’assegnazione

Una tabella decisionale stabilisce **chi gestisce un documento**. Per esempio, due fatture dello stesso centro di costo possono richiedere revisori diversi in base all’importo. La tabella confronta i campi del documento con le regole e restituisce utenti, gruppi o entrambi.

Nell’editor italiano le schede **AND** e **THEN** si chiamano **E** e **ALLORA**. Nel video sentirai anche «Poi» per indicare **ALLORA**.

1. La scheda **E** esegue la tabella e memorizza i risultati.
2. La scheda **ALLORA** usa i risultati per assegnare il documento o creare attività.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4" %}

**Video:** Tabelle decisionali nelle schede di assegnazione · 2:01 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Tabelle decisionali in due passi** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=0.25)

Le tabelle decisionali decidono chi gestisce un documento. In un workflow lavorano in due passi. Una scheda «E» esegue la tabella decisionale e conserva ciò che restituisce. Le schede «Poi» usano questi risultati per assegnare il documento o creare attività.

**Successo, condizione non riuscita o errore** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=16.616)

La scheda «E» riesce quando la tabella restituisce almeno una corrispondenza per il documento. Senza corrispondenza finisce come condizione non riuscita e segue il percorso arancione. Senza tabella selezionata o se la tabella non può essere eseguita, finisce come errore.

**Eseguire la tabella e conservarne i risultati** · [0:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=34.583)

Aggiungi la scheda «E» che controlla se la tabella decisionale restituisce risultati e scegli la tabella. Poi impostala in modo che memorizzi i dati restituiti. Senza questo, le schede successive non hanno nulla con cui lavorare.

**Il primo utente riceve il documento** · [0:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=49.983)

Sul percorso del successo, la scheda «Poi» che assegna in base al primo utente restituito dà il documento al primo utente della tabella. Ogni utente restituito, anche il primo, riceve un’attività o una notifica. Dai all’attività un titolo, una descrizione e una priorità e scegli se inviare anche un’e-mail. I gruppi restituiti vengono ignorati.

**Nessun campo: tutto dalla tabella** · [1:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=78.583)

La scheda che assegna il documento in sequenza a un utente o a un gruppo in base alla tabella decisionale, invece, non ha alcun campo. Prende utenti e gruppi dalla tabella, ciascuno con la priorità restituita dalla tabella o con un valore predefinito. Alla fine dell’esecuzione, la voce con il numero di priorità più basso riceve il documento, a meno che un’altra scheda non l’abbia già assegnato direttamente.

**Quale scheda per quale compito** · [1:41](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/it.mp4#t=101.583)

In breve, per dare il documento a una persona e informare tutti gli altri, usa la scheda del primo utente. Per lasciare che la tabella decida tutto, anche le priorità, usa la scheda sequenziale senza campi. Per creare solo attività, usa la scheda delle attività per i risultati della tabella decisionale.

</details>

---

## Esempio usato in questa pagina

In questo esempio, il centro di costo e l’importo della fattura determinano chi deve verificarla.

| Regola | Centro di costo | Importo totale | Utente restituito |
| ---- | ----------- | ------------ | ----------------- |
| 1 | 4711 | fino a 1.000,00 incluso | Revisore A |
| 2 | 4711 | oltre 1.000,00 | Revisore B |

Scegli utenti presenti nella tua organizzazione. Verifica che le regole **non si sovrappongano** affinché ogni fattura corrisponda a una sola regola.

---

## Passaggio 1: eseguire la tabella decisionale (scheda AND)

Aggiungi la scheda **E** che verifica se la tabella delle decisioni restituisce risultati per il documento o per l’organizzazione fornitrice.

| Impostazione   | Cosa scegliere                                           |
| -------------- | -------------------------------------------------------- |
| Tabella delle decisioni | Seleziona la tabella da eseguire. Nel video si chiama *Approval by cost center*. |
| Memorizza Dati | Seleziona **Memorizza**. |

> ⚠️ Se scegli **Non conservare**, le schede **ALLORA** successive non possono utilizzare i risultati della tabella per assegnare il documento.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-it.png" alt="Il menu Memorizza Dati offre le opzioni Memorizza e Non conservare." width="426"><figcaption><p>Seleziona Memorizza per rendere i risultati disponibili alle schede successive.</p></figcaption></figure>

### I tre percorsi di esito

| Percorso                      | Quando si verifica                                   | Cosa collegare                            |
| ----------------------------- | ---------------------------------------------------- | ----------------------------------------- |
| **Successo** | La tabella trova almeno una corrispondenza per il documento. | Collega la scheda di assegnazione o di attività del passaggio 2. |
| **Condizione non riuscita** (arancione) | Nessuna regola corrisponde al documento. | Prevedi un’alternativa, ad esempio un gruppo predefinito. |
| **Errore** (rosso) | Non hai selezionato una tabella oppure non è possibile eseguirla. | Prevedi un’alternativa e avvisa un amministratore. |

> ℹ️ Collega anche i percorsi **Condizione non riuscita** ed **Errore**. Altrimenti il documento può restare senza responsabile e nessuno riceve un avviso.

---

## Passaggio 2: scegliere cosa fare con i risultati restituiti (scheda THEN)

Collega al percorso **Successo** la scheda **ALLORA** adatta al tuo obiettivo.

| Obiettivo                                                   | Scheda                                                                                                | Cosa fa                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Affidare il documento a una persona e avvisare tutti gli utenti** | Assegnazione al primo utente e creazione di attività per tutti | Il **primo** utente riceve il documento. Tutti gli utenti restituiti, compreso il primo, ricevono un’attività o una notifica. La scheda ignora i gruppi. |
| **Applicare le priorità della tabella** | Assegnazione in sequenza a utenti o gruppi | La scheda non ha campi. Usa la priorità di ciascun risultato o quella predefinita. Alla fine dell’esecuzione, chi ha il **numero di priorità più basso** riceve il documento, salvo assegnazione diretta da parte di un’altra scheda. |
| **Creare solo attività** | Creazione di attività dai risultati | Ogni utente o gruppo riceve un’attività o una notifica. La scheda non assegna il documento. |
| **Assegnare il documento a un solo utente o gruppo** | Assegnazione diretta in base alla tabella | Se più regole corrispondono, la scheda assegna il documento all’**ultimo** utente o gruppo restituito. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-it.png" alt="Il percorso blu collega la scheda E alla scheda ALLORA che assegna il documento e crea le attività." width="670"><figcaption><p>Il primo utente riceve il documento. Tutti gli utenti restituiti ricevono anche un’attività.</p></figcaption></figure>

### Impostazioni dell’attività

| Impostazione        | Significato                                      |
| ------------------- | ------------------------------------------------ |
| Compito/Notifica | Scegli **Compito** se serve un intervento oppure **Notifica** per informare il destinatario. |
| Titolo e descrizione | L’utente li vede nell’elenco delle attività. Nel video il titolo è *Controllare la fattura*. |
| Priorità | Seleziona il livello di priorità. Il video mostra il valore **Alto**. |
| Invia e-mail | Scegli **Vero** per avvisare il destinatario anche via e-mail. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-it.png" alt="L’attività Controllare la fattura ha priorità Alto e la notifica via e-mail è attiva." width="326"><figcaption><p>Indica nel titolo cosa fare e nella descrizione come procedere. Scegli la priorità e decidi se inviare anche un’e-mail.</p></figcaption></figure>

### Altre schede della tabella decisionale

| Scheda                                                                                                  | Uso                                                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Assegnazione in sequenza con priorità specificata | Imposta la priorità direttamente nella scheda. |
| Assegnazione e creazione di un’attività con priorità | Una sola scheda gestisce l’assegnazione in sequenza e la creazione dell’attività. |
| Assegnazione del primo utente al fornitore | Nei workflow dei fornitori, il primo utente restituito diventa il responsabile del fornitore. |

---

## Quando più regole corrispondono

La scheda scelta determina chi riceve il documento quando più regole corrispondono.

| Scheda                         | Chi riceve il documento                     |
| ------------------------------ | -------------------------------------------- |
| Primo utente e attività per tutti | Il **primo** utente restituito |
| Assegnazione diretta in base alla tabella | L’**ultimo** utente o gruppo restituito |
| Assegnazione in sequenza | L’utente o il gruppo con il **numero di priorità più basso** |

> ⚠️ Se la tabella restituisce più utenti, non è detto che tutti debbano approvare il documento. Se l’ordine è importante, imposta le priorità nella tabella e usa la scheda sequenziale. L’ordine delle righe da solo non basta.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-it.png" alt="Confronto fra assegnazione al primo utente, assegnazione in sequenza e creazione di sole attività." width="800"><figcaption><p>La scheda chiamata «Poi» nel riepilogo è la scheda ALLORA nell’editor.</p></figcaption></figure>

---

## Collaudare la configurazione

Usa soltanto utenti e documenti di prova. Anche in modalità di test la scheda **E** esegue la tabella decisionale.

| #   | Test                                   | Risultato atteso                                     |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1 | Centro di costo 4711, importo 1.000,00 | Revisore A |
| 2 | Centro di costo 4711, importo 1.000,01 | Revisore B |
| 3 | Centro di costo 9999, nessuna corrispondenza | Percorso arancione e azione alternativa |
| 4   | Entrambe le regole corrispondono (importi sovrapposti)  | Dipende dalla scheda (vedi "Quando più regole corrispondono") |
| 5 | In **Memorizza Dati** scegli **Non conservare** | La scheda successiva non può assegnare il documento in base a questi risultati. |
| 6 | L’utente restituito è stato eliminato | Percorso **Errore** e azione alternativa |

Controlla il responsabile e le attività sul documento. Verifica poi nel registro del workflow quale percorso è stato seguito.

[Continuare il percorso](./) · [Kit di formazione](workflow-training-kit.md)
