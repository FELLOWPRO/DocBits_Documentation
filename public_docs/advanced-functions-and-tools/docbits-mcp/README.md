# DocBits MCP

Uw functie geeft geen rechten. U hebt toegang tot de instellingen nodig en de assistent moet zijn ingeschakeld. In een document licht de validatieassistent blokkerende velden toe. MCP gebruikt de rechten van het gekoppelde account.

[Voorbeelden](examples.md) · [50 praktijkvoorbeelden per taak](../../practice/50-cases.md) · [Instellingenassistent](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v1/nl.mp4" %}

DocBits biedt een **Model Context Protocol (MCP)**-server waarmee AI-assistenten met uw documenten, extractie, zoekopdrachten, analyses en configuratie kunnen werken — rechtstreeks vanuit een chat- of codeersessie. Elke MCP-compatibele client kan verbinding maken: **Claude Code**, **Claude Desktop**, **Google Gemini CLI**, **OpenAI Codex** of een eigen integratie.

De server is gekoppeld aan de DocBits API op `/v3/mcp` en is afgebakend tot uw organisatie — elke aanroep wordt uitgevoerd met de rechten van de gebruiker (of API-sleutel) die de verbinding heeft gemaakt.

{% hint style="info" %}
**Endpoint — gebruik uw regio (EU of US):**

- Productie (EU) — `https://eu.api.docbits.com/v3/mcp`
- Productie (US) — `https://us.api.docbits.com/v3/mcp`

Zie [Installatie en configuratie](setup-and-configuration.md) voor de volledige hostmatrix en hoe u zich met OAuth aanmeldt.
{% endhint %}

## Wat kunt u doen?

Met DocBits MCP kan een assistent namens u:

- **Documenten zoeken en lezen** — weergeven, zoeken (full-text en per veld), een document openen, de status, logs, paginabeelden en exportvoorvertoning lezen
- **Met geëxtraheerde gegevens werken** — geëxtraheerde velden en tabellen lezen, veldwaarden corrigeren, tabellen met AI extraheren, valideren, goedkeuren en exporteren naar uw ERP
- **Het dashboard bevragen** — dashboardquery's in natuurlijke taal uitvoeren en zoekmogelijkheden inspecteren
- **Analyses ophalen** — managementsamenvattingen, succespercentages, volumetrends, belangrijkste documenttypen en details over openstaande taken
- **E-facturen (eDocs) verwerken** — typen elektronische documenten weergeven, e-documenten testen en verifiëren, aangepaste extractieattributen beheren
- **Configuratie lezen en wijzigen** — organisatievoorkeuren, documenttypen, veldinstellingen, gebruikers en cache
- **Status controleren** — API- en Celery-status, huidige gebruiker en API-informatie

## Overzicht van tools

DocBits MCP groepeert ruim honderd tools in de onderstaande categorieën (het exacte aantal groeit met elke release; uw assistent toont de actuele set). De meeste komen overeen met bestaande DocBits REST-endpoints; zie de [API-referentie](../../README.md) voor details over verzoek en antwoord. Een assistent kiest op basis van uw verzoek automatisch de juiste tool; de tabellen zijn een overzicht van wat beschikbaar is.

**Effect** geeft aan of een tool alleen gegevens leest (*Lezen*) of iets kan wijzigen (*Schrijven*). Schrijvende tools wijzigen documenten, instellingen of regels van uw organisatie, of starten een verwerking. **Belangrijkste parameters** noemt de belangrijkste parameters; `*` markeert een verplichte parameter.

### Documenten en verwerking

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `list_documents` | Documenten van de organisatie weergeven (filterbaar) | Lezen | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | Een document openen via ID of bestandsnaam | Lezen<br>Lezen | `doc_id`\*<br>`name`\* |
| `upload_document` | Een nieuw document uploaden voor verwerking | Schrijven | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | Huidige pipelinestatus van een document | Lezen | `doc_id`\* |
| `get_document_logs` | Verwerkingslogregels van een document | Lezen | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | Door de servicelogs van de organisatie bladeren | Lezen | `page` |
| `restart_document` | De verwerkingspipeline opnieuw uitvoeren | Schrijven | `doc_id`\* |
| `delete_document` | Een document verwijderen | Schrijven | `doc_id`\* |
| `get_pending_documents_count` | Hoeveel documenten op validatie wachten | Lezen | – |

### Extractie en validatie

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | Geëxtraheerde headervelden lezen | Lezen<br>Lezen | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | Een document openen zoals het validatiescherm dat doet; het volgende uit de wachtrij ophalen | Lezen<br>Lezen | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | Paginabeeld voor visuele controles | Lezen | `doc_id`\*, `page` |
| `update_document_fields` | Veldwaarden corrigeren of instellen | Schrijven | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | Veldvalidatieregels uitvoeren | Schrijven | `doc_id`\* |
| `approve_document` | Een gevalideerd document goedkeuren | Schrijven | `doc_id`\*, `notes` |
| `validate_and_export` | Valideren en daarna exporteren naar het ERP | Schrijven | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | Samenvatting van de koptekstvelden en gekoppelde regels vóór de export; niet het bestand dat naar het ERP wordt verzonden | Lezen | `doc_id`\* |

### Tabelextractie

Alles wat het validatiescherm en de instellingen voor tabelkolommen met regelitemtabellen kunnen doen. Configuratietools wijzigen de documenttypen van de organisatie; extractie- en correctietools werken op één document; regeltools slaan op wat DocBits voor een herkende lay-out heeft geleerd.

#### Configuratie

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `list_tables` | Alle regelitemtabellen van de organisatie, inclusief de overgenomen standaardtabellen | Lezen | – |
| `get_table_config` | Kolommen van een documenttype, met de vlaggen Is vereist / Alleen lezen / Verborgen / Gebruik AI | Lezen | `doc_type`\* |
| `create_table` | Een tweede regelitemtabel aan een documenttype toevoegen | Schrijven | `doc_type_name`\*, `table_name`\* |
| `delete_table` | Een regelitemtabel en de bijbehorende kolommen uit een documenttype verwijderen; standaardtabellen kunnen niet worden verwijderd | Schrijven | `table_id`\* |
| `add_table_column` | Een kolom aan een tabel toevoegen | Schrijven | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | Een kolom uit een tabel verwijderen | Schrijven | `column_id`\* |
| `set_ai_table_config` | Tabelextractie en AI-tabelextractie voor de organisatie in- of uitschakelen en de visionmodus instellen (`off`, `vision`, `hybrid`, `auto`) | Schrijven | `enabled`, `use_vision`, `vision_mode` |

#### Extractie

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `extract_table_ai` | De AI-tabelextractie op een document uitvoeren (tekst of vision) | Schrijven | `doc_id`\*, `table_name` |
| `extract_table_only` | De tabel extraheren zonder de headervelden aan te raken (regels of AI) | Schrijven | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | Regelgebaseerde extractie op basis van coördinaten die u opgeeft, de eerste stap van een tabeltraining via de API | Schrijven | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | Geëxtraheerde regelitemtabellen lezen | Lezen | `doc_id`\*, `table_name` |

#### Correctie

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | Tonen wat een opmaakwijziging met een AI-tabel zou doen, zonder het document of een regel op te slaan | Lezen | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | Een AI-tabel opnieuw opmaken: AI-instructies toevoegen, kolommen hertoewijzen of verbergen | Schrijven | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | De correctie van een gebruiker toepassen op een AI-tabel of een regelgebaseerde tabel | Schrijven | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | Wijzigen welke geëxtraheerde kolom welke geconfigureerde kolom vult; alleen voor regelgebaseerde tabellen | Schrijven | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### Regels

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `list_table_rules` | Alle opgeslagen tabelregels die voor een document gelden | Lezen | `doc_id`\* |
| `save_table_rules` | De coördinatenregels uit `extract_table_nonai` opslaan voor de herkende lay-out | Schrijven | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | De definitieve, gecorrigeerde tabel als regel opslaan, zodat het volgende document met deze lay-out op dezelfde manier wordt geëxtraheerd | Schrijven | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | De opgeslagen regels van de lay-out van het document verwijderen; het volgende document met deze lay-out valt terug op de AI | Schrijven | `doc_id`\* |

#### Rapport

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `get_table_extraction_report` | Hoe de tabel van één document, of de tabellen van één leverancier, zijn geëxtraheerd (regels, AI, model), met een voorvertoning | Lezen | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | Leveranciers waarvoor u het rapport kunt uitvoeren | Lezen | `limit`, `include_configuration` |
| `explain_table_extraction` | Uitleggen hoe de AI-tabel van een document aan de waarden komt: configuratie, uitvoering, kolomtoewijzing en aanbevelingen | Lezen | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | Eén document van een leverancier met de niveaus Full, Fast en Nexus extraheren en de tabellen vergelijken; er wordt niets opgeslagen, de AI-aanroepen worden in rekening gebracht | Lezen | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### Zoeken en dashboard

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | Full-text zoeken en zoeken op bestandsnaam | Lezen<br>Lezen | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | Dashboardquery in natuurlijke taal | Lezen | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | Tonen hoe een query is geïnterpreteerd | Lezen | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | Welke zoekfuncties de organisatie heeft ingeschakeld | Lezen | – |
| `diagnose_document_search` | Waarom een document wel of niet verschijnt bij een bepaalde zoekopdracht, klassiek en full-text naast elkaar | Lezen | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | Of een document aanwezig is in de document-, tekst- en vectorindexen, en wanneer elk is geschreven | Lezen | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | De kolommen op het documentdashboard lezen | Lezen | `dashboard_type`, `doc_type` |

### Touchless Intelligence

Waarom documenten menselijke tussenkomst nodig hebben en wat u kunt wijzigen zodat dit minder vaak nodig is. Elke tool hier is alleen-lezen, behalve `touchless_apply_change`, die precies één vooraf bekeken instellingswijziging doorvoert.

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `touchless_get_summary` | Touchless-scorekaart van de organisatie: hoeveel documenten ongemoeid zijn doorgelopen, per periode en segment | Lezen | `period`, `doc_type` |
| `touchless_list_segments` | Waarden waarop u de cijfers kunt segmenteren (leverancier, documenttype, …) | Lezen | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | Leveranciers gerangschikt naar hoeveel handwerk ze veroorzaken | Lezen | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | Waarom de documenten van één leverancier bij een mens stoppen | Lezen | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | Eén terugkerend probleem en de documenten die het trof | Lezen | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | Volledige touchless-historie van één document | Lezen | `doc_id`\* |
| `touchless_explain_pipeline` | Waar in de pipeline een document of cluster is gestopt | Lezen | precies één van `doc_id`, `issue_signature`; `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | Waarom PO-matching slaagde of mislukte, met de regelset en de tolerantieberekening | Lezen<br>Lezen | precies één van `doc_id`, `issue_signature`; `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | Wat u moet wijzigen, niet alleen wat er misging | Lezen | `supplier_key`, `window` |
| `touchless_list_change_proposals` | Instellingswijzigingen die het touchless-percentage zouden verhogen, met de verwachte winst | Lezen | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | Eén voorstel als proefrun uitvoeren: er wordt niets geschreven | Lezen | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | Eén vooraf bekeken voorstel op de organisatie toepassen | Schrijven | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | Wat een doorgevoerde wijziging uiteindelijk waard bleek | Lezen | `change_id`\*, `window` |

De volledige cyclus, van het vinden van een probleem tot het controleren van een toegepaste wijziging, staat onder [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md).

### Analyses en BI

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `get_executive_summary` | KPI's op hoog niveau voor de organisatie | Lezen | `period` |
| `get_success_rates` | Touchless- / straight-through-percentages | Lezen | `period` |
| `get_volume_trends` | Documentvolume in de tijd | Lezen | `period`, `step` |
| `get_top_document_types` | Meest voorkomende documenttypen | Lezen | `period` |
| `get_pending_tasks_detail` | Details van openstaand werk | Lezen | `max_age_hours` |

### Elektronische documenten (e-facturen)

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `list_electronic_document_types` | Ondersteunde e-factuurformaten (ZUGFeRD, XRechnung, Factur-X, UBL, …) | Lezen | – |
| `test_electronic_document` | Een voorbeeld-e-document classificeren en extraheren | Lezen | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | E-documentextractie verifiëren | Schrijven<br>Lezen | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | Aangepaste extractieattributen beheren | Lezen<br>Schrijven | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### Stamgegevens

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `get_supplier_invoice` | De opgeslagen gegevens van een leveranciersfactuur (BOD) lezen op factuur, leverancier of document | Lezen | precies één van `invoice_id`, `supplier_id`, `document_id` |

### Configuratie, beheer en status

| Tool | Beschrijving | Effect | Belangrijkste parameters |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | Organisatievoorkeuren lezen en wijzigen | Lezen<br>Lezen<br>Schrijven | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | De inrichting van documenttypen en velden inspecteren | Lezen<br>Lezen | –<br>`doc_type`\*, `profile` |
| `list_users` | Gebruikers van de organisatie weergeven | Lezen | – |
| `clear_org_cache` | Gecachte configuratie wissen | Schrijven | – |
| `check_api_health`<br>`check_celery_health` | Servicestatus | Lezen<br>Lezen | –<br>– |
| `get_current_user`<br>`get_api_info` | Identiteit en API-metagegevens | Lezen<br>Lezen | –<br>– |

De sleutels voor documentextractie staan onder [Voorkeurssleutels](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#voorkeurssleutels).

## Volgende stappen

- [**Installatie en configuratie**](setup-and-configuration.md) — verbind Claude Code, Gemini CLI of Codex (met aanmelding of API-sleutel)
- [**Voorbeelden**](examples.md) — echte dingen die klanten de assistent laten doen
- [**Elektronische documenten (eDocs)**](../edocs-mcp/README.md) — verdieping in de eDoc-tools: verwerking van e-facturen inspecteren/testen en aangepaste extractie-/voorvertoningsregels beheren (zelfde endpoint, zelfde aanmelding)
- [**Workflows en kaarten (DocFlow)**](docflow-mcp/README.md) — geavanceerde workflows en partnerkaarten beheren

{% hint style="info" %}
**Eén MCP voor alles.** De eDoc-tools en de tools voor **Workflows en kaarten (DocFlow)** draaien op **hetzelfde** endpoint `api.docbits.com/v3/mcp` met dezelfde DocBits-aanmelding. DocFlow-tools verschijnen daar met het voorvoegsel `docflow_` (bijvoorbeeld `docflow_list_workflows`); de DocFlow-pagina documenteert ze onder hun kale namen. Rechtstreeks verbinden met de DocFlow-host is nog steeds mogelijk, maar niet langer nodig.
{% endhint %}

[DocBits configureren met Claude of Codex](configuration-with-claude-or-codex.md): verbinding, prompts, voorbeelden, wijzigingen met versiebeheer, controles en terugdraaien.
