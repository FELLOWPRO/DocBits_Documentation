# Checklist voor LN- en CSD-integraties

Gebruik deze met de handleidingen voor [LN](ln/README.md) en [CSD](csd/README.md) om de mapping af te spreken en het ERP-resultaat te controleren.

## Reikwijdte vastleggen

Documenteer omgeving, organisatie/suborganisatie, doelbedrijf, interface, mappingversies en verantwoordelijken. Gebruik `<DOCBITS_ORG_ID>`, `<TARGET_COMPANY>`, `<SUPPLIER_ID>`, `<INVOICE_NUMBER>` en `<CORRELATION_ID>` in gedeelde voorbeelden. Dit is geen importeerbare payload. Bewaar echte gegevens en inloggegevens in beschermde dossiers en kopieer ze niet naar algemene documentatie.

## Mapping controleren

| Gebied | Controle |
| --- | --- |
| Leverancier en bedrijf | Bestaand nummer en dezelfde partij in beide systemen; juiste financiële/logistieke LN-bedrijven. |
| Routing | Juiste organisatie/suborganisatie en export. Spreek bij CSD-vendorgroepen de koppeling en verwerking van ontbrekende overeenkomsten af. |
| Identiteit en datums | Afgesproken nummer, type, duplicaten en creditnota’s. Vergelijk bron, geïnterpreteerde datum en uitvoerformaat; `03/04` is zonder afspraak dubbelzinnig. |
| Bedragen | Valuta, netto, belasting, totaal, afronding en eventueel wisselkoers. |
| Belasting | Code, land, grondslag en bedrag in de werkelijk verzonden kop/regels, niet alleen zichtbaar in DocBits. |
| Bestellingen en kosten | Volledige bestel-, regel- en ontvangstverwijzingen met afgesproken achtervoegsels. Voor kosten: rekeningen, dimensies en proces zonder bestelling. |
| IDM en resultaat | Juist document, metadata en koppeling; ERP-record/status als bewijs van acceptatie en correlatie van antwoorden. |

## Acceptatie uitvoeren

Test buiten productie: factuur met geldige bestelling; factuur zonder bestelling indien nodig; meerdere belastingregels waar relevant; ongeldige leverancier; weigering door het doel; gecorrigeerde herhaling zonder duplicaten; IDM-document indien inbegrepen. Controleer ERP-records en leg resultaten vast.

Aanmaken en wijzigen vanuit het portaal vereisen aparte tests voor aanmaak, wijzigingen, duplicaten en weigeringen. Factuuracceptatie controleert die functie niet.

## Diagnose en traceerbaarheid

Controleer omgeving, endpoint, inloggegevens en rechten. Volg bij ontbrekende belasting de payload en transformaties tot de ERP-validatie. Vergelijk voor datums bron, interpretatie en export. Controleer bij bestellingen verwijzingen en import; bij kosten het proces zonder bestelling in [CSD](csd/README.md#facturen-zonder-bestelling).

Volg dezelfde factuur via DocBits, eventueel ION en IDM, naar het ERP-record of de weigering. Noteer tijdstempels met tijdzone, mappingversie, correlatie en status per systeem. ION HTTP-succes of een IDM-document bewijst geen ERP-acceptatie. Zoek vóór herhaling naar een bestaand record en bevestig het geconfigureerde retourkanaal zonder een automatische callback te veronderstellen.

**Welke verbinding ontbreekt?** · [Infor en export](../../practice/50-cases.md#set-7)
