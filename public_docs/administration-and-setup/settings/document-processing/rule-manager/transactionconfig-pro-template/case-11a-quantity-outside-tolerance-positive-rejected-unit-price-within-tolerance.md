# Geval 11a: Hoeveelheidsoverschot afgewezen, eenheidsprijs binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, exportmapping en goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Het aantal op de factuur overschrijdt het aanvaardbare bereik (positief) en wordt afgewezen, maar de eenheidsprijs valt binnen de tolerantie.

## Actie:

De voorbeeldmapping past de hoeveelheid aan tot het goedgekeurde niveau, handhaaft de eenheidsprijs en verwerkt de transactie. Elke overtollige hoeveelheid wordt afgewezen en niet gefactureerd.

## Voorbeeld:

* **Inkooporder:**
  * Hoeveelheid: 100 eenheden
  * Eenheidsprijs: 8,00 USD per eenheid
  * Totaalbedrag: 800,00 USD
* **Ontvangen factuur:**
  * Hoeveelheid: 110 eenheden — 10% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is afgewezen.
  * Eenheidsprijs: 8,00 USD per eenheid (binnen de tolerantie)
  * Totaalbedrag: 880,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de hoeveelheid: ±5%
  * Tolerantie voor de eenheidsprijs: ±2%

Aangezien de hoeveelheid (110 eenheden) de aanvaardbare tolerantielimiet overschrijdt (positieve variantie van 10%) en niet is goedgekeurd, maar de eenheidsprijs (8,00 USD) binnen de tolerantie valt, doet de voorbeeldmapping het volgende:

1. **De overtollige hoeveelheid afwijzen:** De voorbeeldmapping wijst de hoeveelheid af die het goedgekeurde tolerantieniveau overschrijdt.
2. **De hoeveelheid aanpassen:** De voorbeeldmapping past de hoeveelheid aan zodat deze overeenkomt met het goedgekeurde niveau dat is opgegeven in de inkooporder.
   * Goedgekeurde hoeveelheid = 100 eenheden (volgens de inkooporder)
3. **Handhaaf de eenheidsprijs:** De eenheidsprijs van 8,00 USD per eenheid valt binnen de tolerantie en blijft ongewijzigd.
4. **Het totale bedrag opnieuw berekenen:** De voorbeeldmapping berekent het totale bedrag met behulp van de goedgekeurde hoeveelheid en de geaccepteerde eenheidsprijs:
   * **Totaalbedrag = Goedgekeurde hoeveelheid × Eenheidsprijs**
   * **Totaalbedrag = 100 eenheden × 8,00 USD per eenheid = 800,00 USD**
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het aangepaste totaalbedrag van 800,00 USD, waarbij alleen de goedgekeurde hoeveelheid en eenheidsprijs worden weergegeven. De overtollige hoeveelheid van 10 eenheden wordt afgewezen en niet gefactureerd.
