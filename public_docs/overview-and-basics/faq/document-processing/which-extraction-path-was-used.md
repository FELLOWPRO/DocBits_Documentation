# Welk extractiepad is gebruikt?

"Waarom ziet deze tabel er zo uit?" beantwoordt u door uit te zoeken *wat* DocBits voor dit document heeft gedaan: opgeslagen regels, de AI-tabel, welke AI-tier, en waar het misging. Deze pagina is de checklist die support en partners doorlopen voordat ze een configuratie wijzigen.

## 1. Bekijk de tabbladen op het validatiescherm

Open het document en kijk naar de tabbladen boven de regelitemtabel:

| Wat u ziet | Pad |
|---|---|
| Rijen in het tabblad **Geëxtraheerde tabel** | Regelgebaseerd pad. De leverancier heeft een getrainde tabel; de rijen komen uit de opgeslagen coördinaatregels en de AI was er niet bij betrokken (behalve voor kolommen met *Gebruik AI*). |
| Rijen in het tabblad **AI-geëxtraheerde tabel**, veld *Labels* eronder | AI-pad. Geen opgeslagen regels kwamen overeen; de AI-tabelextractie heeft de rijen geproduceerd, met de AI-tier van de organisatie of de tier die voor deze leverancier is ingesteld onder *Meer instellingen* → *Leverancierspecifiek AI-model*. |
| Het tabblad **AI-geëxtraheerde tabel** is grijs weergegeven, tooltip *Tabel AI gedeactiveerd: Er is een op maat getrainde tabel in gebruik.* | Dit document heeft geen AI-tabel. Opgeslagen regels hebben de tabel geproduceerd, of de AI heeft er geen teruggegeven. De tooltip is in beide gevallen gelijk; controleer de rijen in het andere tabblad. |
| Helemaal geen tabeltabbladen | Beide tabelinstellingen zijn voor de organisatie uitgeschakeld; niets heeft de tabel geëxtraheerd. |
| *Geen regelposten gevonden* | Het pad is uitgevoerd, maar heeft geen rijen gevonden (geen leesbare tekst, geen tabel op de pagina, of de regels kwamen niet overeen met deze lay-out). |

Koptekstvelden hebben hun eigen bronpictogram naast de waarde. De tekst verschijnt wanneer u het pictogram aanwijst. Deze beschrijft het koptekstveld, niet de tabel.

| Tekst bij het pictogram | Waar de waarde vandaan komt |
|---|---|
| *Herkend door de AI* | De AI heeft de waarde uit het document gelezen. |
| *Gevonden door een getrainde regel* | DocBits heeft de waarde geleerd van een eerder document of een eerdere keuze. |
| *Getrainde regel* | Een opgeslagen extractieregel heeft de waarde op de getrainde positie gelezen. |
| *Afkomstig van de elektronische factuur* | De waarde komt uit de XML- of EDI-gegevens van het document en is niet van de pagina gelezen. |
| *Berekend op basis van andere velden* | DocBits heeft de waarde berekend. |
| *Ingevuld vanuit stamgegevens* | De waarde komt uit de stamgegevens. Een specifiekere tekst kan de stamgegevenstabel noemen of aangeven dat de waarde uit de inkooporder komt. |
| *Niet geregistreerd* | Voor deze waarde is geen bron opgeslagen. |

## 2. Controleer de configuratie van de leverancier

* **Settings → Document Processing → Classificatie en extractie → AI-model**: de tabel onder de keuzelijst toont elke leverancier met een opgeslagen model of training. Een leverancier in deze lijst met *trainingsgegevens* heeft opgeslagen regels; *trainingsgegevens resetten* verwijdert ze.
* **Settings → Document Processing → OCR Settings**: *Gebruik E-Text indien beschikbaar* en *Gebruik AI-gegevens voor tabellen* bepalen welke tekst de extractie te zien krijgt. Een leverancier kan E-Text overschrijven onder *Meer instellingen* op het validatiescherm.
* **Settings → Document Processing → Document Types → Table Columns**: de vlaggen Verborgen, Verplicht en *Gebruik AI*. Een verborgen kolom wordt nooit gevuld; een kolom met *Gebruik AI* wordt door de AI gevuld, ook voor leveranciers met regels.

## 3. Reproduceren zonder de UI (API / MCP)

Met API- of MCP-toegang kunt u dezelfde vragen programmatisch stellen:

| Vraag | Tool |
|---|---|
| Wat heeft DocBits in totaal geëxtraheerd? | `get_document(doc_id)`: status en de volledige `extracted_data` met koptekstvelden en tabellen. |
| Is deze tabel door de AI geproduceerd? | `get_extracted_tables(doc_id)`: elke tabel bevat `is_ai_table: true/false`. |
| Wat geven de regels, wat geeft de AI? | `get_table_extraction_report(doc_id, mode="nonai")` en nogmaals met `mode="ai"`; het rapport toont voor elk pad de geconfigureerde structuur, de geëxtraheerde rijen en het paginavoorbeeld. Vergelijk de twee. |
| Welke run heeft de tabel geproduceerd, met welke instellingen? | `extraction_evidence` in het antwoord van `get_table_extraction_report(doc_id)`: `saved_document_runs` bevat de gegevens die bij het document zijn opgeslagen, `report_runs` de runs voor dit rapport, `current_organization_policy` de huidige instelling. Bij oudere documenten kan `historic_evidence_available` `false` zijn; de opgeslagen run is dan onbekend. |
| Hoe worden de tabellen van deze leverancier in het algemeen geëxtraheerd? | `get_table_extraction_report(supplier_number="…", scope="supplier")`, zonder `doc_id`: overzicht van de documenten van de leverancier, eventueel beperkt met `start_date`, `end_date` en `limit`. |
| Welke kolommen zijn geconfigureerd, met welke vlaggen? | `get_table_config(doc_type)` |
| Maakt de AI-tier verschil? | `compare_table_extraction_models(supplier_number, doc_id)` voert Full, Fast en Nexus uit op hetzelfde document van de leverancier. Er wordt niets opgeslagen; de AI-aanroepen worden in rekening gebracht. |
| De extractie op dit document opnieuw uitvoeren | `extract_table_ai(doc_id)` (AI) of `restart_document(doc_id)` (hele pipeline). |
| Wat heeft de pipeline voor dit document gelogd? | `get_document_logs(doc_id)` |

De DocBits MCP-tools worden beschreven onder [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md).

## 4. Lees de logs

Open **Instellingen → Systeem & Beheer**. Afhankelijk van uw DocBits toont het menu een van deze twee pagina's:

* **Activiteitenregistratie** toont de gebeurtenissen van de DocBits-services. Filter op de bestandsnaam of het ID van het document in *Zoek logs* en gebruik het filter *Dienst*.
* **Activiteiten en controle** vervangt Activiteitenregistratie. Op het tabblad *Systeem* staat onder *Problemen met documenten* wat er bij welk document is misgegaan. Deze pagina heeft geen zoekfunctie voor logs en geen servicefilter.

Als u een DocBits MCP-verbinding hebt ingesteld, geeft `get_document_logs(doc_id, hours=24, services="api-celery,extraction-service")` de logregels van deze services terug, ongeacht welke pagina uw menu toont. Zonder `hours` wordt slechts één uur teruggekeken; het maximum is 168.

Voor een tabelvraag:

* De documentstappen draaien in `api-celery`, de tabelextractie in `extraction-service` en de tekstherkenning in de services waarvan de naam met `ocr` begint. Kijkt u alleen naar de service `api`, dan mist u deze logregels. Het filter *Dienst* toont alleen services die in de afgelopen 30 dagen iets voor uw organisatie hebben gelogd.
* Een normale run logt, in deze volgorde: document ontvangen → OCR / E-Text → classificatie → veldextractie → tabelextractie (regels opzoeken, daarna AI wanneer geen regels overeenkomen) → validatie → statuswijziging. De stap die ontbreekt of een fout meldt, is de stap waar u naar moet kijken.

## 5. Beslissen: configuratie, gegevens of bug

| Symptoom | Meest waarschijnlijk | Volgende stap |
|---|---|---|
| Tabel klopt voor leverancier A, niet voor leverancier B, zelfde documenttype | Lay-outspecifiek: de lay-out van B heeft geen regels, of oude regels die er niet meer mee overeenkomen | Train de tabel van B eenmalig (of verwijder de regels van B zodat de AI het overneemt). |
| Tabel klopt voor geen enkele leverancier sinds een bepaalde datum | Organisatie-instelling gewijzigd (AI-tier, gestructureerde extractie, vision, tabelkolommen) | Vergelijk de instellingen met de wijzigingsdatum; start één document opnieuw om het te bevestigen. |
| Zelfde document: regelpad leeg, AI-pad correct | De regels komen niet overeen met deze lay-outvariant | Train opnieuw met dit document, of verwijder de regels. |
| Zelfde document: beide paden leeg | Geen leesbare tekst (scan zonder OCR-tekst, pdf met alleen afbeeldingen) | OCR-weergave op het validatiescherm; schakel E-Text in als de pdf een tekstlaag heeft; probeer een andere OCR-versie. |
| Eén kolom verkeerd op elke rij, de rest klopt | Kolomkoppeling of vlag *Gebruik AI* | Tabelkolominstellingen; koppel opnieuw in de tabeltraining. |
| Rijen ontbreken bij pagina-einden of na een subtotaal | Lay-out die de AI of de regels niet hebben gevolgd | Train de tabel met een document van meerdere pagina's; voeg een tag toe zoals *"table continues on page 2"*. |
| Extractiestap ontbreekt in de logs, document blijft hangen in *running* | Infrastructuur (achterstand bij de workers), geen configuratie | Controleer de openstaande taken (`get_pending_tasks_detail` via MCP) en neem contact op met support met het document-ID. |

## Wat u naar support stuurt

* Document-ID en organisatie
* Welk tabblad de rijen bevat (Geëxtraheerde tabel / AI-geëxtraheerde tabel / geen) en de gebruikte AI-tier
* Of de leverancier opgeslagen regels heeft en wanneer die voor het laatst zijn opgeslagen
* Eén voorbeelddocument waar het werkt en één waar het niet werkt, als u beide hebt

## Gerelateerde pagina's

* [Tabel Extractie Probleemoplossing](table-extraction-troubleshoot.md): extractiekwaliteit, OCR, E-Text, tabelmeldingen
* [Training Line Fields / Tabeltraining](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md)
* [AI Tabel](../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Activiteitenregistratie](../../../administration-and-setup/settings/log-settings/README.md)

**Welke methode herkende de waarde?** · [Foutanalyse](../../../practice/50-cases.md#set-6)
