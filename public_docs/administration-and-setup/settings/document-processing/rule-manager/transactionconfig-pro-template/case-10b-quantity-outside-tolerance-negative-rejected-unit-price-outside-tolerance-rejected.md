# Geval 10b: Hoeveelheidstekort en eenheidsprijs buiten tolerantie, beide afgewezen

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, exportmapping en goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Zowel de hoeveelheid als de eenheidsprijs vallen buiten de tolerantie en geen van beide is goedgekeurd.

## Actie:

De voorbeeldmapping wijst de factuurgegevens af, past de waarden aan zodat deze overeenkomen met de inkooporder en koppelt, waar de exportmapping daarin voorziet, het verschil aan een debet- of creditnota.

## Voorbeeld:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Aangezien zowel de hoeveelheid (140 eenheden) als de eenheidsprijs ($33.00) buiten de aanvaardbare tolerantiegrenzen vallen en geen van beide is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Weiger de factuurgegevens:** De voorbeeldmapping accepteert de gefactureerde hoeveelheid of eenheidsprijs niet omdat deze afwijkt van de tolerantielimieten.
2. **De hoeveelheid aanpassen:** De voorbeeldmapping past de hoeveelheid aan zodat deze overeenkomt met de oorspronkelijke inkooporderhoeveelheid.
   * Adjusted Quantity = 150 units (from PO)
3. **De eenheidsprijs aanpassen:** De voorbeeldmapping past de eenheidsprijs aan zodat deze overeenkomt met de oorspronkelijke eenheidsprijs van de inkooporder.
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **Herbereken het totaalbedrag:** De voorbeeldmapping herberekent het totaalbedrag met behulp van de aangepaste hoeveelheid en eenheidsprijs:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **Het verschil koppelen:** Omdat het oorspronkelijke factuurtotaal hoger was dan het gecorrigeerde totaal, kan het te veel in rekening gebrachte bedrag worden gekoppeld aan een debet- of creditnota als de exportmapping daarin voorziet.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $4,620.00 - $4,500.00 = $120.00**
6. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde totaalbedrag van $4,500.00 en behandelt, waar gekoppeld, de te hoge $120,00 als debet- of creditnota.
