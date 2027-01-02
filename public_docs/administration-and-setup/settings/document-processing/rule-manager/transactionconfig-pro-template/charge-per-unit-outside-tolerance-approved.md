# Geval 14: Koptoeslag - Toeslag per eenheid buiten tolerantie (Goedgekeurd)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De headertoeslag per eenheid valt buiten de tolerantie, maar is goedgekeurd.

## Actie:

De voorbeeldmapping verwerkt de goedgekeurde kosten per eenheid en past deze toe op de transactie.

## Voorbeeld:

* **Inkooporder:**
  * Koptoeslag per eenheid: 2,50 USD
  * Hoeveelheid: 2.000 eenheden
  * Totale koptoeslag: 5.000,00 USD
* **Ontvangen factuur:**
  * Koptoeslag per eenheid: 3,00 USD — 20% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is goedgekeurd.
  * Hoeveelheid: 2.000 eenheden
  * Totale koptoeslag: 6.000,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de koptoeslag per eenheid: ±5%

Aangezien de headertoeslag per eenheid (3,00 USD) het aanvaardbare tolerantiebereik van 5% overschrijdt, maar is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Accepteer het goedgekeurde koptoeslag per eenheid:** De voorbeeldmapping accepteert het gefactureerde koptoeslag per eenheid van 3,00 USD, aangezien dit is goedgekeurd ondanks het overschrijden van de tolerantielimiet.
2. **Verwerk de koptoeslag:** De voorbeeldmapping verwerkt de factuur met behulp van de goedgekeurde toeslag per eenheid en de hoeveelheid:
   * **Totale koptoeslag = Hoeveelheid × Goedgekeurde koptoeslag per eenheid**
   * **Totale koptoeslag = 2.000 eenheden × 3,00 USD = 6.000,00 USD**
3. **De factuur afronden:** De voorbeeldmapping verwerkt de transactie met de goedgekeurde kosten, die het totale bedrag van 6.000,00 USD weerspiegelen.
