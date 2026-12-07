# Ordine di acquisto

## Panoramica

L'impostazione **Purchase Order** abilita la sezione [**Purchase Order Matching**](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md), che diventa accessibile dopo la validazione del documento.

{% hint style="warning" %}
Per il tipo di documento **Invoice** devono essere soddisfatti tutti i seguenti requisiti prima che la sezione di abbinamento sia disponibile:

* L'impostazione **Purchase Order** è abilitata (come descritto in questa pagina).
* La fattura è di tipo **Purchase Invoice**.
* È presente una **Extracted Table**.
{% endhint %}

## Passaggi di attivazione <a href="#activation-steps" id="activation-steps"></a>

1. Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**.
2. Individua la scheda del tipo di documento e fai clic sull'icona a ingranaggio (**More Settings**).
3. Apri la sezione **Purchase Order** e attiva **Purchase Order**.

<figure><img src="../../../../../../.gitbook/assets/po-settings-purchase-order-it-20261031.png" alt="More Settings del tipo di documento Invoice con la sezione Purchase Order aperta"><figcaption><p>La sezione <strong>Purchase Order</strong> in <strong>More Settings</strong>. Il primo interruttore attiva l'abbinamento degli ordini di acquisto per il tipo di documento, quelli successivi lo rifiniscono.</p></figcaption></figure>

## **Funzionalità**

Una volta attivata l'impostazione, la sezione [**Purchase Order Matching**](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) è disponibile dopo la validazione del documento.

### Quale quantità viene confrontata

Quale quantità dell'ordine l'abbinamento confronta dipende da **PO match server side**. Con questa opzione disattivata, DocBits esegue l'abbinamento con il proprio motore integrato. Con l'opzione attivata, l'abbinamento segue le regole di abbinamento del tipo di documento.

* **PO match server side off** – accanto all'interruttore **Purchase Order** compare un elenco **Match quantity**. Scegli **Quantity**, **Received Quantity** o **Received Delivery Open Quantity**. DocBits esegue l'abbinamento con il proprio motore integrato e confronta la quantità scelta.
* **PO match server side on** – l'abbinamento segue il set di regole del tipo di documento e **Match quantity** fa parte di queste regole. La riga di intestazione della sezione mostra allora il link **Configure PO matching rules**, che apre le regole. Vedi [Purchase Order Matching Rules](purchase-order-matching-rules.md).

### Solo righe PO abbinabili

L'interruttore **Matchable PO lines only** carica solo le righe dell'ordine di acquisto che possono ancora essere abbinate. Gli utenti possono mostrare tutte le righe nella schermata di abbinamento PO. Compare quando **Purchase Order** e **PO match server side** sono attivi. Non ha effetto finché **Export non-matched PO lines** o **Allow pre-payment before goods receipt** è attivo, perché queste opzioni richiedono tutte le righe dell'ordine di acquisto; in tal caso la pagina delle impostazioni mostra una nota.

### Pagamento anticipato prima del ricevimento merci

Alcune fatture arrivano prima della merce. Per abbinare una fattura di questo tipo alla quantità ordinata invece che a quella ricevuta, attiva **Allow pre-payment before goods receipt** nella stessa sezione.

L'interruttore compare solo quando valgono tutte e tre le condizioni:

* il tipo di documento è **Invoice**,
* **Purchase Order** è attivo,
* e la quantità abbinata è **Received Quantity**.

Se cambi la quantità abbinata con un altro valore, l'interruttore scompare dalle impostazioni. Sulla [PO matching screen](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) compare allora **Match as pre-payment** sotto **Use Lines Net Amount for Matched Total**, con l'indicazione *Match on ordered quantity instead of received quantity*. L'interruttore è disattivato e accompagnato da una nota quando il fornitore non può essere fatturato prima del ricevimento merci nell'ERP.

Finché l'interruttore è attivo, la schermata legge la quantità ordinata, non quella ricevuta, per i collegamenti manuali e per il totale abbinato. La scelta viene salvata sul documento e **Auto Match** viene eseguito di nuovo; se questo abbinamento fallisce, la scelta torna al valore precedente.
