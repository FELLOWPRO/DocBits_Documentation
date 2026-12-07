# Geval 12, 13: Koptoeslag - Toeslag per eenheid binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De headertoeslag per eenheid ligt binnen het aanvaardbare tolerantiebereik vergeleken met de inkooporder.

## Actie:

De voorbeeldmapping verwerkt de kopheffing zoals gefactureerd en past deze zonder aanpassingen toe.

## Voorbeeld:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $3.50
  * Quantity: 1,200 units
  * Total Header Charge Amount: $4,200.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.55 — 1.43% above the PO value, within the configured ±2% tolerance.
  * Quantity: 1,200 units
  * Total Header Charge Amount: $4,260.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±2%

Omdat de headerkosten per eenheid ($3.55) binnen het aanvaardbare tolerantiebereik van 2% vallen in vergelijking met de inkooporder, doet de voorbeeldmapping het volgende:

1. **Accepteer het koptoeslag per eenheid:** De voorbeeldmapping accepteert het gefactureerde koptoeslag per eenheid van $3.55, aangezien dit binnen de gedefinieerde tolerantielimiet valt.
2. **Verwerk de kopkosten:** De voorbeeldmapping verwerkt de factuur met het totale bedrag aan kopkosten, gebaseerd op de gefactureerde kosten per eenheid en hoeveelheid:
   * **Total Header Charge Amount = Quantity × Header Charge Per Unit**
   * **Total Header Charge Amount = 1,200 units × $3.55 = $4,260.00**
3. **De factuur voltooien:** De voorbeeldmapping verwerkt de transactie zonder enige aanpassingen en accepteert de factuur zoals deze is.
