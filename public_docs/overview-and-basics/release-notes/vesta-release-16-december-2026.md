# VESTA decemberrelease V2612 (Gepland)

> **Sinds 8 december 2026 beschikbaar in de sandbox. De uitrol naar productie staat gepland voor woensdag 16 december 2026.**

Dit overzicht is gebaseerd op de sandbox van 11 december. De beschikbaarheid hangt af van de uiteindelijke versie, de ingeschakelde modules en de toegangsrechten.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/nl.mp4" %}

## Nieuwe functies

Met V2612 introduceert DocBits twee OCR-versies, **Nexus** en **Nexus Classic**.

### Company Brain

Stel vragen over documenten van uw organisatie en open de aangehaalde passages om de antwoorden te controleren. Vergelijk bijvoorbeeld een productblad met leverancierscertificaten om te zien welk certificaat het eerst verloopt en bij welk certificaat de vervaldatum ontbreekt.

Beheerders kunnen Company Brain inschakelen onder **Instellingen → Modules → Documentintegratie**. Teams kunnen documenten in kennisbanken organiseren, bronnen delen en agents inzetten voor terugkerende vragen.

Als de kennisgraaf is ingeschakeld, laat die bijvoorbeeld zien welke leverancier, welk artikel en welke certificaten bij elkaar horen. Een team kan deze documenten in een kennisbank verzamelen en ze door een agent laten gebruiken voor terugkerende controles. De beheerder kiest de beschikbare modellen en functies. Web App 11.55.6 bevat Company Brain-interface 0.10.23. De servicelijst vermeldt geen aparte serverversie voor Company Brain.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [Een kennisbank inrichten](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [Chatten met bronnen](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### Orderverwerking

Orderverwerking (Order Intake) maakt van een e-mail van de klant of geplakte tekst een verkooporder ter controle. DocBits vergelijkt elke regel met de artikelstamgegevens. Bestelt een klant ‘twee filters’ zonder artikelnummer, dan kunt u de suggesties vergelijken en vóór goedkeuring het juiste filter kiezen. Bij bestellingen per e-mail kunt u de klant ook om uitleg vragen.

De organisatie heeft **AI Workforce** nodig. De beheerder kent toegangsrechten toe en stelt een actieve export voor **Sales Order (Order Intake)** in. Bestellingen in PDF worden nog niet ondersteund.

In de sandbox is één export naar **Infor M3** geslaagd. De verwerking van geplakte tekst kan nog vastlopen. De correctie moet nog in de sandbox worden getest. Andere ERP-bestemmingen zijn nog niet bevestigd.

[Orderverwerking](../../end-user-and-partner-section/end-user-section/order-intake.md) · [Activeren](../../end-user-and-partner-section/end-user-section/order-intake.md#activeren) · [Een nieuwe bestelling controleren](../../end-user-and-partner-section/end-user-section/order-intake.md#een-nieuwe-bestelling-controleren) · [ERP-export instellen (beheerders)](../../end-user-and-partner-section/end-user-section/order-intake.md#erp-export-instellen-beheerders)

### Goedkeuringen delegeren

**Vooruitblik · Beschikbaarheid voor V2612 nog te bevestigen**

Kies wie tijdens uw vakantie uw persoonlijke goedkeuringen mag afhandelen. Bij onverwachte afwezigheid kan de teamleider direct vervanging regelen. [Goedkeuringen delegeren](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### Van Touchless Intelligence naar de betrokken documenten

Selecteer een reden voor handmatige verwerking, een periode en een documenttype. Open vervolgens **Documenten**. In het zijpaneel blijven de reden, het betrokken onderdeel, het aantal documenten en de filters zichtbaar. Zoek op leverancier om te zien of het probleem bij meerdere documenten speelt. Bij een voorgestelde wijziging toont de detailweergave het probleem en een voorbeeld. Het toepassen van een bewerkte selectie wordt nog getest.

[Het dashboard gebruiken](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [Touchless Intelligence: Wijzigingsvoorstellen en rapporten](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### Workflows, informatieverzoeken en exports

* **Een workflow terugvinden.** Zoek in het logboek op document-ID en open het in een apart venster om het dashboard in beeld te houden. Een notitie op een workflowkaart geeft collega’s uitleg bij de stap. Of de notitie na opslaan en heropenen behouden blijft, moet nog worden gecontroleerd. [Workflowlogboeken](../../administration-and-setup/workflow/workflow-logs.md)
* **Lopende workflows herstarten.** Selecteer één of meer documenten en kies welke workflows opnieuw moeten starten. Het selectievenster is getest. Uitvoering, rechten en registratie moeten nog worden gecontroleerd.
* **Ontbrekende gegevens opvragen.** Met *Pending Input* kan de ontvanger antwoorden terwijl het document alleen-lezen blijft. Daarna gaat het document terug naar het team. Dit traject is getest in de sandbox. E-mail, herinneringen en het verstrijken van de termijn staan nog open. [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **Een exportbestemming opnieuw proberen.** Accepteert het archief het document maar weigert het ERP het, dan hoort de herhaling alleen naar het ERP te gaan. De wijziging zit in de kandidaatversies. Een integrale test met een gedeeltelijke fout staat nog open.

### Inkooporders en e-facturen

* **Orderregels controleren.** De PDF en de ordergegevens kunnen onafhankelijk scrollen. Op smalle schermen staat de PDF boven de gegevens. Per documenttype kan de lijst tot afstembare regels worden beperkt, met de optie om alles te tonen. De standaardselectie is getest. De volledige test met het filter aan staat nog open. [Dashboard voor inkooporders](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **De herkomst van een waarde nagaan.** De historie van een kopveld kan laten zien wanneer extractie, een regel, een script of stamgegevens een waarde hebben geleverd. Sommige combinaties worden nog onderzocht. Scripts kunnen de oorspronkelijke elektronische factuurinhoud lezen, ook gegevens die in de weergave ontbreken. De selectie van dit veld in de regeleditors wordt nog gecontroleerd.

## Partners en advies

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v3/nl.mp4" %}

**Hoeveel tijd houd je over voor klanten?** Vraag Company Brain naar de juiste passage in de geüploade klanthandleiding. De DocBits-chat helpt instellingen controleren. Gebruik MCP om doelvelden te vergelijken en open punten voor de overdracht te verzamelen. De klant controleert de ontvangst in het ERP en keurt wijzigingen goed.

> Schatting voor een terugkerende inrichting met een bestaande Infor-koppeling, gecontroleerd veldprofiel en voorbereid sjabloon. Er is nog geen tijdstudie uitgevoerd.

| Handmatig | Met chat | Met MCP |
| ---: | ---: | ---: |
| 240 min | 175 min | 159 min |

In dit voorbeeld daalt de geschatte tijd voor het vergelijken van velden van 60 naar 32 minuten. Deze besparing is al in het totaal verwerkt.

Tien volledige inrichtingen met MCP kunnen per maand 13,5 uur besparen vóór aftrek van voorbereiding en herstelwerk.

[**Testmodule**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · Herhaal en beoordeel een opgeslagen test in DocBits of via een gekoppelde MCP-agent. De extra tijdwinst door hergebruik van teststappen is niet meegerekend. Junioren kunnen vragen stellen zonder menu’s en veldnamen uit het hoofd te leren.

Voor het Infor-voorbeeld zijn de juiste functies en rechten nodig. Voor tests via MCP schakelt een organisatiebeheerder extern starten in onder **Instellingen → Testing → Invoer** en laat het tabblad open.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [Instellingenassistent](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## Verbeteringen

Met de lay-outeditor kunt u wijzigingen ongedaan maken, opnieuw uitvoeren en vooraf bekijken. Dashboardexports gebruiken getallen en Excel-datums, zodat u meteen kunt rekenen en sorteren.

* **Lay-outs en instellingen.** Open in het overzicht een bestaande lay-out zonder een nieuwe aan te maken. De instellingenassistent toont wie een instelling heeft uitgezet en wanneer, als dit in de historie staat.
* **eDocs en e-mailaccounts.** De elektronische formaten zijn per land gegroepeerd, met een voorbeeld voor XML, JSON en PDF. In het bewerkscherm van een OAuth-account kan het clientgeheim worden vervangen. Het scherm is gecontroleerd. Een import na rotatie moet nog worden getest.
* **Live Testing.** Importeer een JSON-testsjabloon in de aangemelde browser of start een test via MCP. Na verwijderen, ongedaan maken of verplaatsen van opgenomen stappen komen de stapnummers overeen met het logboek. [Sjablonen](../../administration-and-setup/setup/testing/testing-module/templates.md)

## Prestaties

De app vraagt abonnementsgegevens één keer per sessie op en laadt saldi alleen wanneer dat nodig is. Bij het opslaan verwijdert DocBits alleen de betrokken cache-items en worden uitgelezen waarden niet dubbel verwerkt.

In een sandboxtest met een synthetisch document van 10,02 MB kostte de voorbereiding van de gegevens **54,8% minder tijd**. De totale tijdwinst hangt af van de omvang van het document, de regels en de systeembelasting.

* **App starten.** Twee nieuwe sandboxsessies deden elk één aanvraag voor abonnementsgegevens. Acht gemeten aanvragen duurden 50–118 ms, gemiddeld 77,9 ms. Het saldo wordt apart geladen bij het openen van het verbruiksoverzicht.
* **Document opslaan.** In de bovenstaande proef daalde de voorbereidingstijd van 84,6–93,7 ms naar 36,9–41,0 ms. Bij 762 waargenomen opslagacties trad geen fout bij het opschonen op. Op vier API-instanties is vastgesteld dat alleen de betrokken cachegegevens werden gewist.
* **Parallelle verwerking.** De API bundelt opvragingen voor stamgegevensaliassen en validatieregels. Automatisch schalen houdt nu rekening met wachtend werk met normale prioriteit. Het herstel van de zoekindex gaat na de eerste batch verder en slaat organisaties met uitgeschakeld vectorzoeken over. Het productie-effect kan na de uitrol worden gemeten.

## Opgeloste fouten

* Bij CII-facturen tellen prijstoeslagen mee in de toeslagen per regel en in het totaal van de toeslagen in de factuurkop.
* De instelling voor splitsen op barcode of QR-code blijft na het herladen bewaard. De lijst met toegewezen gebruikers springt bij het scrollen niet meer terug naar boven.
* Wanneer u een grote inkooporder opnieuw importeert, blijven de orderregels behouden. Als een workflow de maximale nestdiepte bereikt, verschijnt de reden waarom de uitvoering stopt.

* **Extractie en orderafstemming.** Een tijdelijke time-out bij het laden van de extractiestructuur leidt tot een nieuwe poging. Een als tekst aangeleverde hoeveelheidstolerantie blokkeert de export niet meer. In staging werd dezelfde order met 7.000 regels tweemaal geïmporteerd met behoud van alle regels.
* **Dashboard en leveranciers.** Een directe link opent het workflowlogboek ook als het document buiten de zichtbare resultaten valt. Het venster voor een nieuwe leverancier opent ook nadat een oud aangepast veld is verwijderd. Taakdatums volgen de lokale volgorde van dag en maand.
* **Rapportage en export.** De Touchless-diagnose gebruikt de volledige tellingen van de server. Bij de geteste dubbele export legt een melding de blokkering uit. De batchexport van het dashboard geeft de vergrendeling voor de tijdslimiet vrij. Op een eerdere sandboxversie waren er in acht uur 472 runs zonder time-out.

## De release in cijfers

* **1.804 pull requests voor deze release**, van 17 november tot 11 december 18.05 uur CET. Hiervan horen 1.751 bij de 16 services en 53 bij het nieuwe Company Brain-pakket. In alle 17 repositories samen werden 4.679 PR’s gemerged, inclusief werk buiten de vergeleken versies.
* **15.392 testdefinities toegevoegd en 2.528 verwijderd**, netto 12.864 erbij in de 16 repositories. In 594 afzonderlijke QA-rapporten stonden 1.855 nieuw gedocumenteerde testgeval-ID’s en 9.097 stappen met een resultaat.
* **Minstens 486.712 geautomatiseerde testuitvoeringen** leverden een resultaat op in de EU- en VS-sandboxen. Er slaagden er 480.502 en er mislukten er 6.210. Daarnaast werden er 7.701 overgeslagen. Herhalingen over verschillende builds tellen mee. Bij 49.561 uitvoeringen met resultaat kwam de bronrevisie of bestandsboom overeen met die van een kandidaatversie.

De laatste controles omvatten de rechten bij de tweede goedkeuringsstap, het opnieuw uitvoeren van een gedeeltelijk geslaagde export, OCR-verwerking en de activering van Company Brain en scheiding van brontoegang per organisatie.

## Productie- en sandboxversies op 11 december

Beide omgevingen melden 15/15 geladen services. Ideas vermeldt ook een versie, zonder statusindicator. Bij Auth Bridge verschillen alleen de versie- en uitrolmarkeringen in de bronbestanden. De 53 PR’s van Company Brain komen boven op de aantallen in de tabel.

| Onderdeel | Productie | Kandidaat in sandbox | PR’s in deze release |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[Releaseopmerkingen](README.md) · [VESTA novemberrelease V2611](vesta-hotfix-18-november-2026.md)
