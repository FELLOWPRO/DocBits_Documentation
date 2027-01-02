# Geval 7: hoeveelheid binnen tolerantie, eenheidsprijs buiten tolerantie (positieve afwijking afgewezen)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De hoeveelheid valt binnen de tolerantie, maar de eenheidsprijs overschrijdt het aanvaardbare bereik (positieve tolerantie) en wordt niet goedgekeurd.

## Actie:

De voorbeeldmapping wijst de eenheidsprijs van de factuur af, past deze aan zodat deze overeenkomt met de inkooporder en koppelt, als de exportmapping dit voorziet, het te veel gefactureerde bedrag aan een debet- of creditnota.

## Voorbeeld:

* **Inkooporder:**
  * Hoeveelheid: 200 eenheden
  * Eenheidsprijs: 15,00 USD per eenheid
  * Totaalbedrag: 3.000,00 USD
* **Ontvangen factuur:**
  * Hoeveelheid: 198 eenheden — 1% onder de waarde op de inkooporder, binnen de ingestelde tolerantie van ±2%.
  * Eenheidsprijs: 17,00 USD per eenheid — 13,33% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±1%. De afwijking is afgewezen.
  * Totaalbedrag: 3.366,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de hoeveelheid: ±2%
  * Tolerantie voor de eenheidsprijs: ±1%

Omdat de hoeveelheid (198 eenheden) binnen het aanvaardbare tolerantiebereik valt, maar de eenheidsprijs (17,00 USD) de aanvaardbare tolerantie overschrijdt en niet is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **De gefactureerde eenheidsprijs afwijzen:** De voorbeeldmapping accepteert de gefactureerde eenheidsprijs van 17,00 USD niet.
2. **De eenheidsprijs aanpassen:** De voorbeeldmapping past de eenheidsprijs aan zodat deze overeenkomt met de oorspronkelijke eenheidsprijs van de inkooporder.
   * Aangepaste eenheidsprijs = 15,00 USD (volgens de inkooporder)
3. **Het gecorrigeerde totaalbedrag berekenen:** Met de aangepaste eenheidsprijs berekent de voorbeeldmapping het totaalbedrag opnieuw.
   * **Gecorrigeerd totaalbedrag = Hoeveelheid × Aangepaste eenheidsprijs**
   * **Gecorrigeerd totaalbedrag = 198 eenheden × 15,00 USD per eenheid = 2.970,00 USD**
4. **Het verschil mappen:** Als de exportmapping dit voorziet, kan het te veel gefactureerde bedrag aan een debet- of creditnota worden gekoppeld.
   * **Te veel gefactureerd bedrag = Oorspronkelijk factuurtotaal - Gecorrigeerd totaalbedrag**
   * **Te veel gefactureerd bedrag = 3.366,00 USD - 2.970,00 USD = 396,00 USD**
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde totaalbedrag van 2.970,00 USD en behandelt, waar dit is gemapt, de te veel gefactureerde 396,00 USD als debet- of creditnota.
