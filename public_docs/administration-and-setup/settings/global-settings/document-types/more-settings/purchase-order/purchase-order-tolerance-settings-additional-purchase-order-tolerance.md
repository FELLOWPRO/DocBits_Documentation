# Impostazioni di tolleranza per gli ordini di acquisto / Ulteriore tolleranza per gli ordini di acqui

Le tolleranze stabiliscono di quanto una fattura può differire dall'ordine di acquisto prima che DocBits segnali una discrepanza. Piccole differenze, ad esempio una differenza di arrotondamento nel prezzo unitario o una spesa di trasporto leggermente più alta, possono essere accettate senza lavoro manuale. Questa pagina tratta le tolleranze che imposti nelle impostazioni del tipo di documento: **Impostazione della tolleranza PO** (quantità e prezzo unitario) e **Additional PO Tolerance Setting** (spese di trasporto, oneri e imposte).

## Quando si applicano queste tolleranze

Questi valori vengono usati quando l'interruttore **Impostazione della tolleranza PO** è attivo. In tal caso le tolleranze di prezzo unitario e quantità provengono dalle impostazioni del tipo di documento di questa pagina e non dal set di regole. In caso contrario si applica la tolleranza delle regole di abbinamento. Vedi [Regole di corrispondenza degli ordini di acquisto](purchase-order-matching-rules.md), dove sul diagramma delle regole compare anche una nota quando sono in uso le impostazioni del tipo di documento.

## **Impostazione per configurare le tolleranze degli ordini di acquisto**

Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**, seleziona l'icona a ingranaggio (**More Settings**) sulla scheda del tipo di documento, apri la sezione **Purchase Order** e trova **Impostazione della tolleranza PO**.

### **Come funziona**

Quando è abilitata, questa impostazione ti consente di definire tolleranze per **Quantity** e/o **Unit Price**. Queste tolleranze possono essere impostate come percentuale o come valore fisso. Ciò significa che una fattura può discostarsi dall'ordine di acquisto (PO) entro l'intervallo di tolleranza specificato senza essere segnalata come discrepanza, offrendo flessibilità e garantendo al contempo un'elaborazione senza interruzioni.

{% hint style="info" %}
Le tolleranze funzionano in entrambe le direzioni: il valore della fattura può essere superiore o inferiore al valore del PO entro l'intervallo consentito.
{% endhint %}

### **Configurazione**

1. **Abilita l'impostazione:**
   * Attiva PO Tolerance Setting utilizzando l'interruttore.
2. **Configura le tolleranze:**
   * Appariranno due campi:
     * Un campo per **Quantity Tolerance Amount**.
     * Un campo per **Unit Price Tolerance Amount**.
   * Accanto a ciascun campo c'è un menu a discesa in cui puoi selezionare il tipo di tolleranza:
     * **Percent:** una percentuale del valore dell'ordine di acquisto. La pagina accetta una percentuale da 1 a 100 e mostra un errore al di fuori di questo intervallo.
     * **Value:** un importo fisso di cui il valore può differire. Per la quantità si tratta di un numero di unità, per il prezzo unitario di un importo nella valuta dell'ordine di acquisto.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-it.png" alt="Tolleranza di 0,5 unità sulla quantità e dell’1 % sul prezzo unitario"><figcaption><p>In questo esempio, la quantità può variare di 0,5 unità. Per il prezzo unitario è ammesso uno scostamento dell’1 %.</p></figcaption></figure>

### **Scenario di esempio:**

* Supponiamo che la **Unit Price Tolerance** sia impostata al **5%**.
* L'ordine di acquisto include due righe:
  * **Line 1:** Unit Price = **5.00**
  * **Line 2:** Unit Price = **2.00**
* Sulla fattura:
  * **Line 1:** Il prezzo unitario è regolato a **4.80** (**all'interno** della tolleranza del 5%).
  * **Line 2:** Il prezzo unitario è regolato a **2.20** (**al di fuori** della tolleranza del 5%).
* **Outcome:**
  * La riga 1 **non viene segnalata** come discrepanza perché 4.80 è all'interno del 5% di 5.00.
  * La riga 2 **viene segnalata** come discrepanza perché 2.20 supera la deviazione consentita del 5% da 2.00. All'utente è ora richiesto di intervenire per risolvere la discrepanza prima che la fattura possa essere elaborata ulteriormente.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>La seconda riga è evidenziata perché 2.20 supera la tolleranza.</p></figcaption></figure>

## Impostazione per configurare le ulteriori impostazioni di tolleranza per gli ordini di acquisto

Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**, seleziona l'icona a ingranaggio (**More Settings**) sulla scheda del tipo di documento, apri la sezione **Purchase Order** e trova **Additional PO Tolerance Setting**.

### **Come funziona**

Quando è abilitata, questa impostazione ti consente di definire tolleranze per **Freight**, **Charges** e/o **Tax**. Queste tolleranze possono essere impostate come percentuale o come valore fisso, permettendo alle fatture di variare leggermente dai valori del PO senza essere segnalate come discrepanze. Con una tolleranza del 5 % sulle spese di trasporto, ad esempio, una spesa di trasporto di 10.40 sulla fattura viene accettata rispetto a 10.00 sull'ordine di acquisto, mentre 10.60 viene segnalato.

{% hint style="info" %}
Proprio come le impostazioni di tolleranza standard, queste tolleranze si applicano in entrambe le direzioni.
{% endhint %}

### **Configurazione**

1. **Abilita l'impostazione:**
   * Attiva Additional PO Tolerance Setting utilizzando l'interruttore.
2. **Configura le tolleranze:**
   * Diventeranno visibili tre campi:
     * Un campo ciascuno per gli importi di tolleranza per **Freight**, **Charges** e **Tax**.
   * Ogni campo ha un menu a discesa associato in cui puoi scegliere il tipo di tolleranza:
     * **Percent:** La tolleranza è definita come una percentuale.
     * **Value:** La tolleranza è definita come un importo fisso.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>Tolleranza su spese di trasporto, oneri e imposte, ciascuna impostata al 5 percento.</p></figcaption></figure>
