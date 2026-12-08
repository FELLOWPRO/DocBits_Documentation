# Leveranciersportaal en Infor CSD

De [factuurintegratie met Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) gebruikt bestaande leveranciers. Gegevens importeren in DocBits of een factuur versturen maakt geen ERP-leverancier aan en wijzigt deze niet vanuit het portaal.

## Reikwijdte van het standaardsjabloon

Het [M3-sjabloon](export-configuration-for-supplier-portal-for-m3.md) gebruikt MI-programma’s zoals `CRS620MI` en M3-bewerkingen. Het is geen gebruiksklare mapping voor leveranciersaanmaak of -wijziging in CSD. Een andere URL of factuurmapping vervangt de leveranciersinterface niet.

## Terugschrijven definiëren

Leg vast en keur goed:

1. Doelbedrijf, transport en ondersteunde aanmaak-/wijzigingsbewerkingen.
2. Goedkeuringsstatus in het portaal die het schrijven start en verwerking van latere wijzigingen.
3. Mapping van vereiste nummers, naam, adressen, contacten, belastingen en betalingen.
4. Systeem dat het nummer uitgeeft, duplicaatregels en onderscheid tussen aanmaken en wijzigen.
5. ERP-antwoord, opslag van het nummer en aansluiting op de normale import.
6. Fouten, verantwoordelijke voor herstel en gevolgen van een mislukte schrijfactie voor de goedkeuring.

Test aanmaken, een latere wijziging en een afwijzing buiten productie. Vergelijk het ERP-record en de DocBits-leverancier. Beheer de leverancier in het ERP en importeer deze zolang de aparte interface niet is afgesproken en gevalideerd.
