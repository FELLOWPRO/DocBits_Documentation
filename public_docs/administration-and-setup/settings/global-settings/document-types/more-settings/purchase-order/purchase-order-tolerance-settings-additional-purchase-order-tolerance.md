# Impostazioni di tolleranza per gli ordini di acquisto / Ulteriore tolleranza per gli ordini di acquisto

Le tolleranze stabiliscono di quanto una fattura può differire dall'ordine di acquisto prima che DocBits segnali una discrepanza. Piccole differenze, ad esempio un arrotondamento nel prezzo unitario o spese di trasporto leggermente più alte, possono così essere accettate senza lavoro manuale. Questa pagina descrive le tolleranze impostate nelle impostazioni del tipo di documento: **PO Tolerance Setting** (quantità e prezzo unitario) e **Additional PO Tolerance Setting** (spese di trasporto, costi e imposte).

## Quando si applicano queste tolleranze

Questi valori vengono usati quando l'interruttore **PO Tolerance Setting** è attivo. In tal caso le tolleranze di prezzo unitario e quantità derivano dalle impostazioni del tipo di documento di questa pagina e non dal set di regole. In caso contrario si applica la tolleranza delle regole di abbinamento. Vedi [Regole di Corrispondenza degli Ordini di Acquisto](purchase-order-matching-rules.md), dove sul diagramma delle regole compare anche una nota quando vengono usate le impostazioni del tipo di documento.

## **Impostazione per configurare le tolleranze degli ordini di acquisto**

Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**, seleziona l'icona a ingranaggio (**Altre impostazioni**) sulla scheda del tipo di documento, apri la sezione **Ordine di acquisto** e trova **PO Tolerance Setting**.

### **Come funziona**

Quando abilitata, questa impostazione consente di definire tolleranze per **Quantità** e/o **Prezzo unitario**. Queste tolleranze possono essere impostate sia come percentuale che come valore fisso. Ciò significa che una fattura può discostarsi dall'ordine di acquisto (PO) all'interno dell'intervallo di tolleranza specificato senza essere segnalata come una discrepanza, fornendo flessibilità pur garantendo un'elaborazione senza problemi.

{% hint style="info" %}
Le tolleranze funzionano in entrambe le direzioni: il valore della fattura può essere sia superiore che inferiore al valore del PO all'interno dell'intervallo consentito.
{% endhint %}

### **Configurazione**

* **Abilita l'impostazione:**
  * Attiva l'impostazione tolleranza PO utilizzando il pulsante di attivazione.
* **Configura le tolleranze:**
  * Appariranno due campi:
    * Un campo per l'**Importo della tolleranza sulla quantità**.
    * Un campo per l'**Importo della tolleranza sul prezzo unitario**.
  * Accanto a ciascun campo c'è un menu a discesa dove puoi selezionare il tipo di tolleranza:
    * **Percentuale:** una percentuale del valore dell'ordine di acquisto. La pagina accetta una percentuale da 1 a 100 e mostra un errore al di fuori di questo intervallo.
    * **Valore:** un importo fisso di cui il valore può differire. Per la quantità si tratta di un numero di unità, per il prezzo unitario di un importo nella valuta dell'ordine di acquisto.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-it.png" alt="Il blocco PO Tolerance Setting con la tolleranza di quantità e di prezzo unitario"><figcaption><p>Tolleranza di quantità e di prezzo unitario, ciascuna con un importo e un tipo (Percentuale o Valore).</p></figcaption></figure>

### **Scenario di esempio:**

* Supponiamo che la **Tolleranza sul prezzo unitario** sia impostata al **5%**.
* L'ordine di acquisto include due righe:
  * **Riga 1:** Prezzo unitario = **5,00**
  * **Riga 2:** Prezzo unitario = **2,00**
* Sulla fattura:
  * **Riga 1:** Il prezzo unitario è stato regolato a **4,80** (**all'interno** della tolleranza del 5%).
  * **Riga 2:** Il prezzo unitario è stato regolato a **2,20** (**fuori** dalla tolleranza del 5%).
* **Risultato:**
  * La riga 1 **non è segnalata** come una discrepanza perché 4,80 è all'interno del 5% di 5,00.
  * La riga 2 **è segnalata** come una discrepanza perché 2,20 supera la deviazione consentita del 5% da 2,00. L'utente è ora tenuto a prendere provvedimenti per risolvere la discrepanza prima che la fattura possa essere elaborata ulteriormente.

<figure><img src="../../../../../../.gitbook/assets/docbits_po_tolerance_mismatch_example_it.jpg" alt="Tabella delle righe che confronta quantità e prezzi unitari di PO e fattura, con la seconda riga (2,00 contro 2,20) evidenziata"><figcaption><p>La seconda riga è evidenziata perché 2,20 supera la tolleranza.</p></figcaption></figure>

## Impostazione per configurare le ulteriori impostazioni di tolleranza per gli ordini di acquisto

Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**, seleziona l'icona a ingranaggio (**Altre impostazioni**) sulla scheda del tipo di documento, apri la sezione **Ordine di acquisto** e trova **Additional PO Tolerance Setting**.

### **Come funziona**

Quando abilitata, questa impostazione consente di definire tolleranze per **Spese di trasporto**, **Costi** e/o **Tasse**. Queste tolleranze possono essere impostate sia come percentuale che come valore fisso, consentendo alle fatture di variare leggermente dai valori del PO senza essere segnalate come discrepanze. Con una tolleranza del 5 % sulle spese di trasporto, ad esempio, vengono accettate spese di trasporto di 10,40 sulla fattura rispetto a 10,00 sull'ordine di acquisto, mentre 10,60 viene segnalato.

{% hint style="info" %}
Proprio come le impostazioni di tolleranza standard, queste tolleranze si applicano in entrambe le direzioni.
{% endhint %}

### **Configurazione**

* **Abilita l'impostazione:**
  * Attiva l'impostazione aggiuntiva di tolleranza PO utilizzando il pulsante di attivazione.
* **Configura le tolleranze:**
  * Diventeranno visibili tre campi:
    * Un campo ciascuno per gli importi di tolleranza per **Spese di trasporto**, **Costi** e **Tasse**.
  * Ogni campo ha un menu a discesa associato dove puoi scegliere il tipo di tolleranza:
    * **Percentuale:** La tolleranza è definita come una percentuale.
    * **Valore:** La tolleranza è definita come un importo fisso.

<figure><img src="../../../../../../.gitbook/assets/docbits_approval.png" alt="Impostazione aggiuntiva di tolleranza PO attivata, con tolleranza su spese di trasporto, costi e tasse impostata al 5 percento"><figcaption><p>Tolleranza su spese di trasporto, costi e tasse, ciascuna impostata al 5 percento.</p></figcaption></figure>
