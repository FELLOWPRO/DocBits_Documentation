# Geval 14: Toeslagregel - Toeslag per eenheid buiten tolerantie (Goedgekeurd)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De toeslag per eenheid valt buiten de tolerantie, maar is goedgekeurd.

## Actie:

De voorbeeldmapping accepteert de kosten per eenheid en past de goedgekeurde kosten toe, waarbij de transactie dienovereenkomstig wordt verwerkt.

## Voorbeeld:

* **Inkooporder:**
  * Toeslag per eenheid: 4,50 USD
  * Hoeveelheid: 1.000 eenheden
  * Totale toeslag: 4.500,00 USD
* **Ontvangen factuur:**
  * Toeslag per eenheid: 5,00 USD — 11,11% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is goedgekeurd.
  * Hoeveelheid: 1.000 eenheden
  * Totale toeslag: 5.000,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de toeslag per eenheid: ±5%

Aangezien de kosten per eenheid (5,00 USD) buiten het aanvaardbare tolerantiebereik van 5% vallen, maar wel zijn goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Accepteer de goedgekeurde kosten per eenheid:** De voorbeeldmapping accepteert de gefactureerde kosten per eenheid van 5,00 USD, aangezien deze zijn goedgekeurd ondanks het overschrijden van de tolerantielimiet.
2. **De transactie verwerken:** De voorbeeldmapping verwerkt de factuur met behulp van de goedgekeurde kosten per eenheid en de hoeveelheid:
   * **Totale toeslag = Hoeveelheid × Goedgekeurde toeslag per eenheid**
   * **Totale toeslag = 1.000 eenheden × 5,00 USD = 5.000,00 USD**
3. **De factuur afronden:** De voorbeeldmapping verwerkt de transactie met de goedgekeurde kosten, die het totale bedrag van 5.000,00 USD weerspiegelen.
