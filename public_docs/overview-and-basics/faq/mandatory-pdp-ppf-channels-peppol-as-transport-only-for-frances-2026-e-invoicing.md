# Frankrijk, e-facturatie: erkende platforms en PEPPOL

## Huidige regels en tijdpad

Voor Franse binnenlandse B2B-facturen binnen het toepassingsgebied van de hervorming tussen btw-plichtige ondernemingen moet de facturenuitwisseling verlopen via een **erkend platform (plateforme agréée, PA; voorheen PDP)**. Het **openbare factureringsportaal (PPF)** vervult de functies van openbaar adresregister en gegevensverzameling voor de belastingdienst; het is voor deze transacties geen alternatief platform voor facturenuitwisseling.

* **1 september 2026:** Alle ondernemingen binnen het toepassingsgebied moeten elektronische facturen kunnen ontvangen. Grote ondernemingen (GE) en ondernemingen van middelgrote omvang (ETI) moeten vanaf die datum ook elektronische facturen uitgeven en aan hun e-reportingverplichtingen voldoen.
* **1 september 2027:** De verplichtingen voor het uitgeven van facturen en voor e-reporting gelden voor kleine en middelgrote ondernemingen (PME) en micro-ondernemingen.

De toepasselijke verplichting hangt af van de reikwijdte van de transactie en van de categorie van de onderneming. Raadpleeg de officiële [richtlijnen voor erkende platforms](https://www.impots.gouv.fr/facturation-electronique-et-plateformes-agreees), het [tijdpad voor de invoering](https://www.impots.gouv.fr/professionnel/questions/partir-de-quand-suis-je-concerne-par-la-reforme-de-la-facturation) en het [antwoord van het ministerie](https://www.senat.fr/questions/base/2026/qSEQ260107185.html).

## PEPPOL en interoperabiliteit

PEPPOL kan zorgen voor transport en interoperabiliteit tussen gekoppelde systemen en platforms. Het gebruik van PEPPOL vervangt niet de verplichting om voor facturenuitwisseling binnen het Franse mandaat een PA te gebruiken. Beschouw een PEPPOL-verbinding op zichzelf niet als bewijs dat aan de Franse verplichtingen voor uitwisseling en rapportage is voldaan.

Zie voor de formatencatalogus van DocBits [eDocs-formaten, versies en landgidsen](../../administration-and-setup/settings/global-settings/document-types/edi/supported-electronic-documents/README.md).

## Historische technische context

De zes diagrammen en de API-beschrijvingen hieronder zijn overgenomen uit eerder PPF/PDP-materiaal en dienen als historische technische context. Ze gebruiken de oude terminologie en architectuur; ze beschrijven geen actuele mogelijkheid om verplichte B2B-facturen via het PPF uit te wisselen. Controleer de actuele specificaties van PA's en van de overheidsdiensten voordat u een koppeling implementeert.

<figure><img src="../../.gitbook/assets/Picture 1.png" alt="Diagram van de levenscyclus van Franse e-facturen over voorbereiding, ontvangst, validatie en betaling, met de statussen van leverancier en afnemer"><figcaption><p>Historisch levenscyclusdiagram: voorbereiding en verzending, ontvangst, validatie/retour en betaling, met in elke fase de statuslabels van leverancier en afnemer.</p></figcaption></figure>

### Historisch API-dienstenmodel

Het eerdere API-model beschreef de toegang tot de beschikbare functies vanuit de IT-tools van partnerorganisaties, via twee integratiemethoden:

* **Informatiesystemen (IS):** API's werden beschreven als geïntegreerd in de systemen van facturanten, ontvangers of hun digitaliseringsdienstverleners (OD's). Sommige API's waren bestemd voor PDP-systemen en vormden een alternatief voor EDI-integratie.
* **Software van derden:** Softwareleveranciers konden een communicatielaag aan de systemen van klanten toevoegen. Eerdere verwijzingen naar een verbinding met het PPF horen bij dat historische model en zijn geen actuele route voor facturenuitwisseling.

<figure><img src="../../.gitbook/assets/Picture 6.png" alt="Diagram van een uitgever en een ontvanger die facturen uitwisselen via OD-PDP-serviceportalen en het PPF, met gegevenscontrole en herstel"><figcaption><p>Historisch koppelingsdiagram: uitgever en ontvanger maken verbinding via software van derden, serviceportalen en OD/PDP-blokken rond het PPF-blok voor gegevenscontrole en herstel.</p></figcaption></figure>

### Historisch koppelingsdiagram

Dit diagram toont de eerdere context van de koppeling tussen platforms. Een actuele implementatie moet de eisen van de PA's volgen; hier wordt niet beweerd dat elke uitwisseling over één enkel transportnetwerk moet lopen.

<figure><img src="../../.gitbook/assets/Picture 2.png" alt="Diagram van de controles op stromen, facturen en factureringsgegevens: inzendingen van leveranciers doorlopen technische, applicatie- en functionele controles met afwijzingen"><figcaption><p>Historisch controlediagram: technische, applicatie- en functionele/zakelijke controles voor handmatige, API- en EDI-inzendingen, met de uitkomsten niet-ontvankelijk, afgewezen en geweigerd.</p></figcaption></figure>

### Historische hubverbinding

Het eerdere hubmodel beschreef een web- of applicatieoplossing waarin **de hub API-aanroepen namens zijn klanten uitvoerde**. Het noemde een technisch account voor elke partner en een toepassing onder PISTE plus een PPF-verbinding voor de hub. Dit zijn historische architectuurdetails, geen geverifieerde actuele integratieprocedure.

<figure><img src="../../.gitbook/assets/Picture 5.png" alt="Diagram van partners met technische accounts die via één hub verbinding maken met één toepassing onder PISTE en één verbinding"><figcaption><p>Historisch hubdiagram: partners met technische accounts maken via één hub verbinding met één toepassing onder PISTE en één verbinding.</p></figcaption></figure>

### Historische verwijzingen

Het eerdere materiaal verwees naar [het voormalige tijdpad en juridisch overzicht](https://www.ey.com/en_gl/technical/tax-alerts/france-revises-schedule-for-adopting-e-invoicing-reform), [specificaties uit 2022](https://www.avalara.com/blog/en/europe/2022/09/france-publishes-updated-specifications-for-e-invoicing-and-e-reporting.html), [een overzicht van de hervorming uit 2025](https://www.avalara.com/blog/en/europe/2025/01/e-invoicing-reform-france.html), [achtergrond over de koppeling van platforms](https://nymus.be/fr/facturation-electronique-en-france/), [achtergrond over PEPPOL](https://edicomgroup.com/blog/status-of-b2b-electronic-invoicing-in-france) en [achtergrond over uitwisseling](https://nymus.be/fr/facturation-electronique-en-france/).

<figure><img src="../../.gitbook/assets/Picture 3.png" alt="Stroomdiagram van het uitgifteproces van EDI-stroom en API-ontvangst via controles op stroom, applicatie en functie tot de uitgegeven factuur"><figcaption><p>Historisch stroomdiagram van de uitgifte: binnenkomende EDI- en API-stromen doorlopen controles op stroom, applicatie en functie voordat de factureringsgegevens worden opgenomen; ook getoond zijn afwijzingspaden, uitgaande stromen 1 en 2 en meldingen over de levenscyclus.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/Picture 4.png" alt="Stroomdiagram van het ontvangstproces van EDI-stroom en API-ontvangst via controles met afwijzing of weigering tot de beschikbaar gestelde factuur"><figcaption><p>Historisch stroomdiagram van de ontvangst: technische, applicatie- en functionele controles omvatten specifieke bedrijfsregels, met afwijzings- of weigeringspaden; geaccepteerde gegevens leiden tot een ontvangen en beschikbaar gestelde factuur, naast stroom 2 van de ontvanger en meldingen over de levenscyclus.</p></figcaption></figure>
