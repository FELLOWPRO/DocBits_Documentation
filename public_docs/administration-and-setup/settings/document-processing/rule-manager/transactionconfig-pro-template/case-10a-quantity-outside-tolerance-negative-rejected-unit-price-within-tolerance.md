# Geval 10a: Hoeveelheidstekort afgewezen, eenheidsprijs binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, exportmapping en goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De hoeveelheid ligt onder het acceptabele bereik (negatieve tolerantie) en is niet goedgekeurd, hoewel de eenheidsprijs binnen de tolerantie valt.

## Actie:

De voorbeeldmapping past de hoeveelheid aan zodat deze overeenkomt met het goedgekeurde niveau, waardoor de eenheidsprijs consistent blijft. De transactie wordt dienovereenkomstig verwerkt.

## Voorbeeld:

* **Inkooporder:**
  * Hoeveelheid: 150 eenheden
  * Eenheidsprijs: 20,00 USD per eenheid
  * Totaalbedrag: 3.000,00 USD
* **Ontvangen factuur:**
  * Hoeveelheid: 140 eenheden — 6,67% onder de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is afgewezen.
  * Eenheidsprijs: 20,00 USD per eenheid (binnen de tolerantie)
  * Totaalbedrag: 2.800,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de hoeveelheid: ±5%
  * Tolerantie voor de eenheidsprijs: ±2%

Aangezien de hoeveelheid (140 eenheden) onder de aanvaardbare tolerantielimiet ligt (negatieve variantie van -6,67%) en niet is goedgekeurd, maar de eenheidsprijs (20,00 USD) binnen de tolerantie valt, doet de voorbeeldmapping het volgende:

1. **Weiger de lagere hoeveelheid:** De voorbeeldmapping accepteert de lagere hoeveelheid niet, omdat deze buiten het goedgekeurde tolerantiebereik ligt.
2. **De hoeveelheid aanpassen:** De voorbeeldmapping past de hoeveelheid aan zodat deze overeenkomt met het goedgekeurde niveau dat is opgegeven in de inkooporder.
   * Goedgekeurde hoeveelheid = 150 eenheden (volgens de inkooporder)
3. **Handhaaf de eenheidsprijs:** De eenheidsprijs van 20,00 USD per eenheid valt binnen de tolerantie en blijft ongewijzigd.
4. **Het totale bedrag opnieuw berekenen:** De voorbeeldmapping berekent het totale bedrag met behulp van de goedgekeurde hoeveelheid en de geaccepteerde eenheidsprijs:
   * **Totaalbedrag = Goedgekeurde hoeveelheid × Eenheidsprijs**
   * **Totaalbedrag = 150 eenheden × 20,00 USD per eenheid = 3.000,00 USD**
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het aangepaste totaalbedrag van 3.000,00 USD, wat de goedgekeurde hoeveelheid en eenheidsprijs weergeeft. Van de leverancier wordt verwacht dat hij de volledige goedgekeurde hoeveelheid factureert.
