# Geval 11a: Hoeveelheidsoverschot afgewezen, eenheidsprijs binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, exportmapping en goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Het aantal op de factuur overschrijdt het aanvaardbare bereik (positief) en wordt afgewezen, maar de eenheidsprijs valt binnen de tolerantie.

## Actie:

De voorbeeldmapping past de hoeveelheid aan tot het goedgekeurde niveau, handhaaft de eenheidsprijs en verwerkt de transactie. Elke overtollige hoeveelheid wordt afgewezen en niet gefactureerd.

## Voorbeeld:

* **Purchase Order (PO):**
  * Quantity: 100 units
  * Unit Price: $8.00 per unit
  * Total Amount: $800.00
* **Invoice Received:**
  * Quantity: 110 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $8.00 per unit (within tolerance)
  * Total Amount: $880.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Aangezien de hoeveelheid (110 eenheden) de aanvaardbare tolerantielimiet overschrijdt (positieve variantie van 10%) en niet is goedgekeurd, maar de eenheidsprijs ($8.00) binnen de tolerantie valt, doet de voorbeeldmapping het volgende:

1. **De overtollige hoeveelheid afwijzen:** De voorbeeldmapping wijst de hoeveelheid af die het goedgekeurde tolerantieniveau overschrijdt.
2. **De hoeveelheid aanpassen:** De voorbeeldmapping past de hoeveelheid aan zodat deze overeenkomt met het goedgekeurde niveau dat is opgegeven in de inkooporder.
   * Approved Quantity = 100 units (from PO)
3. **Handhaaf de eenheidsprijs:** De eenheidsprijs van $8.00 per eenheid valt binnen de tolerantie en blijft ongewijzigd.
4. **Het totale bedrag opnieuw berekenen:** De voorbeeldmapping berekent het totale bedrag met behulp van de goedgekeurde hoeveelheid en de geaccepteerde eenheidsprijs:
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 100 units × $8.00 per unit = $800.00**
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het aangepaste totaalbedrag van $800.00, waarbij alleen de goedgekeurde hoeveelheid en eenheidsprijs worden weergegeven. De overtollige hoeveelheid van 10 eenheden wordt afgewezen en niet gefactureerd.
