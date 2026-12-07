# Geval 10a: Hoeveelheidstekort afgewezen, eenheidsprijs binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, exportmapping en goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De hoeveelheid ligt onder het acceptabele bereik (negatieve tolerantie) en is niet goedgekeurd, hoewel de eenheidsprijs binnen de tolerantie valt.

## Actie:

De voorbeeldmapping past de hoeveelheid aan zodat deze overeenkomt met het goedgekeurde niveau, waardoor de eenheidsprijs consistent blijft. De transactie wordt dienovereenkomstig verwerkt.

## Voorbeeld:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $20.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $20.00 per unit (within tolerance)
  * Total Amount: $2,800.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Aangezien de hoeveelheid (140 eenheden) onder de aanvaardbare tolerantielimiet ligt (negatieve variantie van -6.67%) en niet is goedgekeurd, maar de eenheidsprijs ($20.00) binnen de tolerantie valt, doet de voorbeeldmapping het volgende:

1. **Weiger de lagere hoeveelheid:** De voorbeeldmapping accepteert de lagere hoeveelheid niet, omdat deze buiten het goedgekeurde tolerantiebereik ligt.
2. **De hoeveelheid aanpassen:** De voorbeeldmapping past de hoeveelheid aan zodat deze overeenkomt met het goedgekeurde niveau dat is opgegeven in de inkooporder.
   * Approved Quantity = 150 units (from PO)
3. **Handhaaf de eenheidsprijs:** De eenheidsprijs van $20.00 per eenheid valt binnen de tolerantie en blijft ongewijzigd.
4. **Het totale bedrag opnieuw berekenen:** De voorbeeldmapping berekent het totale bedrag met behulp van de goedgekeurde hoeveelheid en de geaccepteerde eenheidsprijs:
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 150 units × $20.00 per unit = $3,000.00**
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het aangepaste totaalbedrag van $3,000.00, wat de goedgekeurde hoeveelheid en eenheidsprijs weergeeft. Van de leverancier wordt verwacht dat hij de volledige goedgekeurde hoeveelheid factureert.
