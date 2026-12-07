# Geval 14: Toeslagregel - Toeslag per eenheid buiten tolerantie (Goedgekeurd)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De toeslag per eenheid valt buiten de tolerantie, maar is goedgekeurd.

## Actie:

De voorbeeldmapping accepteert de kosten per eenheid en past de goedgekeurde kosten toe, waarbij de transactie dienovereenkomstig wordt verwerkt.

## Voorbeeld:

* **Purchase Order (PO):**
  * Charge Per Unit: $4.50
  * Quantity: 1,000 units
  * Total Charge Amount: $4,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.00 — 11.11% above the PO value, outside the configured ±5% tolerance; approved.
  * Quantity: 1,000 units
  * Total Charge Amount: $5,000.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±5%

Aangezien de kosten per eenheid ($5.00) buiten het aanvaardbare tolerantiebereik van 5% vallen, maar wel zijn goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Accepteer de goedgekeurde kosten per eenheid:** De voorbeeldmapping accepteert de gefactureerde kosten per eenheid van $5.00, aangezien deze zijn goedgekeurd ondanks het overschrijden van de tolerantielimiet.
2. **De transactie verwerken:** De voorbeeldmapping verwerkt de factuur met behulp van de goedgekeurde kosten per eenheid en de hoeveelheid:
   * **Total Charge Amount = Quantity × Approved Charge Per Unit**
   * **Total Charge Amount = 1,000 units × $5.00 = $5,000.00**
3. **De factuur afronden:** De voorbeeldmapping verwerkt de transactie met de goedgekeurde kosten, die het totale bedrag van $5,000.00 weerspiegelen.
