# Controllo automatico degli aggiornamenti PO

Gli ordini di acquisto cambiano nel tuo ERP dopo che DocBits li ha caricati: vengono aggiunte righe, quantità o prezzi vengono modificati oppure altre fatture consumano una parte dell'ordine. **Controllo automatico degli aggiornamenti PO** garantisce che chi abbina una fattura lavori con i dati attuali dell'ordine di acquisto e non con una copia obsoleta.

## Dove trovarlo

**Impostazioni → Elaborazione documenti → Tipi di documento**, seleziona l'icona a ingranaggio (**Altre impostazioni**) sulla scheda del tipo di documento, apri la sezione **Ordine di acquisto** e attiva **Controllo automatico degli aggiornamenti PO**.

<div align="center" data-full-width="false"><figure><img src="../../../../../../.gitbook/assets/image (411).png" alt="Interruttore Controllo automatico degli aggiornamenti PO attivato, con una freccia che lo indica"><figcaption><p>L'interruttore <strong>Controllo automatico degli aggiornamenti PO</strong> nella sezione Ordine di acquisto.</p></figcaption></figure></div>

## Cosa succede quando è attivo

Ogni volta che un utente apre la schermata di **Abbinamento ordini di acquisto** per un documento, DocBits confronta i dati dell'ordine di acquisto memorizzati nel documento con i dati attuali dell'ordine di acquisto. Un ordine di acquisto risulta **aggiornato** quando:

* il numero di righe è diverso, oppure
* una riga è stata modificata dopo il caricamento, oppure il suo prezzo unitario calcolato è diverso.

La quantità consumata delle righe (quanta parte di ciascuna riga è già abbinata ad altri documenti) viene aggiornata silenziosamente e non conta come aggiornamento.

Per un ordine di acquisto aggiornato compare un'**icona di informazione** accanto all'icona di aggiornamento, vicino al numero dell'ordine di acquisto. L'icona segnala all'utente che l'ordine di acquisto dovrebbe essere aggiornato prima di prendere decisioni.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (414).png" alt="Numero dell'ordine di acquisto con una freccia che indica l'icona di informazione accanto all'icona di aggiornamento"><figcaption><p>L'icona di informazione accanto all'icona di aggiornamento contrassegna un ordine di acquisto aggiornato.</p></figcaption></figure></div>

Per caricare i dati attuali, fai clic sull'**icona di aggiornamento** accanto al numero dell'ordine di acquisto.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (415).png" alt="Numero dell'ordine di acquisto con una freccia che indica l'icona di aggiornamento"><figcaption><p>Fai clic sull'icona di aggiornamento per caricare i dati attuali dell'ordine di acquisto.</p></figcaption></figure></div>

## Aggiornare automaticamente

Quando **Controllo automatico degli aggiornamenti PO** è attivo, sotto di esso compare un secondo interruttore, **Aggiorna automaticamente i dati PO**. Con questo interruttore attivo, DocBits aggiorna da solo gli ordini di acquisto modificati ed esegue di nuovo l'abbinamento automatico degli ordini di acquisto, così gli utenti non devono fare clic sull'icona di aggiornamento. Finché un ordine di acquisto è in attesa di aggiornamento, l'esportazione automatica del documento viene trattenuta.

## Quando usarlo

* Attivalo se gli ordini di acquisto nel tuo ERP cambiano di frequente tra la ricezione della fattura e l'abbinamento.
* Lascialo disattivato se gli ordini di acquisto sono stabili. Il controllo aggiunge una consultazione dei dati attuali dell'ordine di acquisto ogni volta che si apre la schermata di abbinamento.

{% hint style="warning" %}
Un aggiornamento sostituisce i dati dell'ordine di acquisto nel documento con i dati attuali dell'ERP. Controlla il risultato dell'abbinamento dopo un aggiornamento, soprattutto quando **Aggiorna automaticamente i dati PO** è attivo.
{% endhint %}

**Guide correlate** · [Regole di Corrispondenza degli Ordini di Acquisto](purchase-order-matching-rules.md) · [definire riferimento delle tolleranze e confronto PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
