# Geval 12, 13: Toeslagregel - Toeslag per eenheid binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Charge Per Unit op de factuur ligt binnen het aanvaardbare tolerantiebereik vergeleken met de inkooporder.

## Actie:

De voorbeeldmapping accepteert Charge Per Unit zoals gefactureerd en verwerkt de transactie zonder aanpassingen.

## Voorbeeld:

* **Purchase Order (PO):**
  * Charge Per Unit: $5.00
  * Quantity: 500 units
  * Total Charge Amount: $2,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.10 — 2% above the PO value, within the configured ±3% tolerance.
  * Quantity: 500 units
  * Total Charge Amount: $2,550.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±3%

Aangezien Charge Per Unit ($5.10) binnen het aanvaardbare tolerantiebereik van 3% valt in vergelijking met de inkooporder, doet de voorbeeldmapping het volgende:

1. **Accept the Charge Per Unit:** De voorbeeldmapping accepteert de gefactureerde Charge Per Unit van $5.10, aangezien deze binnen de gedefinieerde tolerantielimiet valt.
2. **Process the Transaction:** De voorbeeldmapping verwerkt de factuur met het Total Charge Amount op basis van de gefactureerde Charge Per Unit en Quantity:
   * **Total Charge Amount = Quantity × Charge Per Unit**
   * **Total Charge Amount = 500 units × $5.10 = $2,550.00**
3. **Finalize the Invoice:** De voorbeeldmapping verwerkt de transactie zonder enige aanpassingen en accepteert de factuur zoals deze is.
