# Geval 15: Koptoeslag - Toeslag per eenheid buiten tolerantie (Afgewezen)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De headertoeslag per eenheid valt buiten de tolerantie en is niet goedgekeurd.

## Actie:

De voorbeeldmapping past de headertoeslag aan zodat deze overeenkomt met de inkooporder, verwerkt de transactie dienovereenkomstig en koppelt, voor zover de exportmapping dit voorziet, het verschil aan een debet- of creditnota.

## Voorbeeld:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $4.00
  * Quantity: 1,500 units
  * Total Header Charge Amount: $6,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $5.00 — 25% above the PO value, outside the configured ±5% tolerance; rejected.
  * Quantity: 1,500 units
  * Total Header Charge Amount: $7,500.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

Aangezien de headertoeslag per eenheid ($5.00) het aanvaardbare tolerantiebereik van 5% overschrijdt en niet is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Het gefactureerde koptoeslag per eenheid afwijzen:** De voorbeeldmapping accepteert het gefactureerde koptoeslag per eenheid van $5.00 niet omdat de afwijking de tolerantielimiet overschrijdt.
2. **Pas de kopkosten per eenheid aan:** De voorbeeldmapping past de kosten per eenheid aan zodat deze overeenkomen met de oorspronkelijke inkooporder of de goedgekeurde kosten per eenheid:
   * Adjusted Header Charge Per Unit = $4.00 (from PO)
3. **Het totale bedrag aan kopkosten opnieuw berekenen:** De voorbeeldmapping herberekent het totale bedrag aan kosten op basis van de aangepaste kosten per eenheid:
   * **Corrected Total Header Charge Amount = Quantity × Adjusted Header Charge Per Unit**
   * **Corrected Total Header Charge Amount = 1,500 units × $4.00 = $6,000.00**
4. **Het verschil mappen:** Omdat het oorspronkelijke factuurtotaal hoger was dan het gecorrigeerde totaal, kan het te veel in rekening gebrachte bedrag aan een debet- of creditnota worden gekoppeld als de exportmapping dit voorziet:
   * **Overcharged Amount = Original Invoice Total - Corrected Total Header Charge Amount**
   * **Overcharged Amount = $7,500.00 - $6,000.00 = $1,500.00**
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde totale bedrag van $6,000.00 en behandelt, waar dit is gemapt, de te veel gefactureerde $1,500.00 als debet- of creditnota.
