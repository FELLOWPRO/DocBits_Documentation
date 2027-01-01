# Stati di disabilitazione dell'OP

## **Panoramica**

L'impostazione **Stati di disabilitazione dell'OP** stabilisce quali stati delle righe dell'ordine di acquisto (PO) sono esclusi dall'abbinamento. Una riga con uno stato disabilitato viene mostrata barrata nella schermata di abbinamento e non può essere trascinata in un abbinamento. Usala per evitare che le fatture vengano abbinate a righe che il tuo processo considera chiuse, ad esempio righe annullate o eliminate.

La selezione viene effettuata per tipo di documento. Per impostazione predefinita nessuno stato è selezionato, quindi ogni riga può essere abbinata.

## **Passaggi di attivazione**

1. Apri **Impostazioni → Tipi di Documento**.
2. Nella scheda **Fattura**, seleziona l’ingranaggio **Altre impostazioni** in alto a destra.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-it.png" alt="Scheda «Fattura» con l’ingranaggio «Altre impostazioni» in alto a destra" width="800"><figcaption><p>L’ingranaggio apre le impostazioni del tipo di documento.</p></figcaption></figure>

3. Aprire la sezione **Ordine di acquisto** e individuare **Stati di disabilitazione dell'OP**.

<figure><img src="../../../../../../.gitbook/assets/doc-type-field-0101-it.png" alt="Campo «Stati di disabilitazione dell&#x27;OP» con il pulsante «Applicare»" width="800"><figcaption><p>Seleziona gli stati da escludere dall’abbinamento.</p></figcaption></figure>

### **Come riconoscere un Purchase Order disabilitato**

Nella [schermata di abbinamento degli ordini di acquisto](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) una riga il cui stato è disabilitato è contrassegnata da una barratura e non può essere trascinata in un abbinamento. Se una riga non può essere abbinata, confronta il suo stato con l'elenco degli stati disabilitati del tipo di documento.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Riga di ordine di acquisto annullata mostrata con barratura"><figcaption><p>Una riga di ordine di acquisto con stato Canceled è mostrata barrata e non può essere abbinata. Identificatori e numeri sono nascosti.</p></figcaption></figure>

### **Come configurarla**

1. Fare clic sul campo **Stati di disabilitazione dell'OP** per aprire gli stati disponibili.
2. Selezionare le caselle di controllo degli stati che il processo esclude dal matching. Deselezionare una casella per rimuovere quello stato dalla selezione.

<figure><img src="../../../../../../.gitbook/assets/doc-type-options-0101-it.png" alt="Elenco «Stati di disabilitazione dell&#x27;OP» con undici stati e nessuna casella selezionata" width="290"><figcaption><p>Seleziona solo gli stati da escludere e conferma con «Applicare».</p></figcaption></figure>

3. Fare clic su **Applicare** per salvare la selezione per questo tipo di documento. Aprire il menu a discesa da solo non salva alcuna modifica.

**Stati disponibili**

Sono gli stati della riga dell'ordine di acquisto così come li fornisce il tuo ERP. Di norma vengono disabilitati gli stati che indicano che l'ordine non può più essere fatturato, come Annullato, Eliminato o Chiuso. Stati come Aperto o Parzialmente ricevuto restano normalmente abilitati, perché le fatture vengono abbinate proprio a queste righe.

* Annullato
* Eliminato
* Fatturato
* Aperto
* Parzialmente fatturati
* Parzialmente ricevuto
* Ricevuto
* Rifiutato
* Non approvato
* In sospeso
* Chiuso
