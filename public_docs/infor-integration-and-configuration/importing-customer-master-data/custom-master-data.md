---
description: Een aangepast stamgegevenssjabloon of API-eindpunt in DocBits instellen.
---

# Aangepaste stamgegevens

Met aangepaste stamgegevens (**Custom Master Data**) koppelt u DocBits aan een eigen API-eindpunt en gebruikt u de geretourneerde gegevens als stamgegevens, bijvoorbeeld uw eigen leveranciers- of artikeltabel, naast de gegevens die DocBits voor u beheert. Zorg vóór de start samen met uw integratiebeheerder voor de API-URL, de authenticatiegegevens en een voorbeeldantwoord.

## Aangepaste stamgegevens activeren

Aangepaste stamgegevens zijn een module. Om deze in te schakelen gaat u naar **Instellingen → Documentverwerking → Module → Document Integration** en activeert u de schakelaar **Custom Master Data** in de sectie **Document type configuration**.

![](<../../.gitbook/assets/DocBits_CMD_1 (1).png>)

<div align="left"><figure><img src="../../.gitbook/assets/docbits_cmd_activate_slider.png" alt="Schuifregelaar Custom Master Data in de sectie Document type configuration van Document Integration" width="375"><figcaption><p>De schakelaar Custom Master Data in de sectie Document type configuration van Document Integration</p></figcaption></figure></div>

Meer over modules vindt u onder [Module](../../administration-and-setup/settings/document-processing/module/README.md).

## Het dialoogvenster Custom Master Data openen

Zodra de module actief is, gaat u naar **Instellingen → Documentverwerking → Stamgegevens opzoeken**. Klik in de lijst met stamgegevensgroepen links op het **tandwielpictogram** naast **ERP API-gegevens** om het dialoogvenster **Custom Master Data** te openen. Het plusteken naast **Geïmporteerd** is bedoeld voor CSV-uploads, niet voor API-eindpunten.

<figure><img src="../../.gitbook/assets/master-data-overview-20261207-nl.png" alt="Stamgegevens opzoeken: gegevensgroepen met het tandwielpictogram naast ERP API-gegevens, links, en de tabel Leverancier rechts"><figcaption><p>Stamgegevens opzoeken: het tandwielpictogram naast ERP API-gegevens opent het dialoogvenster Aangepaste stamgegevens</p></figcaption></figure>

Het dialoogvenster toont uw tabellen met aangepaste stamgegevens met hun **Naam**, **Mode**, **Methode** en **Lichaamstype** en biedt twee manieren om een nieuwe toe te voegen:

- **Sjabloon maken**: definieer een herbruikbare voorinstelling die u kunt kiezen bij het aanmaken van eindpunten.
- **Eindpunt maken**: koppel een stamgegevenstabel die DocBits vanuit uw API vult.

<figure><img src="../../.gitbook/assets/custom-master-data-dialog-20261207-nl.png" alt="Dialoogvenster Aangepaste stamgegevens met de knoppen Sjabloon maken en Eindpunt maken en de lijst met bestaande eindpunten"><figcaption><p>Het dialoogvenster Aangepaste stamgegevens met Sjabloon maken en Eindpunt maken</p></figcaption></figure>

Elke bestaande verbinding heeft vier rijacties:

* **Edit** opent de configuratie van het eindpunt.
* **Trigger Endpoint** voert de API-aanroep direct uit in plaats van op de volgende automatische opzoeking te wachten.
* **Clear data** verwijdert alle records van de gegevensset, ook records uit andere bronnen zoals een CSV-upload. De configuratie van het eindpunt blijft behouden, zodat u het opnieuw kunt starten; tot dan leveren opzoekingen die de gegevensset gebruiken geen resultaten op.
* **Delete** verwijdert de verbinding uit DocBits. De gegevensbron aan uw kant blijft ongewijzigd.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_6.png" alt="Rijacties van een bestaande verbinding in het dialoogvenster Custom Master Data" width="375"><figcaption><p>Rijacties van een bestaande verbinding</p></figcaption></figure></div>

## Een sjabloon maken

Klik op **Sjabloon maken** om een voorinstelling te definiëren die u voor meerdere eindpunten kunt hergebruiken. Sjablonen worden beheerd op de pagina **Create Preset** (**Instellingen → Stamgegevens opzoeken → Create Preset**).

De eerste stap is **Select Preset**: kies of de voorinstelling het **ION API**-bestand van uw organisatie of **OAUTH2** gebruikt. Bij ION API uploadt u in het volgende scherm het ION API-JSON-bestand van de organisatie; bij OAUTH2 voert u de inloggegevens in bij het configureren van de voorinstelling.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_7.png" alt="Pagina Create Preset met de stap Select Preset met ION API en OAUTH2" width="375"><figcaption><p>Create Preset, Select Preset: ION API of OAUTH2</p></figcaption></figure></div>

Geef in de stap **Configure Preset** de voorinstelling een naam zonder spaties, kies het berichttype (body type) en de aanroepmethode en voer de basis-URL en de URL van de API-aanroep in. De overige tabbladen beschrijven de aanroep zelf:

- **Params**: queryparameters als sleutel/waarde-paren.
- **Headers**: HTTP-headervelden als sleutel/waarde-paren.
- **Authorization**: het authenticatietype en de bijbehorende JSON-gegevens; het uploadveld accepteert een JSON-bestand voor authenticatie.
- **Body**: de aanvraagtekst, verzonden bij methoden die er een gebruiken.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_8.png" alt="Stap Configure Preset met naam, methode, URL en de tabbladen Params, Headers, Authorization en Body" width="375"><figcaption><p>Create Preset, Configure Preset</p></figcaption></figure></div>

Ga verder met **Select Tabledata Path** en **Create Table with Response** zoals hieronder voor een eindpunt beschreven en sluit af met **Done**. De opgeslagen voorinstelling verschijnt daarna in de stap **Select Preset** van de eindpuntwizard.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_9.png" alt="Kolommen van het antwoord koppelen aan de tabelkolommen van de voorinstelling" width="375"><figcaption><p>Create Preset, Create Table with Response</p></figcaption></figure></div>

## Een eindpunt maken

Klik op **Eindpunt maken** om een stamgegevenstabel te koppelen. De wizard heeft vier stappen.

### Stap 1: Select Preset

Kies het uitgangspunt: **Blank** om alles zelf te configureren, **ION API** om de authenticatie vooraf in te vullen met het ION API-bestand van uw organisatie, **OAUTH2** om OAuth2-authenticatie vooraf in te vullen, of een van uw opgeslagen sjablonen.

<div align="left"><figure><img src="../../.gitbook/assets/DocBits_CMD_10.png" alt="Pagina Create met de stap Select Preset met Blank, ION API, OAuth2 en opgeslagen sjablonen" width="375"><figcaption><p>Create Endpoint, Select Preset: Blank, ION API, OAuth2 of een opgeslagen sjabloon</p></figcaption></figure></div>

### Stap 2: Configure API Endpoint

Voer een **Endpoint Name** in zonder spaties; deze naam wordt de naam van uw stamgegevenstabel.

Activeer **Dynamic Lookup Population Based on Document Fields** wanneer de opzoeking afhankelijk moet zijn van het document dat wordt verwerkt. DocBits vult dan plaatshouders in de API-aanroep (in de URL, de queryparameters of de headers) met waarden uit het huidige document, zodat de aanroep gegevens kan opleveren die bij dat document passen.

Selecteer het **Body Type** en de **Method** van de aanroep en voer de **Base URL** in. De tabbladen eronder beschrijven de aanroep:

- **Params**: queryparameters als sleutel/waarde-paren; bij dynamische opzoekvulling kunnen de waarden uit documentvelden komen.
- **Headers**: HTTP-headervelden als sleutel/waarde-paren, toegevoegd met **Add New**.
- **Authorization**: het authenticatietype en de bijbehorende JSON-gegevens. De beschikbare typen hangen af van de gekozen voorinstelling.
- **Body**: de aanvraagtekst voor methoden die er een versturen. **Beautify** formatteert de JSON voor betere leesbaarheid.

<div align="left"><figure><img src="../../.gitbook/assets/docbits_cmd_presets_config.png" alt="Stap Configure API Endpoint met Endpoint Name, Dynamic Lookup Population Based on Document Fields, Body Type, Method, Base URL en de tabbladen Params, Headers, Authorization en Body" width="375"><figcaption><p>Create Endpoint, Configure API Endpoint</p></figcaption></figure></div>

Gebruik **Continue** om verder te gaan; **Back** brengt u terug naar de vorige stap zonder uw invoer te verliezen.

### Stap 3: Select Tabledata Path

Voer het **JSON-pad** in, in puntnotatie, van het veld in het API-antwoord dat de tabelgegevens bevat. De pagina toont het API-antwoord naast de geëxtraheerde gegevens, zodat u kunt controleren of het pad de juiste items selecteert. Meer over puntnotatie leest u in [Writing JSONPath expressions](https://docs.hevodata.com/sources/engg-analytics/streaming/rest-api/writing-jsonpath-expressions/).

### Stap 4: Create Table with Response

Koppel de waarden uit het antwoord aan de kolommen die u wilt aanmaken: voer een naam voor de kolom in en de bijbehorende waarde uit het antwoord en klik daarna op **Add**. Gebruik **Test Extraction** om te controleren of DocBits de verwachte waarden leest voordat u opslaat.

Klik ten slotte op **Done** om de nieuwe stamgegevenstabel aan te maken en te vullen.

<div align="left"><figure><img src="../../.gitbook/assets/docbits_cmd_map_columns.png" alt="Kolommen koppelen voor aangepaste stamgegevens in DocBits" width="375"><figcaption><p>Create Endpoint, Create Table with Response</p></figcaption></figure></div>

Hulp bij het vinden en gebruiken van stamgegevens na de installatie vindt u onder [Stamgegevens opzoeken](../../administration-and-setup/settings/document-processing/master-data-lookup.md).
