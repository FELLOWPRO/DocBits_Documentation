# Aankooporder tolerantie-instellingen / Extra aankooporder tolerantie

Toleranties bepalen hoever een factuur mag afwijken van de inkooporder voordat DocBits een afwijking markeert. Kleine verschillen, bijvoorbeeld een afrondingsverschil in de eenheidsprijs of iets hogere vrachtkosten, kunnen dan zonder handmatig werk worden geaccepteerd. Deze pagina behandelt de toleranties die u in de instellingen van het documenttype opgeeft: **PO-tolerantie-instelling** (hoeveelheid en eenheidsprijs) en **Additional PO Tolerance Setting** (vracht, kosten en belasting).

## Wanneer deze toleranties gelden

Deze waarden worden gebruikt wanneer de schakelaar **PO-tolerantie-instelling** aan staat. In dat geval komen de toleranties voor eenheidsprijs en hoeveelheid uit de instellingen van het documenttype op deze pagina en niet uit de regelset. Anders geldt de tolerantie van de matchingregels. Zie [Regels voor het matchen van inkooporders](purchase-order-matching-rules.md), die ook een opmerking bij het regeldiagram toont wanneer de instellingen van het documenttype worden gebruikt.

## **Instelling om aankooporder-toleranties te configureren**

Ga naar **Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram (**More Settings**) op de kaart van het documenttype, open de sectie **Purchase Order** en zoek **PO-tolerantie-instelling**.

### **Hoe het werkt**

Wanneer ingeschakeld, kunt u met deze instelling toleranties voor **Quantity** en/of **Unit Price** definiëren. Deze toleranties kunnen worden ingesteld als percentage of als vaste waarde. Een factuur mag dan binnen het opgegeven tolerantiebereik van de inkooporder (PO) afwijken zonder als afwijking te worden gemarkeerd, wat flexibiliteit biedt en een soepele verwerking waarborgt.

{% hint style="info" %}
Toleranties werken in beide richtingen: de factuurwaarde mag binnen het toegestane bereik hoger of lager zijn dan de PO-waarde.
{% endhint %}

### **Instellen**

1. **Schakel de instelling in:**
   * Schakel de PO-tolerantie-instelling in.
2. **Configureer de toleranties:**
   * Er verschijnen twee velden:
     * Eén veld voor **Quantity Tolerance Amount**.
     * Eén veld voor **Unit Price Tolerance Amount**.
   * Achter elk veld staat een dropdownmenu waarin u het tolerantietype selecteert:
     * **Percent:** een percentage van de waarde op de inkooporder. De pagina accepteert een percentage van 1 tot 100 en toont een foutmelding daarbuiten.
     * **Value:** een vast bedrag waarmee de waarde mag afwijken. Bij de hoeveelheid is dat een aantal eenheden, bij de eenheidsprijs een bedrag in de valuta van de inkooporder.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-nl.png" alt="PO-tolerantie van 0,5 eenheid voor de hoeveelheid en 1% voor de eenheidsprijs"><figcaption><p>Voor de hoeveelheid geldt hier een vaste marge van 0,5 eenheid. Voor de eenheidsprijs geldt een marge van 1%.</p></figcaption></figure>

### **Voorbeeldscenario:**

* Stel dat de **tolerantie voor eenheidsprijs** is ingesteld op **5%**.
* De inkooporder bevat twee regels:
  * **Line 1:** Unit Price = **5.00**
  * **Line 2:** Unit Price = **2.00**
* Op de factuur:
  * **Line 1:** de eenheidsprijs is aangepast naar **4.80** (**binnen** de tolerantie van 5%).
  * **Line 2:** de eenheidsprijs is aangepast naar **2.20** (**buiten** de tolerantie van 5%).
* **Outcome:**
  * Line 1 wordt **niet gemarkeerd** als afwijking omdat 4.80 binnen 5% van 5.00 ligt.
  * Line 2 **wordt gemarkeerd** als afwijking omdat 2.20 de toegestane afwijking van 5% ten opzichte van 2.00 overschrijdt. De gebruiker moet nu actie ondernemen om de afwijking op te lossen voordat de factuur verder kan worden verwerkt.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>De tweede regel is gemarkeerd omdat 2.20 de tolerantie overschrijdt.</p></figcaption></figure>

## Instelling om extra aankooporder-toleranties te configureren

Ga naar **Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram (**More Settings**) op de kaart van het documenttype, open de sectie **Purchase Order** en zoek **Additional PO Tolerance Setting**.

### **Hoe het werkt**

Wanneer ingeschakeld, kunt u met deze instelling toleranties voor **Freight**, **Charges** en/of **Tax** definiëren. Deze toleranties kunnen worden ingesteld als percentage of als vaste waarde, zodat facturen licht kunnen afwijken van de PO-waarden zonder als afwijking te worden gemarkeerd. Met bijvoorbeeld 5 % vrachttolerantie wordt een vrachtbedrag van 10.40 op de factuur geaccepteerd ten opzichte van 10.00 op de inkooporder, terwijl 10.60 wordt gemarkeerd.

{% hint style="info" %}
Net als de standaard tolerantie-instellingen gelden deze toleranties in beide richtingen.
{% endhint %}

### **Instellen**

1. **Schakel de instelling in:**
   * Zet de Additional PO Tolerance Setting aan met de schakelaar.
2. **Configureer de toleranties:**
   * Er worden drie velden zichtbaar:
     * Telkens één veld voor het tolerantiebedrag voor **Freight**, **Charges** en **Tax**.
   * Elk veld heeft een bijbehorend dropdownmenu waarin u het tolerantietype kiest:
     * **Percent:** de tolerantie wordt als percentage gedefinieerd.
     * **Value:** de tolerantie wordt als vast bedrag gedefinieerd.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>Tolerantie voor vracht, kosten en belasting, elk op 5 procent.</p></figcaption></figure>
