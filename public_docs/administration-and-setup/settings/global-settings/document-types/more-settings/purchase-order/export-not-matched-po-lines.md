# Esporta righe di PO non corrispondenti

Per impostazione predefinita vengono esportate solo le righe dell'ordine di acquisto abbinate a una riga del documento. Attiva **Export Not Matched PO Lines** quando l'esportazione deve contenere **tutte** le righe dell'ordine di acquisto, comprese quelle che il fornitore non ha confermato né fatturato. L'opzione non crea corrispondenze aggiuntive. Attivarla significa che anche le righe non abbinate vengono inviate all'esportazione verso Infor ERP / SAP: verifica quindi il processo di ricezione prima di abilitarla.

## Dove trovarla

Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**, seleziona l'icona a ingranaggio (**Altre impostazioni**) sulla scheda del tipo di documento, apri la sezione **Purchase Order** e attiva **Export Not Matched PO Lines**.

<figure><img src="../../../../../../.gitbook/assets/image (39).png" alt="Impostazione Export not matched PO lines mostrata come interruttore in posizione off, con una freccia che lo indica"><figcaption><p>L'interruttore <strong>Export Not Matched PO Lines</strong> (mostrato disattivato).</p></figcaption></figure>

## Come funziona

* **Quando è disabilitata**, vengono esportate solo le righe dell'ordine di acquisto abbinate a una riga del documento.
* **Quando è abilitata**, vengono esportate tutte le righe dell'ordine di acquisto, anche se non sono abbinate.

## Esempio

Un ordine di acquisto ha tre righe, ma il fornitore invia una conferma d'ordine con una sola riga e tu abbini quella riga a una riga dell'ordine di acquisto. Le due righe rimanenti dell'ordine di acquisto sono:

* **escluse dall'esportazione** se l'impostazione è disabilitata,
* **incluse nell'esportazione** se l'impostazione è abilitata.

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-it-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-it-light-20261029.png" alt="Comprendere l'ambito dell'esportazione con tre righe di ordine di acquisto"></picture><figcaption><p>L'ambito dell'esportazione con tre righe di ordine di acquisto, di cui una abbinata.</p></figcaption></figure>

**Guide correlate** · [Regole di Corrispondenza degli Ordini di Acquisto](purchase-order-matching-rules.md) · [definire riferimento delle tolleranze e confronto PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
