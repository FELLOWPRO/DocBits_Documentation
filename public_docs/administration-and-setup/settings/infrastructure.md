# Infrastructuur

De pagina **Infrastructure** geeft beheerders een alleen-lezen overzicht van waar elk onderdeel van het platform draait (EU of US), hoe een document door DocBits stroomt en of de verwerking gezond is. Er wordt hier niets geconfigureerd; de enige acties zijn koppelingen naar de pagina's waar u iets wijzigt (**Activate**, **Edit**) en knoppen **Refresh** of **Retry**.

> **Toegang:** Infrastructure is een pagina die alleen voor beheerders toegankelijk is. Open **Settings → Organization & Access → Infrastructure**.

De pagina heeft zes tabbladen. **Document flow** opent standaard. Elk tabblad kan rechtstreeks via een koppeling worden geopend, zodat andere instellingenpagina's u naar de juiste plek kunnen sturen.

| Tab | Antwoordt op |
|-----|---------|
| **Document flow** | Hoe reist een document door DocBits en welke optionele stappen zijn voor uw organisatie actief? |
| **Import channels** | Welke FTP-mappen en e-mailinboxen voeden documenten in uw organisatie? |
| **Search index** | Is de zoekindex actief en hoeveel van uw documenten zijn geïndexeerd? |
| **Architecture** | Waar draait elke component en zijn de kritieke componenten gezond? (Voorheen **Topology** genoemd.) |
| **Processing** | Draaien de stappen van de documentverwerking en loopt het werk achterop? |
| **Scheduled Tasks** | Worden de terugkerende achtergrondtaken volgens schema uitgevoerd? |

## Document flow

Het tabblad **Document flow** toont een statisch diagram van het pad dat een document aflegt. Het is niet geanimeerd.

* **Invoer:** **Email inbox**, **FTP folder** en **Web upload**. E-mail en FTP tonen een teller zoals "2 of 3 active", of "not set up", plus een regiobadge; een klik erop opent **Import channels**. Web upload staat altijd aan.
* **Fasen:** API, OCR, Extraction, PO Matching, Auto Accounting en Export.
* **Gegevensopslag:** een balk eronder toont **Database** en **File storage**.

PO Matching en Auto Accounting zijn optioneel. Elk heeft een chip **Active** of **Inactive**. Een inactieve fase is grijs en biedt een koppeling **Activate**: voor PO Matching leidt die naar **Document Types**, voor Auto Accounting naar de modulinstellingen van **Order & Finance**.

## Import channels

Het tabblad **Import channels** vermeldt de bronnen die uw organisatie voeden. Gebruik de schakelaar bovenaan om **FTP folder** of **Email inbox** te tonen. De knop **Edit** opent de importinstellingen, waar u ze wijzigt.

* **FTP folder:** een regiobanner toont of het FTP-doel in de regio van uw organisatie draait en noemt de doelhost. Daaronder toont elke bron het type en de server-URL, een chip **Active** of **Inactive**, de importmap, de archiefmap, of submappen zijn inbegrepen en een regio-overschrijving als die is ingesteld. Inloggegevens worden nooit getoond.
* **Email inbox:** elke mailbox toont het adres, het protocol, de map, of het een gedeelde mailbox is en een chip **Active** of **Inactive**.

Als er niets is geconfigureerd, meldt het tabblad dat. Als het laden mislukt, gebruik dan **Retry**.

## Search index

Het tabblad **Search index** toont in hoeverre uw documenten voor zoeken zijn geïndexeerd.

* Als de module voor full-text search is uitgeschakeld, meldt een banner dat die niet actief is en biedt **Activate**, dat naar de modulinstellingen van **Dashboards & Analytics** leidt.
* Anders toont het tabblad het pad van de database naar de zoekindex met regiobadges, en drie dekkingsbalken: **slim**, **text** en **vector**. Elke balk vergelijkt de geïndexeerde documenten met de documenten in de database en toont een percentage. De vectorbalk toont **off** wanneer vectorzoeken voor uw organisatie niet is ingeschakeld.
* Er verschijnt een hint wanneer database en zoekindex in verschillende regio's draaien. Gebruik **Retry** als het laden mislukt.

## Architecture

Het tabblad **Architecture** tekent het platform als rijbanen met componentkaarten: Edge / Web, Core API, Import, Background Services, Modules, Data en Authentication. Pijlen tonen de verbindingen tussen de kaarten. Er is geen weergaveschakelaar en geen live- of afspeelbediening; het diagram is een momentopname op het moment dat u het tabblad opent.

Een banner boven het diagram vat de regiocontrole samen:

* **Green**: alle componenten draaien in de regio van uw organisatie, en de banner noemt die regio (bijvoorbeeld **EU**). De banner wordt niet getoond zolang er een melding is.
* **Red**: een kritieke component draait buiten de regio van uw organisatie ("A component is in the WRONG region").
* **Amber**: **Cross-region (non-blocking)** noemt niet-kritieke componenten die in een andere regio staan. Dat is een regioafwijking, geen fout.

Elke kaart toont de naam van de component en een regiobadge, met de host in een tooltip. Kritieke componenten (Database, Cache/Queue en Search Store) tonen ook een statusstip: groen met de latentie in milliseconden wanneer de component antwoordt, rood wanneer dat niet zo is.

| Badge | Meaning |
|-------|---------|
| **EU ✓** / **US ✓** | De component draait in de regio van uw organisatie. |
| **SHARED** | Een globale component zoals de CDN, zonder eigen regio. Dat is normaal. |
| **EU ⓘ** / **US ⓘ** | De component draait in een andere regio en wordt als melding gerapporteerd. |
| **EU ⚠** / **US ⚠** | De component draait in een andere regio en wordt als fout gerapporteerd. Meld dit bij de support. |
| **N/A** | De regio van deze component is niet bekend. |

### Optionele modules

De kaarten van Full-Text Search, DocFlow, Auto-Accounting en DocNet dragen een chip **Active** of **Inactive**. Een inactieve module biedt **Activate**, dat naar de modulinstellingen leidt: **Dashboards & Analytics** voor Full-Text Search, **Document Integration** voor DocFlow en DocNet, en **Order & Finance** voor Auto-Accounting. PO Matching verschijnt alleen op het tabblad **Document flow**.

## Processing

Het tabblad **Processing** toont wanneer elke stap van de documentverwerking voor uw organisatie voor het laatst liep. **Refresh** laadt de cijfers opnieuw.

| Column | Description |
|--------|-------------|
| **Process** | De verwerkingsstap: Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction en PO Match. Een stap wordt pas vermeld zodra er gegevens voor zijn. |
| **Last run** | Hoe lang geleden de stap voor het laatst liep. Beweeg de muis erover voor de exacte tijdstempel. **Never run yet** betekent dat er nog geen document bij deze stap is aangekomen. |
| **Status** | Een of meer badges (zie hieronder). |

De statusbadges zijn onafhankelijke signalen en de cijfers tellen taken:

* Rode badge **Errors (N)**: `N` taken zijn bij deze stap in de afgelopen 24 uur mislukt.
* Gele badge **In progress (N)**: `N` taken zijn open (in afwachting of gestart), ongeacht hun leeftijd. Taken die al lang vastzitten, worden meegeteld; een aanhoudend hoog aantal is dus het onderzoeken waard.
* Groene badge **OK**: geen fouten in de afgelopen 24 uur en geen open taken.

Omdat fouten en open taken apart worden geteld, kan een stap beide badges tegelijk tonen.

## Scheduled Tasks

Het tabblad **Scheduled Tasks** vermeldt de terugkerende achtergrondtaken die DocBits draaiende houden, bijvoorbeeld cacheverversingen, statuswaarschuwingen, documenttime-outs en uitgaande synchronisaties. Deze taken horen bij de hele DocBits-instantie en niet bij uw organisatie, dus de lijst is hetzelfde voor elke organisatie op die instantie. **Refresh** laadt de cijfers opnieuw.

| Column | Description |
|--------|-------------|
| **Task** | De naam van de geplande taak, waarbij scheidingstekens door spaties zijn vervangen. |
| **Last run** | Hoe lang geleden de taak voor het laatst liep. Beweeg de muis erover voor de exacte tijdstempel. **Never run yet** betekent dat de taak nog niet is uitgevoerd. |
| **Status** | Gezondheid van het schema (zie hieronder). |

| Status | Meaning |
|--------|---------|
| **On schedule** (groen) | De taak loopt volgens het verwachte interval. |
| **Delayed** (rood) | De volgende uitvoering is te laat. Onderzoek dit of meld het bij de support. |
| **Unknown** (grijs) | De status van het schema kon niet worden vastgesteld. |

**Gerelateerde handleidingen** · [Documentstroom](../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) · [Infor Infrastructuur](../../overview-and-basics/infor-infrastructure.md)
