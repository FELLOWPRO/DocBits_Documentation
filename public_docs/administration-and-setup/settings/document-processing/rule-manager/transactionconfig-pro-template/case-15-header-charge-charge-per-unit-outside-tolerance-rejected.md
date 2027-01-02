# Geval 15: Koptoeslag - Toeslag per eenheid buiten tolerantie (Afgewezen)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

De headertoeslag per eenheid valt buiten de tolerantie en is niet goedgekeurd.

## Actie:

De voorbeeldmapping past de headertoeslag aan zodat deze overeenkomt met de inkooporder, verwerkt de transactie dienovereenkomstig en koppelt, voor zover de exportmapping dit voorziet, het verschil aan een debet- of creditnota.

## Voorbeeld:

* **Inkooporder:**
  * Koptoeslag per eenheid: 4,00 USD
  * Hoeveelheid: 1.500 eenheden
  * Totale koptoeslag: 6.000,00 USD
* **Ontvangen factuur:**
  * Koptoeslag per eenheid: 5,00 USD — 25% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is afgewezen.
  * Hoeveelheid: 1.500 eenheden
  * Totale koptoeslag: 7.500,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de koptoeslag per eenheid: ±5%

Aangezien de headertoeslag per eenheid (5,00 USD) het aanvaardbare tolerantiebereik van 5% overschrijdt en niet is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Het gefactureerde koptoeslag per eenheid afwijzen:** De voorbeeldmapping accepteert het gefactureerde koptoeslag per eenheid van 5,00 USD niet omdat de afwijking de tolerantielimiet overschrijdt.
2. **Pas de kopkosten per eenheid aan:** De voorbeeldmapping past de kosten per eenheid aan zodat deze overeenkomen met de oorspronkelijke inkooporder of de goedgekeurde kosten per eenheid:
   * Aangepaste koptoeslag per eenheid = 4,00 USD (volgens de inkooporder)
3. **Het totale bedrag aan kopkosten opnieuw berekenen:** De voorbeeldmapping herberekent het totale bedrag aan kosten op basis van de aangepaste kosten per eenheid:
   * **Gecorrigeerde totale koptoeslag = Hoeveelheid × Aangepaste koptoeslag per eenheid**
   * **Gecorrigeerde totale koptoeslag = 1.500 eenheden × 4,00 USD = 6.000,00 USD**
4. **Het verschil mappen:** Omdat het oorspronkelijke factuurtotaal hoger was dan het gecorrigeerde totaal, kan het te veel in rekening gebrachte bedrag aan een debet- of creditnota worden gekoppeld als de exportmapping dit voorziet:
   * **Te veel gefactureerd bedrag = Oorspronkelijk factuurtotaal - Gecorrigeerde totale koptoeslag**
   * **Te veel gefactureerd bedrag = 7.500,00 USD - 6.000,00 USD = 1.500,00 USD**
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde totale bedrag van 6.000,00 USD en behandelt, waar dit is gemapt, de te veel gefactureerde 1.500,00 USD als debet- of creditnota.
