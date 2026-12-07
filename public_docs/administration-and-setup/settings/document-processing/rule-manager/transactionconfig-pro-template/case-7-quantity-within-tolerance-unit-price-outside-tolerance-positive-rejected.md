# Geval 7: hoeveelheid binnen tolerantie, eenheidsprijs buiten tolerantie (positieve afwijking afgewezen)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De hoeveelheid valt binnen de tolerantie, maar de eenheidsprijs overschrijdt het aanvaardbare bereik (positieve tolerantie) en wordt niet goedgekeurd.

## Actie:

De voorbeeldmapping wijst de eenheidsprijs van de factuur af, past deze aan zodat deze overeenkomt met de inkooporder en koppelt, als de exportmapping dit voorziet, het te veel gefactureerde bedrag aan een debet- of creditnota.

## Voorbeeld:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $15.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 198 units — 1% below the PO value, within the configured ±2% tolerance.
  * Unit Price: $17.00 per unit — 13.33% above the PO value, outside the configured ±1% tolerance; rejected.
  * Total Amount: $3,366.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±2%
  * Unit Price Tolerance: ±1%

Omdat de hoeveelheid (198 eenheden) binnen het aanvaardbare tolerantiebereik valt, maar de eenheidsprijs ($17.00) de aanvaardbare tolerantie overschrijdt en niet is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **De gefactureerde eenheidsprijs afwijzen:** De voorbeeldmapping accepteert de gefactureerde eenheidsprijs van $17.00 niet.
2. **De eenheidsprijs aanpassen:** De voorbeeldmapping past de eenheidsprijs aan zodat deze overeenkomt met de oorspronkelijke eenheidsprijs van de inkooporder.
   * Adjusted Unit Price = $15.00 (from PO)
3. **Het gecorrigeerde totaalbedrag berekenen:** Met de aangepaste eenheidsprijs berekent de voorbeeldmapping het totaalbedrag opnieuw.
   * **Corrected Total Amount = Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 198 units × $15.00 per unit = $2,970.00**
4. **Het verschil mappen:** Als de exportmapping dit voorziet, kan het te veel gefactureerde bedrag aan een debet- of creditnota worden gekoppeld.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $3,366.00 - $2,970.00 = $396.00**
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde totaalbedrag van $2,970.00 en behandelt, waar dit is gemapt, de te veel gefactureerde $396.00 als debet- of creditnota.
