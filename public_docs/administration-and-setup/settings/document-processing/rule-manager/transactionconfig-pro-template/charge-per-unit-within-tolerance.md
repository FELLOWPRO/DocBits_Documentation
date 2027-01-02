# Geval 12, 13: Toeslagregel - Toeslag per eenheid binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De toeslag per eenheid op de factuur ligt binnen het aanvaardbare tolerantiebereik vergeleken met de inkooporder.

## Actie:

De voorbeeldmapping accepteert de toeslag per eenheid zoals gefactureerd en verwerkt de transactie zonder aanpassingen.

## Voorbeeld:

* **Inkooporder:**
  * Toeslag per eenheid: 5,00 USD
  * Hoeveelheid: 500 eenheden
  * Totale toeslag: 2.500,00 USD
* **Ontvangen factuur:**
  * Toeslag per eenheid: 5,10 USD — 2% boven de waarde op de inkooporder, binnen de ingestelde tolerantie van ±3%.
  * Hoeveelheid: 500 eenheden
  * Totale toeslag: 2.550,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de toeslag per eenheid: ±3%

Aangezien de toeslag per eenheid (5,10 USD) binnen het aanvaardbare tolerantiebereik van 3% valt in vergelijking met de inkooporder, doet de voorbeeldmapping het volgende:

1. **De toeslag per eenheid accepteren:** De voorbeeldmapping accepteert de gefactureerde toeslag per eenheid van 5,10 USD, aangezien deze binnen de gedefinieerde tolerantielimiet valt.
2. **De transactie verwerken:** De voorbeeldmapping verwerkt de factuur met de totale toeslag op basis van de gefactureerde toeslag per eenheid en de hoeveelheid:
   * **Totale toeslag = Hoeveelheid × Toeslag per eenheid**
   * **Totale toeslag = 500 eenheden × 5,10 USD = 2.550,00 USD**
3. **De factuur afronden:** De voorbeeldmapping verwerkt de transactie zonder enige aanpassingen en accepteert de factuur zoals deze is.
