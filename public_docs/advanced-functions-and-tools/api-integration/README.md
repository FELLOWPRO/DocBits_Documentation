# Uw DocBits API-integratie plannen

Deze roadmap helpt een systeemintegrator een klantsysteem met DocBits te verbinden. Ze behandelt leveranciers- en inkoopordergegevens die DocBits ingaan en verwerkte documenten en gegevens die eruit gaan. Gebruik de [stapsgewijze API-handleiding](import-and-export.md) voor bewerkingen, voorbeelden en voorzorgsmaatregelen.

![DocBits-integratieroadmap van configuratie tot monitoring](../../.gitbook/assets/api-integration-overview-nl.png)

| Fase | Verantwoordelijke | Resultaat |
| --- | --- | --- |
| 1. Scope afspreken | Klant, DocBits-beheerder en integrator | Goedgekeurde omgevingen, organisatie, datasets, documenttypen, mapping en eigenaarschap. |
| 2. Verbinden | Beheerder en integrator | Werkende testgegevens voor authenticatie en een geslaagde alleen-lezen-verbindingscontrole. |
| 3. Leveranciers laden | Integrator en eigenaar van het bronsysteem | Gemapt leveranciersbestand, geslaagde import en gecontroleerde leveranciersrecords. |
| 4. Inkooporders laden | Integrator en eigenaar van het bronsysteem | Gemapte koppen en regels, gekoppelde leveranciers en gecontroleerde records. |
| 5. Documenten uploaden indien nodig | Integrator | Testdocument-ID’s en gecontroleerde verwerkingsstatus. |
| 6. Gegevens en bestanden van documenten met status finished leveren | Beheerder en integrator | Afgesproken melding, ophalen en overdracht naar de bestemming met geregistreerde resultaten. |
| 7. Testen en beheren | Klant en integrator | Geaccepteerd testbewijs, planning, monitoring en verantwoordelijkheid voor herstel. |

## 1. Scope en overdracht afspreken

De klant is verantwoordelijk voor de bron- en doelsystemen en hun mappings. De integrator implementeert aanvragen, transformaties, herhaalpogingen en monitoring. Spreek DocBits-ondersteuning en verantwoordelijkheden af voordat u implementeert.

De DocBits-beheerder levert:

- API-basis-URL’s en Swagger-URL’s voor test en productie, en de bedoelde organisatie-ID en optionele suborganisatie-ID.
- Een aparte API-sleutel met de vereiste rechten, via een goedgekeurd veilig kanaal geleverd, en een eigenaar die verantwoordelijk is voor rotatie en intrekking.
- Documenttypen, leveranciers- en inkooporderdatasets, velddefinities en de relatie tussen leveranciersidentificaties in beide datasets.
- De afgesproken meldingstrigger, payload, ontvangerauthenticatie en antwoordcontract; voor bestandsophaling het geaccepteerde token en de selectie van de bestandsnaam.
- Het ondersteuningscontact, omgevingsbeperkingen en de verwachte foutafhandeling.

De integrator legt de mapping vast en valideert aannames met representatieve testgegevens. Volg de [configuratiechecklist](import-and-export.md#checklist-voor-beheerder-en-integrator).

## 2. Verbinden en Swagger bekijken

Open de Swagger-URL voor de geselecteerde omgeving, autoriseer met `X-API-KEY` en doe een alleen-lezen-aanvraag om documenttypen te tonen. Bevestig organisatiescope en rechten vóór elke schrijfactie. Zie [verbindings- en bewerkingsvoorbeelden](import-and-export.md#voordat-u-begint).

## 3. Leveranciers mappen en laden

Spreek stabiele leveranciers- en klantidentificaties af en map bronvelden naar DocBits-CSV-kolommen. Importeer een kleine leveranciersbatch, bekijk het antwoord en lees de records terug. Bevestig welke bronwijzigingen een update vereisen en hoe verwijderde leveranciers worden behandeld. Zie [leveranciersmapping en import](import-and-export.md#importeren-leveranciers--en-inkoopordergegevens-versturen).

## 4. Inkooporders mappen en laden

Map na controle van de leveranciers elke orderkop en -regel, inclusief stabiele order- en regel-ID’s, leveranciersreferentie, hoeveelheden, eenheden en prijzen. Herhaal kopwaarden voor meerdere regels. Test een order met twee regels en controleer beide regels en de leveranciersrelatie in DocBits. Spreek eerste lading, delta-updates en de behandeling van verwijderde of afgesloten regels af. Zie [het uitgewerkte voorbeeld en reconciliatie](import-and-export.md#de-leveranciers--en-orderstroom-ontwerpen).

## 5. Documenten uploaden indien nodig

Als de klantintegratie documenten aan DocBits levert, dien dan een testbestand in en bewaar de geretourneerde document-ID. Controleer verwerkingsstatus en fouten afzonderlijk. Zie [upload en status](import-and-export.md#een-document-uploaden-en-de-status-controleren).

## 6. Documentgegevens en bestanden ophalen en leveren

Spreek af of de integratie een geconfigureerde exportwebhook met documentgegevens ontvangt of een afzonderlijk geconfigureerde finished-statusmelding met een ID. Contracten en timing verschillen. Bouw een ontvanger, haal waar nodig de vereiste gegevens en het bestand op, map ze naar de bestemming en registreer elke uitkomst per document-ID. Zie [webhook en ophalen](import-and-export.md#exporteren-een-melding-ontvangen-en-een-document-ophalen).

## 7. Testen, plannen en monitoren

Test normale en herhaalde meldingen, ontbrekende toegang, een ongeldig CSV-bestand, updates en fouten verderop in de keten. Vergelijk bronrecords, DocBits-resultaten en doelrecords; registreer ID’s, fouten en herstelacties zonder geheimen te loggen. Spreek vóór productie importschema’s, verantwoordelijkheid voor meldingen, reconciliatie, veilige herhaalpogingen en herstel van gemist werk af. Zie [teruglezen](import-and-export.md#teruglezen-en-reconciliëren) en [problemen oplossen](import-and-export.md#problemen-oplossen).
