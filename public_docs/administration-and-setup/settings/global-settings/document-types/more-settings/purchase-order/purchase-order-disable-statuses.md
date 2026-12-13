# Stati di disabilitazione dell'OP

## **Panoramica**

L'impostazione **PO disable statuses** stabilisce quali stati delle righe dell'ordine di acquisto (PO) sono esclusi dall'abbinamento. Una riga con uno stato disabilitato viene mostrata barrata nella schermata di abbinamento e non può essere trascinata in un abbinamento. Usala per evitare che le fatture vengano abbinate a righe che il tuo processo considera chiuse, ad esempio righe annullate o eliminate.

La selezione viene effettuata per tipo di documento. Per impostazione predefinita nessuno stato è selezionato, quindi ogni riga può essere abbinata.

## **Passaggi di attivazione**

1. Aprire **Impostazioni → Elaborazione documenti → Tipi di documento**.
2. Individuare il tipo di documento da configurare. L'esempio seguente usa **Invoice**. Aprire il relativo pulsante a ingranaggio (**More settings**).

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-invoice-card-native-en-20261102.png" alt="Scheda del tipo di documento Invoice con l'ingranaggio More settings"><figcaption><p><em>Immagine · inglese</em> — La scheda Invoice e il relativo ingranaggio More settings.</p></figcaption></figure>

3. Aprire la sezione **Purchase Order** e individuare **PO disable statuses**.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-field-native-en-20261102.png" alt="Campo PO disable statuses con la freccia a discesa e il pulsante Apply"><figcaption><p><em>Immagine · inglese</em> — Il campo PO disable statuses e il relativo pulsante Apply. Per impostazione predefinita nessuno stato è selezionato.</p></figcaption></figure>

### **Come riconoscere un Purchase Order disabilitato**

Nella [Purchase Order Matching Screen](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) una riga il cui stato è disabilitato è contrassegnata da una barratura e non può essere trascinata in un abbinamento. Se una riga non può essere abbinata, confronta il suo stato con l'elenco degli stati disabilitati del tipo di documento.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Riga di ordine di acquisto annullata mostrata con barratura"><figcaption><p>Una riga di ordine di acquisto con stato Canceled è mostrata barrata e non può essere abbinata. Identificatori e numeri sono nascosti.</p></figcaption></figure>

### **Come configurarla**

1. Fare clic sul campo **PO disable statuses** per aprire gli stati disponibili.
2. Selezionare le caselle di controllo degli stati che il processo esclude dal matching. Deselezionare una casella per rimuovere quello stato dalla selezione.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-options-native-en-20261102.png" alt="Menu a discesa PO disable statuses con tutte le undici caselle di controllo degli stati e il pulsante Apply"><figcaption><p><em>Immagine · inglese</em> — Gli stati disponibili con una casella di controllo ciascuno e il pulsante Apply.</p></figcaption></figure>

3. Fare clic su **Apply** per salvare la selezione per questo tipo di documento. Aprire il menu a discesa da solo non salva alcuna modifica.

**Stati disponibili**

Sono gli stati della riga dell'ordine di acquisto così come li fornisce il tuo ERP. Di norma vengono disabilitati gli stati che indicano che l'ordine non può più essere fatturato, come Canceled, Deleted o Closed. Stati come Open o Partially Received restano normalmente abilitati, perché le fatture vengono abbinate proprio a queste righe.

* Canceled
* Deleted
* Invoiced
* Open
* Partially Invoiced
* Partially Received
* Received
* Rejected
* Unapproved
* Hold
* Closed
