---
description: >-
  Trasferire tipi di documento, impostazioni dei campi e regole da
  un’organizzazione di prova a un’altra, con confronto, simulazione e rapporto.
---

# Trasferire le impostazioni a un’altra organizzazione

Ha configurato e testato tutto in un’organizzazione di prova. L’Assistente Impostazioni porta con sé queste impostazioni in un file, le confronta con l’organizzazione di destinazione e trasferisce solo ciò che Lei seleziona.

## Prima di iniziare

* È amministratore in entrambe le organizzazioni.

## Che cosa viene trasferito

| Trasferito | Non trasferito |
|---|---|
| Tipi di documento | Credenziali e destinazioni di esportazione |
| Impostazioni di campi e colonne di tabella esistenti | Nuovi campi e nuove colonne di tabella |
| Regole, e se le regole sono attive o disattivate | Utenti, gruppi e single sign-on |
| | Documenti e modelli di layout |
| | Impostazioni di ricerca (lookup) e impostazioni per singoli fornitori |
| | Eliminazioni: ciò che manca nell’origine resta nella destinazione |

## Esempio: dall’organizzazione di prova a quella di produzione

### 1. Scaricare il file

Nell’organizzazione di prova, apra l’Assistente Impostazioni, digiti `/transport` e faccia clic su **Scarica file**. La prima riga mostra dove si trova.

<figure><img src="../../../.gitbook/assets/flow-transport-source-20261224-it.png" alt="Trasferimento in Muster GmbH Test con il pulsante Scarica file"><figcaption><p>L’organizzazione di origine.</p></figcaption></figure>

### 2. Controllare la direzione

Passi all’organizzazione di destinazione, apra la stessa pagina e faccia clic su **Scegli file di trasporto**. L’assistente mostra origine e destinazione. Faccia clic su **Sì, confronta** se la direzione è corretta.

<figure><img src="../../../.gitbook/assets/flow-transport-direction-20261224-it.png" alt="Domanda se la direzione è corretta, da Muster GmbH Test a Muster GmbH Live"><figcaption><p>Nulla cambia prima della conferma.</p></figcaption></figure>

### 3. Selezionare le differenze

L’elenco mostra solo ciò che è diverso. **Nuovo** non esiste ancora nella destinazione, **Modificato** ha altri valori e **Più recente qui** è stato modificato nella destinazione più tardi che nell’origine. **Più recente qui** non è selezionato, così nulla di più recente viene sovrascritto per errore. Apra una voce per confrontare i valori.

Selezioni ciò che vuole trasferire, fino a 200 voci alla volta. Se una voce serve solo per i test, scelga **Solo dati di prova** e verrà esclusa. Una voce che non può essere trasferita ne mostra il motivo, ad esempio che un campo non esiste nella destinazione.

<figure><img src="../../../.gitbook/assets/flow-transport-differences-20261224-it.png" alt="Differenze tra le due organizzazioni con lo stato di ogni impostazione"><figcaption><p>Le differenze tra le due organizzazioni.</p></figcaption></figure>

### 4. Avviare la simulazione

Faccia clic su **Avvia simulazione**. L’assistente elenca ciò che verrà creato e modificato. Avvisa se qualcosa di più recente viene sovrascritto, se iniziano a funzionare regole già presenti nella destinazione o se una regola trasferita non ha effetto perché lì le regole sono disattivate.

<figure><img src="../../../.gitbook/assets/flow-transport-dry-run-20261224-it.png" alt="Risultato della simulazione con le impostazioni che verranno create e modificate"><figcaption><p>La simulazione non cambia nulla.</p></figcaption></figure>

### 5. Trasferire

Faccia clic su **Trasferisci ora**. In produzione conferma prima l’organizzazione di destinazione. L’assistente rilegge ogni impostazione e mostra quante sono corrette.

<figure><img src="../../../.gitbook/assets/flow-transport-result-20261224-it.png" alt="Trasferimento completato con il numero di impostazioni rilette e i pulsanti Annulla trasferimento e Rapporto (PDF)"><figcaption><p>Il trasferimento con il suo rapporto.</p></figcaption></figure>

**Rapporto (PDF)** contiene origine, destinazione, data, decisioni e risultati, ad esempio per la documentazione delle modifiche.

## Annullare un trasferimento

Faccia clic su **Annulla trasferimento**. Un’impostazione che qualcuno ha modificato nel frattempo viene mantenuta e l’assistente la indica.

## Pagine correlate

* [Assistente Impostazioni: cosa può fare la chat](settings-assistant-chat.md)
