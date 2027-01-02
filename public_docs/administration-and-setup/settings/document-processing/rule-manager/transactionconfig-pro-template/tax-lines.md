# Belastingregels

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Verwerkt verschillen in belastingbedragen tussen de factuur en de inkooporder.

## Actie:

De voorbeeldmapping past de belastingregels aan op basis van de goedgekeurde belastingtarieven en -bedragen. Controleer het resultaat aan de hand van uw toepasselijke belastingvereisten.

## Voorbeeld:

* **Inkooporder:**
  * Subtotaal: 10.000,00 USD
  * Belastingtarief: 8%
  * Verwacht belastingbedrag: 800,00 USD
  * Totaalbedrag inclusief belasting: 10.800,00 USD
* **Ontvangen factuur:**
  * Subtotaal: 10.000,00 USD
  * Belastingtarief: 10% (verschil)
  * Gefactureerd belastingbedrag: 1.000,00 USD
  * Totaalbedrag inclusief belasting: 11.000,00 USD

Omdat het belastingtarief op de factuur (10%) afwijkt van het verwachte belastingtarief (8%) en niet is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Het gefactureerde belastingtarief afwijzen:** De voorbeeldmapping accepteert het belastingtarief van 10% niet omdat dit niet overeenkomt met het goedgekeurde tarief in de inkooporder.
2. **Het belastingtarief aanpassen:** De voorbeeldmapping past het belastingtarief aan zodat het overeenkomt met het goedgekeurde tarief uit de inkooporder.
   * Aangepast belastingtarief = 8% (volgens de inkooporder)
3. **Bereken het belastingbedrag opnieuw:** De voorbeeldmapping berekent het belastingbedrag opnieuw op basis van het aangepaste belastingtarief:
   * **Gecorrigeerd belastingbedrag = Subtotaal × Aangepast belastingtarief**
   * **Gecorrigeerd belastingbedrag = 10.000,00 USD × 8% = 800,00 USD**
4. **Herbereken het totaalbedrag:** De voorbeeldmapping herberekent het totaalbedrag inclusief belasting:
   * **Gecorrigeerd totaalbedrag inclusief belasting = Subtotaal + Gecorrigeerd belastingbedrag**
   * **Gecorrigeerd totaalbedrag met belasting = 10.000,00 USD + 800,00 USD = 10.800,00 USD**
5. **Het verschil mappen:** Als de exportmapping dit voorziet, kan de te veel in rekening gebrachte belasting aan een credit- of debetnota worden gekoppeld:
   * **Te veel gefactureerde belasting = Oorspronkelijk belastingbedrag op factuur - Gecorrigeerd belastingbedrag**
   * **Te veel gefactureerde belasting = 1.000,00 USD - 800,00 USD = 200,00 USD**
6. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde belastingbedrag van 800,00 USD en het totale bedrag van 10.800,00 USD en behandelt, waar dit is gemapt, het belastingverschil van 200,00 USD als credit- of debetnota.
