# Belastingregels

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Verwerkt verschillen in belastingbedragen tussen de factuur en de inkooporder.

## Actie:

De voorbeeldmapping past de belastingregels aan op basis van de goedgekeurde belastingtarieven en -bedragen. Controleer het resultaat aan de hand van uw toepasselijke belastingvereisten.

## Voorbeeld:

* **Purchase Order (PO):**
  * Subtotal Amount: $10,000.00
  * Tax Rate: 8%
  * Verwacht belastingbedrag: $800.00
  * Totaalbedrag inclusief belasting: $10,800.00
* **Invoice Received:**
  * Subtotal Amount: $10,000.00
  * Belastingtarief: 10% (verschil)
  * Gefactureerd belastingbedrag: $1,000.00
  * Totaalbedrag inclusief belasting: $11,000.00

Omdat het belastingtarief op de factuur (10%) afwijkt van het verwachte belastingtarief (8%) en niet is goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Het gefactureerde belastingtarief afwijzen:** De voorbeeldmapping accepteert het belastingtarief van 10% niet omdat dit niet overeenkomt met het goedgekeurde tarief in de inkooporder.
2. **Het belastingtarief aanpassen:** De voorbeeldmapping past het belastingtarief aan zodat het overeenkomt met het goedgekeurde tarief uit de inkooporder.
   * Aangepast belastingtarief = 8% (vanaf PO)
3. **Bereken het belastingbedrag opnieuw:** De voorbeeldmapping berekent het belastingbedrag opnieuw op basis van het aangepaste belastingtarief:
   * **Gecorrigeerd belastingbedrag = Subtotaal × Aangepast belastingtarief**
   * **Gecorrigeerd belastingbedrag = $10,000.00 × 8% = $800.00**
4. **Herbereken het totaalbedrag:** De voorbeeldmapping herberekent het totaalbedrag inclusief belasting:
   * **Gecorrigeerd totaalbedrag inclusief belasting = Subtotaal + Gecorrigeerd belastingbedrag**
   * **Gecorrigeerd totaalbedrag met belasting = $10,000.00 + $800.00 = $10,800.00**
5. **Het verschil mappen:** Als de exportmapping dit voorziet, kan de te veel in rekening gebrachte belasting aan een credit- of debetnota worden gekoppeld:
   * **Te veel gefactureerde belasting = Oorspronkelijk belastingbedrag op factuur - Gecorrigeerd belastingbedrag**
   * **Te veel gefactureerde belasting = $1,000.00 - $800.00 = $200.00**
6. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met het gecorrigeerde belastingbedrag van $800.00 en het totale bedrag van $10,800.00 en behandelt, waar dit is gemapt, het belastingverschil van $200.00 als credit- of debetnota.
