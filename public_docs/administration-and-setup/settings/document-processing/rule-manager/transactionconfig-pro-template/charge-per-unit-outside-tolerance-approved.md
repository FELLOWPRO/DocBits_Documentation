# Geval 14: Koptoeslag - Toeslag per eenheid buiten tolerantie (Goedgekeurd)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De headertoeslag per eenheid valt buiten de tolerantie, maar is goedgekeurd.

## Actie:

De voorbeeldmapping verwerkt de goedgekeurde kosten per eenheid en past deze toe op de transactie.

## Voorbeeld:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $2.50
  * Quantity: 2,000 units
  * Total Header Charge Amount: $5,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.00 — 20% above the PO value, outside the configured ±5% tolerance; approved.
  * Quantity: 2,000 units
  * Total Header Charge Amount: $6,000.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

Aangezien de headertoeslag per eenheid ($3.00) het aanvaardbare tolerantiebereik van 5% overschrijdt, maar is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Accepteer het goedgekeurde koptoeslag per eenheid:** De voorbeeldmapping accepteert het gefactureerde koptoeslag per eenheid van $3.00, aangezien dit is goedgekeurd ondanks het overschrijden van de tolerantielimiet.
2. **Verwerk de koptoeslag:** De voorbeeldmapping verwerkt de factuur met behulp van de goedgekeurde toeslag per eenheid en de hoeveelheid:
   * **Total Header Charge Amount = Quantity × Approved Header Charge Per Unit**
   * **Total Header Charge Amount = 2,000 units × $3.00 = $6,000.00**
3. **De factuur afronden:** De voorbeeldmapping verwerkt de transactie met de goedgekeurde kosten, die het totale bedrag van $6,000.00 weerspiegelen.
