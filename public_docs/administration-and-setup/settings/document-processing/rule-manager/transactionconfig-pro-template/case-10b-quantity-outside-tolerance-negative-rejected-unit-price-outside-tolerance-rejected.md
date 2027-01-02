# Geval 10b: Hoeveelheidstekort en eenheidsprijs buiten tolerantie, beide afgewezen

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, exportmapping en goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Zowel de hoeveelheid als de eenheidsprijs vallen buiten de tolerantie en geen van beide is goedgekeurd.

## Actie:

De voorbeeldmapping wijst de factuurgegevens af, past de waarden aan zodat deze overeenkomen met de inkooporder en koppelt, waar de exportmapping daarin voorziet, het verschil aan een debet- of creditnota.

## Voorbeeld:

* **Inkooporder:**
  * Hoeveelheid: 150 eenheden
  * Eenheidsprijs: 30,00 USD per eenheid
  * Totaalbedrag: 4.500,00 USD
* **Ontvangen factuur:**
  * Hoeveelheid: 140 eenheden — 6,67% onder de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is afgewezen.
  * Eenheidsprijs: 33,00 USD per eenheid — 10% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±2%. De afwijking is afgewezen.
  * Totaalbedrag: 4.620,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de hoeveelheid: ±5%
  * Tolerantie voor de eenheidsprijs: ±2%

Aangezien zowel de hoeveelheid (140 eenheden) als de eenheidsprijs (33,00 USD) buiten de aanvaardbare tolerantiegrenzen vallen en geen van beide is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Weiger de factuurgegevens:** De voorbeeldmapping accepteert de gefactureerde hoeveelheid of eenheidsprijs niet omdat deze afwijkt van de tolerantielimieten.
2. **De hoeveelheid aanpassen:** De voorbeeldmapping past de hoeveelheid aan zodat deze overeenkomt met de oorspronkelijke inkooporderhoeveelheid.
   * Aangepaste hoeveelheid = 150 eenheden (volgens de inkooporder)
3. **De eenheidsprijs aanpassen:** De voorbeeldmapping past de eenheidsprijs aan zodat deze overeenkomt met de oorspronkelijke eenheidsprijs van de inkooporder.
   * Aangepaste eenheidsprijs = 30,00 USD per eenheid (volgens de inkooporder)
4. **Herbereken het totaalbedrag:** De voorbeeldmapping herberekent het totaalbedrag met behulp van de aangepaste hoeveelheid en eenheidsprijs:
   * **Gecorrigeerd totaalbedrag = Aangepaste hoeveelheid × Aangepaste eenheidsprijs**
   * **Gecorrigeerd totaalbedrag = 150 eenheden × 30,00 USD per eenheid = 4.500,00 USD**
5. **Het verschil koppelen:** Omdat het oorspronkelijke factuurtotaal hoger was dan het gecorrigeerde totaal, kan het te veel in rekening gebrachte bedrag worden gekoppeld aan een debet- of creditnota als de exportmapping daarin voorziet.
   * **Te veel gefactureerd bedrag = Oorspronkelijk factuurtotaal - Gecorrigeerd totaalbedrag**
   * **Te veel gefactureerd bedrag = 4.620,00 USD - 4.500,00 USD = 120,00 USD**
6. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde totaalbedrag van 4.500,00 USD en behandelt, waar gekoppeld, het te veel gefactureerde bedrag van 120,00 USD als debet- of creditnota.
