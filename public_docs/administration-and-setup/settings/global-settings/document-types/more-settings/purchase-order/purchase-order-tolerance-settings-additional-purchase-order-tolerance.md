# Aankooporder tolerantie-instellingen / Extra aankooporder tolerantie

Toleranties bepalen hoever een factuur mag afwijken van de inkooporder voordat DocBits een afwijking markeert. Kleine verschillen, bijvoorbeeld een afrondingsverschil in de eenheidsprijs of iets hogere vrachtkosten, kunnen dan zonder handmatig werk worden geaccepteerd. Deze pagina behandelt de toleranties die u in de instellingen van het documenttype opgeeft: **PO-tolerantie-instelling** (hoeveelheid en eenheidsprijs) en **Extra PO-tolerantie-instelling** (vracht, kosten en belasting).

## Wanneer deze toleranties gelden

Deze waarden worden gebruikt wanneer de schakelaar **PO-tolerantie-instelling** aan staat. In dat geval komen de toleranties voor eenheidsprijs en hoeveelheid uit de instellingen van het documenttype op deze pagina en niet uit de regelset. Anders geldt de tolerantie van de matchregels. Zie [Regels voor het matchen van inkooporders](purchase-order-matching-rules.md); daar staat ook een opmerking bij het regeldiagram wanneer de instellingen van het documenttype worden gebruikt.

## **Instelling om aankooporder-toleranties te configureren**

Ga naar **Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram (**Meer Instellingen**) op de kaart van het documenttype, open de sectie **Inkooporder** en zoek **PO-tolerantie-instelling**.

### **Hoe het werkt**

Wanneer ingeschakeld, kunt u met deze instelling toleranties voor **Hoeveelheid** en/of **Eenheidsprijs** definiëren. Deze toleranties kunnen worden ingesteld als percentage of als vaste waarde. Een factuur mag dan binnen het opgegeven tolerantiebereik van de inkooporder (PO) afwijken zonder als afwijking te worden gemarkeerd, wat flexibiliteit biedt en een soepele verwerking waarborgt.

{% hint style="info" %}
Toleranties werken in beide richtingen: de factuurwaarde mag binnen het toegestane bereik hoger of lager zijn dan de PO-waarde.
{% endhint %}

### **Instellen**

1. **Schakel de instelling in:**
   * Zet de PO-tolerantie-instelling aan met de schakelaar.
2. **Configureer de toleranties:**
   * Er verschijnen twee velden:
     * Eén veld voor het **tolerantiebedrag voor hoeveelheid**.
     * Eén veld voor het **tolerantiebedrag voor eenheidsprijs**.
   * Achter elk veld staat een dropdownmenu waarin u het tolerantietype selecteert:
     * **Percentage:** een percentage van de waarde op de inkooporder. De pagina accepteert een percentage van 1 tot 100 en toont een foutmelding daarbuiten.
     * **Waarde:** een vast bedrag waarmee de waarde mag afwijken. Bij de hoeveelheid is dat een aantal eenheden, bij de eenheidsprijs een bedrag in de valuta van de inkooporder.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-nl.png" alt="Het blok PO-tolerantie-instelling met tolerantie voor hoeveelheid en eenheidsprijs"><figcaption><p>Tolerantie voor hoeveelheid en eenheidsprijs, elk met een bedrag en een type (Percentage of Waarde).</p></figcaption></figure>

### **Voorbeeldscenario**

* Stel dat de **tolerantie voor eenheidsprijs** is ingesteld op **5%**.
* De inkooporder bevat twee regels:
  * **Regel 1:** eenheidsprijs = **5,00**
  * **Regel 2:** eenheidsprijs = **2,00**
* Op de factuur:
  * **Regel 1:** de eenheidsprijs is aangepast naar **4,80** (**binnen** de tolerantie van 5%).
  * **Regel 2:** de eenheidsprijs is aangepast naar **2,20** (**buiten** de tolerantie van 5%).
* **Resultaat:**
  * Regel 1 wordt **niet gemarkeerd** als afwijking omdat 4,80 binnen 5% van 5,00 ligt.
  * Regel 2 **wordt gemarkeerd** als afwijking omdat 2,20 de toegestane afwijking van 5% ten opzichte van 2,00 overschrijdt. De gebruiker moet nu actie ondernemen om de afwijking op te lossen voordat de factuur verder kan worden verwerkt.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Tabel met regels waarin hoeveelheden en eenheidsprijzen van PO en factuur worden vergeleken, met de tweede regel (2,00 tegenover 2,20) gemarkeerd"><figcaption><p>De tweede regel is gemarkeerd omdat 2,20 de tolerantie overschrijdt.</p></figcaption></figure>

## Instelling om extra aankooporder-toleranties te configureren

Ga naar **Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram (**Meer Instellingen**) op de kaart van het documenttype, open de sectie **Inkooporder** en zoek **Extra PO-tolerantie-instelling**.

### **Hoe het werkt**

Wanneer ingeschakeld, kunt u met deze instelling toleranties voor **Vracht**, **Kosten** en/of **Belasting** definiëren. Deze toleranties kunnen worden ingesteld als percentage of als vaste waarde, zodat facturen licht kunnen afwijken van de PO-waarden zonder als afwijking te worden gemarkeerd. Met bijvoorbeeld 5 % vrachttolerantie wordt een vrachtbedrag van 10,40 op de factuur geaccepteerd ten opzichte van 10,00 op de inkooporder, terwijl 10,60 wordt gemarkeerd.

{% hint style="info" %}
Net als de standaard tolerantie-instellingen gelden deze toleranties in beide richtingen.
{% endhint %}

### **Instellen**

1. **Schakel de instelling in:**
   * Zet de extra PO-tolerantie-instelling aan met de schakelaar.
2. **Configureer de toleranties:**
   * Er worden drie velden zichtbaar:
     * Telkens één veld voor het tolerantiebedrag voor **Vracht**, **Kosten** en **Belasting**.
   * Elk veld heeft een bijbehorend dropdownmenu waarin u het tolerantietype kiest:
     * **Percentage:** de tolerantie wordt als percentage gedefinieerd.
     * **Waarde:** de tolerantie wordt als vast bedrag gedefinieerd.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Extra PO-tolerantie-instelling ingeschakeld, met tolerantie voor vracht, kosten en belasting elk op 5 procent"><figcaption><p>Tolerantie voor vracht, kosten en belasting, elk op 5 procent.</p></figcaption></figure>
