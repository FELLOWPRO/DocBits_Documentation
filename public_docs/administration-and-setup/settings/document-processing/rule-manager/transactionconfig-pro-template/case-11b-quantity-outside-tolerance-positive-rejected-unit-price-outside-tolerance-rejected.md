# Geval 11b: Hoeveelheidsoverschot en eenheidsprijs buiten tolerantie, beide afgewezen

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, exportmapping en goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De hoeveelheid overschrijdt het aanvaardbare bereik (positief) en wordt afgewezen, en de eenheidsprijs valt ook buiten de tolerantie en wordt afgewezen.

## Actie:

De voorbeeldmapping past de hoeveelheid en de eenheidsprijs aan zodat deze overeenkomen met de goedgekeurde niveaus van de inkooporder, wijst eventuele excessen af en verwerkt de transactie.

## Voorbeeld:

* **Inkooporder:**
  * Hoeveelheid: 200 eenheden
  * Eenheidsprijs: 50,00 USD per eenheid
  * Totaalbedrag: 10.000,00 USD
* **Ontvangen factuur:**
  * Hoeveelheid: 220 eenheden — 10% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is afgewezen.
  * Eenheidsprijs: 55,00 USD per eenheid — 10% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±2%. De afwijking is afgewezen.
  * Totaalbedrag: 12.100,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de hoeveelheid: ±5%
  * Tolerantie voor de eenheidsprijs: ±2%

Aangezien zowel de hoeveelheid (220 eenheden) als de eenheidsprijs (55,00 USD) de aanvaardbare tolerantielimieten overschrijden en geen van beide is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Weiger de overtollige hoeveelheid:** De voorbeeldmapping accepteert de gefactureerde hoeveelheid van 220 eenheden niet en past deze aan zodat deze overeenkomt met de oorspronkelijke inkooporder.
   * Aangepaste hoeveelheid = 200 eenheden (volgens de inkooporder)
2. **De eenheidsprijs van de factuur afwijzen:** De voorbeeldmapping accepteert de gefactureerde eenheidsprijs van 55,00 USD niet en past deze aan zodat deze overeenkomt met de oorspronkelijke inkooporder.
   * Aangepaste eenheidsprijs = 50,00 USD per eenheid (volgens de inkooporder)
3. **Herbereken het totaalbedrag:** De voorbeeldmapping berekent het totaalbedrag met behulp van de aangepaste hoeveelheid en de eenheidsprijs:
   * **Gecorrigeerd totaalbedrag = Aangepaste hoeveelheid × Aangepaste eenheidsprijs**
   * **Gecorrigeerd totaalbedrag = 200 eenheden × 50,00 USD per eenheid = 10.000,00 USD**
4. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde totaalbedrag van 10.000,00 USD, waarbij de overtollige hoeveelheid en de hogere eenheidsprijs worden afgewezen.
