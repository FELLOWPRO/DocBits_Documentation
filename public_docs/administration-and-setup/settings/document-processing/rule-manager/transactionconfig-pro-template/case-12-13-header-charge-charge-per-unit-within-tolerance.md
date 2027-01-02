# Geval 12, 13: Koptoeslag - Toeslag per eenheid binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De headertoeslag per eenheid ligt binnen het aanvaardbare tolerantiebereik vergeleken met de inkooporder.

## Actie:

De voorbeeldmapping verwerkt de kopheffing zoals gefactureerd en past deze zonder aanpassingen toe.

## Voorbeeld:

* **Inkooporder:**
  * Koptoeslag per eenheid: 3,50 USD
  * Hoeveelheid: 1.200 eenheden
  * Totale koptoeslag: 4.200,00 USD
* **Ontvangen factuur:**
  * Koptoeslag per eenheid: 3,55 USD — 1,43% boven de waarde op de inkooporder, binnen de ingestelde tolerantie van ±2%.
  * Hoeveelheid: 1.200 eenheden
  * Totale koptoeslag: 4.260,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de koptoeslag per eenheid: ±2%

Omdat de headerkosten per eenheid (3,55 USD) binnen het aanvaardbare tolerantiebereik van 2% vallen in vergelijking met de inkooporder, doet de voorbeeldmapping het volgende:

1. **Accepteer het koptoeslag per eenheid:** De voorbeeldmapping accepteert het gefactureerde koptoeslag per eenheid van 3,55 USD, aangezien dit binnen de gedefinieerde tolerantielimiet valt.
2. **Verwerk de kopkosten:** De voorbeeldmapping verwerkt de factuur met het totale bedrag aan kopkosten, gebaseerd op de gefactureerde kosten per eenheid en hoeveelheid:
   * **Totale koptoeslag = Hoeveelheid × Koptoeslag per eenheid**
   * **Totale koptoeslag = 1.200 eenheden × 3,55 USD = 4.260,00 USD**
3. **De factuur voltooien:** De voorbeeldmapping verwerkt de transactie zonder enige aanpassingen en accepteert de factuur zoals deze is.
