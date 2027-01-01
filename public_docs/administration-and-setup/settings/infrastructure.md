# Infrastructuur

Op de pagina **Infrastructuur** ziet u waar de onderdelen van DocBits draaien (EU of VS), welke stappen een document doorloopt en waar de verwerking vertraging oploopt. Er wordt hier niets geconfigureerd; de enige acties zijn koppelingen naar de pagina's waar u iets wijzigt (**Activeren**, **Bewerken in de importinstellingen**) en knoppen **Vernieuwen** of **Opnieuw proberen**.

> **Toegang:** Infrastructuur is een pagina die alleen voor beheerders toegankelijk is. Open **Instellingen → Organisatie & toegang → Infrastructuur**.

De pagina heeft zes tabbladen. **Documentstroom** opent standaard. Elk tabblad kan rechtstreeks via een koppeling worden geopend, zodat andere instellingenpagina's u naar de juiste plek kunnen sturen.

| Tab | Antwoordt op |
|-----|---------|
| **Documentstroom** | Hoe reist een document door DocBits en welke optionele stappen zijn voor uw organisatie actief? |
| **Importkanalen** | Welke FTP-mappen en e-mailinboxen voeden documenten in uw organisatie? |
| **Zoekindex** | Is de zoekindex actief en hoeveel van uw documenten zijn geïndexeerd? |
| **Architectuur** | Waar draait elke component en zijn de kritieke componenten gezond? (Voorheen **Topologie** genoemd.) |
| **Verwerking** | Draaien de stappen van de documentverwerking en loopt het werk achterop? |
| **Geplande taken** | Worden de terugkerende achtergrondtaken volgens schema uitgevoerd? |

## Documentstroom <a href="#document-flow" id="document-flow"></a>

Het tabblad **Documentstroom** toont een statisch diagram van het pad dat een document aflegt. Het is niet geanimeerd.

<figure><img src="../../.gitbook/assets/instellingen-stroom-11643-nl.png" alt="De documentstroom van de e-mailinbox, FTP-map en webupload via OCR en extractie naar de export."><figcaption><p>Volg de pijlen van links naar rechts. De groene labels geven aan dat PO-matching en automatische boekhouding hier actief zijn.</p></figcaption></figure>

* **Invoer:** **E-mailinbox**, **FTP-map** en **Webupload**. E-mail en FTP tonen een teller zoals “3 bronnen · 2 actief”, of een melding als er geen bron is ingesteld, plus een regiobadge; een klik erop opent **Importkanalen**. Webupload staat altijd aan.
* **Fasen:** API, OCR, Extractie, PO-matching, Automatische boekhouding en Exporteren.
* **Gegevensopslag:** een balk eronder toont **Database** en **Bestandsopslag**.

PO-matching en automatische boekhouding zijn optioneel. Elk heeft een chip **Actief** of **Inactief**. Een inactieve fase is grijs en biedt een koppeling **Activeren**: voor PO-matching leidt die naar **Documenttypen**, voor automatische boekhouding naar de modulinstellingen van **Order & Finance**.

## Importkanalen <a href="#import-channels" id="import-channels"></a>

Het tabblad **Importkanalen** vermeldt de bronnen die uw organisatie voeden. Gebruik de schakelaar bovenaan om **FTP-map** of **E-mailinbox** te tonen. De knop **Bewerken in de importinstellingen** opent de importinstellingen, waar u ze wijzigt.

<figure><img src="../../.gitbook/assets/instellingen-import-11643-nl.png" alt="Het tabblad Importkanalen met de knoppen FTP-map, E-mailinbox en Bewerken in de importinstellingen."><figcaption><p>Kies het type bron dat u wilt controleren. Via Bewerken in de importinstellingen opent u de configuratie.</p></figcaption></figure>

* **FTP-map:** een regiobanner toont of het FTP-doel in de regio van uw organisatie draait en noemt de doelhost. Daaronder toont elke bron het type en de server-URL, een chip **Actief** of **Inactief**, de importmap, de archiefmap, of submappen zijn inbegrepen en een regio-overschrijving als die is ingesteld. Inloggegevens worden nooit getoond.
* **E-mailinbox:** elke mailbox toont het adres, het protocol, de map, of het een gedeelde mailbox is en een chip **Actief** of **Inactief**.

Als er niets is geconfigureerd, meldt het tabblad dat. Als het laden mislukt, gebruik dan **Opnieuw proberen**.

## Zoekindex <a href="#search-index" id="search-index"></a>

Het tabblad **Zoekindex** toont in hoeverre uw documenten voor zoeken zijn geïndexeerd.

<figure><img src="../../.gitbook/assets/instellingen-index-11643-nl.png" alt="De zoekindex met de aantallen geïndexeerde documenten voor Slim en Tekst en de status van Vector."><figcaption><p>In dit voorbeeld zijn alle documenten geïndexeerd voor Slim en Tekst. Vector staat uit.</p></figcaption></figure>

* Als de module voor full-text search is uitgeschakeld, meldt een banner dat die niet actief is en biedt **Activeren**, dat naar de modulinstellingen van **Dashboards & Analytics** leidt.
* Anders toont het tabblad het pad van de database naar de zoekindex met regiobadges, en drie dekkingsbalken: **Slim**, **Tekst** en **Vector**. Elke balk vergelijkt de geïndexeerde documenten met de documenten in de database en toont een percentage. De vectorbalk toont **uit** wanneer vectorzoeken voor uw organisatie niet is ingeschakeld.
* Er verschijnt een hint wanneer database en zoekindex in verschillende regio's draaien. Gebruik **Opnieuw proberen** als het laden mislukt.

## Architectuur <a href="#architecture" id="architecture"></a>

Het tabblad **Architectuur** tekent het platform als rijbanen met componentkaarten: Edge / Web, Kern-API, Importeren, Achtergrondservices, Modules, Gegevens en Authenticatie. Pijlen tonen de verbindingen tussen de kaarten. Er is geen weergaveschakelaar en geen live- of afspeelbediening; het diagram is een momentopname op het moment dat u het tabblad opent.

<figure><img src="../../.gitbook/assets/instellingen-architectuur-11643-nl.png" alt="Het architectuurdiagram met de verbindingen tussen de webapp, API, verwerking, opslag en authenticatie."><figcaption><p>Controleer de regiomelding boven het diagram. Op de kaarten ziet u de regio en bij kritieke onderdelen ook de responstijd.</p></figcaption></figure>

Een banner boven het diagram vat de regiocontrole samen:

* **Groen**: alle componenten draaien in de regio van uw organisatie, en de banner noemt die regio (bijvoorbeeld **EU**). De banner wordt niet getoond zolang er een melding is.
* **Rood**: een kritieke component draait buiten de regio van uw organisatie.
* **Oranje**: de melding vermeldt welke niet-kritieke onderdelen in een andere regio staan. Dat is een regioafwijking, geen fout.

Elke kaart toont de naam van de component en een regiobadge, met de host in een tooltip. Kritieke componenten (Database, Cache/Queue en Search Store) tonen ook een statusstip: groen met de latentie in milliseconden wanneer de component antwoordt, rood wanneer dat niet zo is.

| Badge | Betekenis |
|-------|---------|
| **EU ✓** / **US ✓** | De component draait in de regio van uw organisatie. |
| **SHARED** | Een globale component zoals de CDN, zonder eigen regio. Dat is normaal. |
| **EU ⓘ** / **US ⓘ** | De component draait in een andere regio en wordt als melding gerapporteerd. |
| **EU ⚠** / **US ⚠** | De component draait in een andere regio en wordt als fout gerapporteerd. Meld dit bij de support. |
| **N/A** | De regio van deze component is niet bekend. |

### Optionele modules

De kaarten van Full-Text Search, DocFlow, Auto-Accounting en DocNet dragen een chip **Actief** of **Inactief**. Een inactieve module biedt **Activeren**, dat naar de modulinstellingen leidt: **Dashboards & Analytics** voor Full-Text Search, **Document Integration** voor DocFlow en DocNet, en **Order & Finance** voor Auto-Accounting. PO-matching verschijnt alleen op het tabblad **Documentstroom**.

## Verwerking <a href="#processing" id="processing"></a>

Het tabblad **Verwerking** toont wanneer elke stap van de documentverwerking voor uw organisatie voor het laatst liep. **Vernieuwen** laadt de cijfers opnieuw.

<figure><img src="../../.gitbook/assets/instellingen-verwerking-11643-nl.png" alt="De kolommen Proces, Laatste Run en Status met voorbeelden van fouten, openstaande taken en voltooide stappen."><figcaption><p>De barcode-extractie toont één fout. Bij PO Match is nog één taak in uitvoering.</p></figcaption></figure>

| Kolom | Beschrijving |
|--------|-------------|
| **Proces** | De verwerkingsstap: Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction en PO Match. Een stap wordt pas vermeld zodra er gegevens voor zijn. |
| **Laatste Run** | Hoe lang geleden de stap voor het laatst liep. Beweeg de muis erover voor de exacte tijdstempel. Een melding dat de stap nog niet is uitgevoerd betekent dat er nog geen document bij deze stap is aangekomen. |
| **Status** | Een of meer badges (zie hieronder). |

De statusbadges zijn onafhankelijke signalen en de cijfers tellen taken:

* Rode badge **Fouten (N)**: `N` taken zijn bij deze stap in de afgelopen 24 uur mislukt.
* Gele badge **In uitvoering (N)**: `N` taken zijn open (in afwachting of gestart), ongeacht hun leeftijd. Taken die al lang vastzitten, worden meegeteld; een aanhoudend hoog aantal is dus het onderzoeken waard.
* Groene badge **OK**: geen fouten in de afgelopen 24 uur en geen open taken.

Omdat fouten en open taken apart worden geteld, kan een stap beide badges tegelijk tonen.

## Geplande taken <a href="#scheduled-tasks" id="scheduled-tasks"></a>

Het tabblad **Geplande taken** vermeldt de terugkerende achtergrondtaken die DocBits draaiende houden, bijvoorbeeld cacheverversingen, statuswaarschuwingen, documenttime-outs en uitgaande synchronisaties. Deze taken horen bij de hele DocBits-instantie en niet bij uw organisatie, dus de lijst is hetzelfde voor elke organisatie op die instantie. **Vernieuwen** laadt de cijfers opnieuw.

<figure><img src="../../.gitbook/assets/instellingen-taken-11643-nl.png" alt="De eerste geplande taken met hun laatste uitvoering en de groene status Volgens schema."><figcaption><p>Vergelijk de laatste uitvoering met de status. Een taak die minder vaak draait, kan nog steeds op schema liggen.</p></figcaption></figure>

| Kolom | Beschrijving |
|--------|-------------|
| **Taak** | De naam van de geplande taak, waarbij scheidingstekens door spaties zijn vervangen. |
| **Laatste Run** | Hoe lang geleden de taak voor het laatst liep. Beweeg de muis erover voor de exacte tijdstempel. Als de taak nog nooit is uitgevoerd, is er geen tijdstip beschikbaar. |
| **Status** | Gezondheid van het schema (zie hieronder). |

| Status | Betekenis |
|--------|---------|
| **Volgens schema** (groen) | De taak loopt volgens het verwachte interval. |
| **Vertraagd** (rood) | De volgende uitvoering is te laat. Onderzoek dit of meld het bij de support. |
| **Onbekend** (grijs) | De status van het schema kon niet worden vastgesteld. |

**Gerelateerde handleidingen** · [Documentstroom](../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) · [Infor Infrastructuur](../../overview-and-basics/infor-infrastructure.md)
