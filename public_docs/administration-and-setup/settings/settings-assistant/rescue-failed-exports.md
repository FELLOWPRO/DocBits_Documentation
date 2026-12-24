---
description: >-
  Vedere perché i documenti non sono stati esportati, risolvere la causa una
  sola volta e inviarli di nuovo senza inviarne uno due volte.
---

# Recuperare le esportazioni non riuscite

Quando una destinazione di esportazione cambia o non è disponibile, molti documenti non riescono per lo stesso motivo. L’Assistente Impostazioni li raggruppa per causa, così la si risolve una sola volta. Poi si invia un documento di prova e solo dopo gli altri.

## Prima di iniziare

* È amministratore della Sua organizzazione.
* Può cercare i documenti nel Suo ERP. Per alcune cause, solo l’ERP sa se un documento è arrivato.

## Aprire il recupero esportazioni

Apra l’Assistente Impostazioni e digiti `/export`, oppure chieda ad esempio «Perché le mie esportazioni non sono riuscite stanotte?» e faccia clic su **Recupera esportazioni non riuscite** sotto la risposta.

## Esempio: l’indirizzo della destinazione è errato

In un’azienda dimostrativa, 12 fatture non sono state esportate verso la destinazione _ERP invoices_.

### 1. Esaminare le cause

L’assistente mostra le esportazioni non riuscite del periodo **Da ieri sera**. Può passare alle ultime 24 ore o agli ultimi 7 giorni. Nell’esempio, tutte le 12 fatture hanno una sola causa: **La destinazione non è stata trovata**. Sotto compare il messaggio della destinazione.

<figure><img src="../../../.gitbook/assets/flow-rescue-causes-20261224-it.png" alt="Recupero esportazioni con 12 documenti non esportati e una causa: La destinazione non è stata trovata"><figcaption><p>Dodici documenti, una causa.</p></figcaption></figure>

### 2. Risolvere la causa

Faccia clic su **Esamina questa causa**. L’assistente indica che cosa controllare. Qui è l’indirizzo della destinazione: faccia clic su **Apri le impostazioni di esportazione**, corregga l’indirizzo e salvi.

<figure><img src="../../../.gitbook/assets/flow-rescue-cause-20261224-it.png" alt="Dettagli della causa con il consiglio di controllare l’indirizzo, il pulsante Apri le impostazioni di esportazione e l’elenco dei documenti"><figcaption><p>Il consiglio dipende dalla causa.</p></figcaption></figure>

### 3. Inviare un documento di prova

Faccia clic su **Prepara l’elenco** e poi su **Invia un documento di prova**. Gli altri documenti attendono. Se il documento di prova non riesce, non è stato inviato nient’altro.

<figure><img src="../../../.gitbook/assets/flow-rescue-test-20261224-it.png" alt="Elenco dopo la prova: alcuni documenti sono inviati, gli altri attendono"><figcaption><p>La prova è stata inviata, gli altri documenti attendono.</p></figcaption></figure>

### 4. Inviare gli altri

Faccia clic su **Invia i restanti …**. Vede il risultato di ogni documento e può mettere in pausa in qualsiasi momento. Dopo tre errori consecutivi l’assistente si ferma da solo. Quando tutti i documenti sono stati inviati, legge **Completato. Non c’è più nulla in attesa.**

## Perché alcuni documenti vanno cercati nell’ERP

Se la destinazione ha chiaramente rifiutato un documento, non è arrivato nulla e il documento può essere inviato di nuovo. In tutti gli altri casi, una parte o l’intero documento potrebbe essere già nell’ERP. Un nuovo invio potrebbe registrarlo due volte.

L’assistente trattiene questi documenti. Cerchi ciascuno nell’ERP e selezioni **… non è nell’ERP** solo se manca davvero.

{% hint style="warning" %}
Non selezioni mai un documento che non ha cercato. DocBits sa che cosa ha inviato, ma non che cosa ha registrato l’ERP.
{% endhint %}

## Le cause

| Causa | Che cosa fare |
|---|---|
| **La destinazione ha rifiutato i dati** | Legga il messaggio e corregga la mappatura o il campo nel documento. |
| **Accesso alla destinazione non riuscito** | Rinnovi le credenziali nelle impostazioni di esportazione. |
| **La destinazione non è stata trovata** | Controlli l’indirizzo o la cartella nelle impostazioni di esportazione. |
| **Il documento potrebbe essere già nell’ERP** | Lo cerchi nell’ERP. Se è presente, non lo invii di nuovo. |
| **La destinazione non ha risposto** | Il documento potrebbe essere arrivato. Controlli prima nell’ERP. |
| **L’ERP ha segnalato un errore** | Una parte potrebbe essere stata registrata. Controlli prima nell’ERP. |

## Buono a sapersi

* Un elenco contiene fino a 200 documenti. In seguito, carichi di nuovo le cause per gli altri.
* Un elenco preparato è valido per due ore.
* Un documento esportato o modificato nel frattempo viene saltato.

## Pagine correlate

* [Assistente Impostazioni: cosa può fare la chat](settings-assistant-chat.md)
* [Go-live passo dopo passo](go-live-step-by-step.md)
