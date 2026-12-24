# Voorbeelden

Zodra DocBits MCP is verbonden (zie [Installatie en configuratie](setup-and-configuration.md)), praat u in gewone taal met uw assistent — die kiest zelf de juiste DocBits-tools voor u. Hieronder staan realistische dingen die klanten doen, met het soort prompt dat u zou typen en de tools die de assistent op de achtergrond gebruikt.

{% hint style="info" %}
Deze werken hetzelfde in Claude Code, Gemini CLI en Codex — de prompts zijn natuurlijke taal, geen commando's.
{% endhint %}

## Snel hulp krijgen in de DocBits-chat

Open **Instellingen** in DocBits en klik op de **gloeilamp**. Stel op de juiste pagina een korte vraag en druk op **Enter**. U hoeft geen toolnaam te kennen. De assistent gebruikt soms Engelse namen. Volg dan de Nederlandstalige kaart onder het antwoord. De beelden tonen de navigatie in een testorganisatie en bewijzen geen MCP-aanroep.

Uw taak bepaalt de vraag. Voor de chat hebt u toegang tot de instellingen en een ingeschakelde assistent nodig. Alleen organisatiebeheerders kunnen voorgestelde wijzigingen bevestigen. Hebt u geen toegang, stuur de vraag dan door naar uw beheerder. De validatieassistent in een document legt blokkerende velden uit en kan geen instellingen wijzigen.

### Klant · facturen ontbreken

> Is de FTP-import actief en waar vind ik de instelling FTP Import? Geen verbindingsgegevens tonen en niets wijzigen.

Open de importpagina en vraag of de FTP-import actief is. Open via de kaart de instelling. Controleer de verbinding en de laatste import. Ook als er geen aanmeldfouten zijn, kan de import zijn mislukt.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-nl.png" alt="Instellingenassistent · Is de FTP-import actief en waar vind ik de instelling FTP Import?" width="375"><figcaption><p>Instellingenassistent · Is de FTP-import actief en waar vind ik de instelling FTP Import?</p></figcaption></figure>

### Junior consultant · creditnota’s instellen

> Waar vind ik de veldinstellingen voor creditnota’s (CREDIT_NOTE)? Toon de link zonder iets te wijzigen.

Vraag bij de documenttypen waar de velden voor creditnota’s staan. Open de kaart voor velden en controleer de juiste veldgroep voordat u een nieuw veld toevoegt.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-nl.png" alt="Instellingenassistent · Waar vind ik de veldinstellingen voor creditnota’s (CREDIT_NOTE)?" width="375"><figcaption><p>Instellingenassistent · Waar vind ik de veldinstellingen voor creditnota’s (CREDIT_NOTE)?</p></figcaption></figure>

### Senior consultant · een regel controleren

> Waar vind ik het uitvoeringslogboek van aangepaste validatieregels (Rule Execution Log)? Toon de link zonder iets te wijzigen.

Open het genoemde logboek en zoek de uitvoering op met de document-ID. Achterhaal welke regel het veld heeft gemarkeerd voordat u een wijziging overweegt.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-nl.png" alt="Instellingenassistent · Waar vind ik het uitvoeringslogboek van aangepaste validatieregels (Rule Execution Log)?" width="375"><figcaption><p>Instellingenassistent · Waar vind ik het uitvoeringslogboek van aangepaste validatieregels (Rule Execution Log)?</p></figcaption></figure>

### Senior consultant · afwijking bij een inkooporder

> Waar controleer ik de toleranties voor hoeveelheid en eenheidsprijs bij het koppelen van inkooporders (PO Matching)? Wijzig niets.

Open de instellingen van het documenttype. Vergelijk de toleranties voor hoeveelheid en eenheidsprijs met het document. Controleer de maateenheid voordat u de grenzen aanpast.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-nl.png" alt="Instellingenassistent · Waar controleer ik de toleranties voor hoeveelheid en eenheidsprijs bij het koppelen van inkooporders (PO Matching)?" width="375"><figcaption><p>Instellingenassistent · Waar controleer ik de toleranties voor hoeveelheid en eenheidsprijs bij het koppelen van inkooporders (PO Matching)?</p></figcaption></figure>

### Organisatiebeheerder · QR-code-extractie wijzigen

> Stel voor om de extractie van QR-codes (QR_CODE_EXTRACTION) uit te schakelen. Toon de wijziging ter bevestiging.

Vraag wat er verandert als u de extractie van QR-codes uitschakelt. De technische naam op de afbeelding is optioneel. De koppeling opent de instelling. **Toepassen** opent het voorbeeld.

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-nl.png" alt="Organisatiebeheerder · QR-code-extractie wijzigen" width="375"><figcaption><p>Organisatiebeheerder · QR-code-extractie wijzigen</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-nl.png" alt="Voorbeeld van de QR-code-extractie voor de hele organisatie" width="375"><figcaption><p>Voorbeeld van de QR-code-extractie voor de hele organisatie</p></figcaption></figure>

Controleer de organisatie en de wijziging van **aan naar uit**. Als u annuleert, zoals in dit voorbeeld, blijft de waarde gelijk. Bevestig pas nadat u de wijziging hebt gecontroleerd en goedgekeurd. Lees de waarde opnieuw. Controleer hoeveel tijd u hebt om de wijziging ongedaan te maken als deze optie beschikbaar is.

## Bekijk de video-voorbeelden

Zie [DocBits MCP in de praktijk](video-examples/README.md): dagelijks werk, beheer, workflowplanning en Infor-inzichten met grafieken en ochtendbriefings.

## De werkwachtrij triëren

> *"Hoeveel documenten wachten op validatie, en van welke typen zijn ze?"*

Gebruikt `get_pending_documents_count`, `get_pending_tasks_detail`, `get_top_document_types`. De assistent vat de achterstand samen en kan op elk document inzoomen.

> *"Toon me de facturen die vandaag een fout gaven en vertel me waarom."*

Gebruikt `search_documents` / `query_document_dashboard` + `get_document_logs` om documenten met fouten te vinden en de fout uit de logs te verklaren.

## Een document vinden en inspecteren

> *"Open factuur INV-2026-00231 en toon de geëxtraheerde velden en de factuurregels."*

Gebruikt `get_document_by_name`, `get_extracted_fields`, `get_extracted_tables`. De assistent geeft de kopgegevens en de tabel terug en kan met `get_page_image` het paginabeeld ophalen als u de bron wilt zien.

> *"Zoek alle documenten van leverancier 'ACME GmbH' van vorige maand boven € 10.000."*

Gebruikt `search_documents` / `query_document_dashboard` met filters per veld.

## Corrigeren en goedkeuren

> *"Zet bij document 84213 het PO-nummer op 4500098123 en de vervaldatum op 2026-07-15, en valideer het daarna."*

Gebruikt `update_document_fields` en daarna `validate_document`. De assistent meldt eventuele validatiefouten zodat u ze kunt oplossen.

> *"Valideer document 84213 en exporteer het naar het ERP, maar toon me eerst de exportvoorvertoning."*

Gebruikt `get_export_preview` en daarna `validate_and_export` zodra u bevestigt.

## Een tabelextractie herstellen

> *"In de tabel met artikelregels op deze pakbon ontbreken twee rijen; extraheer hem opnieuw met AI, verberg de kolom *Charges* en houd dat vast voor de volgende pakbonnen met deze lay-out."*

Gebruikt `extract_table_ai` om de AI-tabel op het document opnieuw uit te voeren, `apply_ai_table_formatting` om de kolom te verbergen en `save_table_training_rules` om het resultaat voor de herkende lay-out op te slaan; de volgende pakbon met deze lay-out wordt op dezelfde manier geëxtraheerd. `get_extracted_tables` toont de uiteindelijke tabel. Nuttig voor documenten waarbij de regelgebaseerde extractie rijen heeft gemist.

## Analyses en rapportage

> *"Geef me een samenvatting voor het management voor deze maand: volumetrend, touchless-percentage en de top 5 documenttypen."*

Gebruikt `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Ideaal voor een snelle update aan het management zonder het dashboard te openen.

## E-facturatie (eDocs)

> *"Welke formaten voor elektronische facturen zijn voor ons ingeschakeld, en wordt dit ZUGFeRD-bestand correct geëxtraheerd?"*

Gebruikt `list_electronic_document_types` + `test_electronic_document` en daarna `verify_electronic_documents` om de geëxtraheerde velden te bevestigen.

## Configuratiewijzigingen

> *"Schakel QR-code-extractie in voor onze organisatie en bevestig dat de voorkeur is ingesteld."*

Gebruikt `set_preference` (waardoor de cache automatisch wordt gewist) + `get_preference` om te bevestigen. De sleutels voor documentextractie staan onder [Voorkeurssleutels](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#voorkeurssleutels).

> *"Toon onze documenttypen en de veldinstellingen voor 'Invoice'."*

Gebruikt `list_document_types` + `get_field_settings`.

## Instellingen controleren en problemen onderzoeken met MCP

Bekijk welke hulpmiddelen uw verbinding aanbiedt. Dit hangt af van uw versie, rechten en actieve modules. De schermafbeeldingen laten zien waar u de resultaten in DocBits controleert. Bevestig elke wijziging afzonderlijk, ook als u deze terugdraait.

### Welke documenttypen veranderen?

> Toon de huidige instellingen voor creditnota’s en een voorbeeld van de wijzigingen. Wacht op mijn toestemming.

![Documenttypen met aparte schakelaars voor activering en extractie](../../.gitbook/assets/doctypes-activation-20261207-nl.png)

Controleer de rij en de schakelaar. Vraag een nieuw voorbeeld aan als de huidige waarde verandert.

| Taak|MCP-hulpmiddelen |
| --- | --- |
| Instelling zoeken|`find_setting` zoekt instellingen. `run_config_checks` controleert de configuratie. `search_docs` doorzoekt de openbare documentatie. |
| Eén waarde wijzigen|`apply_setting` toont een voorbeeld. Na toestemming slaat `confirm_setting_change` de waarde op. `undo_setting_change` herstelt de vorige waarde. |
| Samenhangende instellingen wijzigen|Controleer de gevolgen met `preview_settings_action`. Bevestig met `confirm_settings_action` en gebruik `undo_settings_action` om de wijziging na toestemming terug te draaien. |

### Waarom ontbreken er importen?

> Vergelijk fouten bij e-mail en FTP zonder verbindingsgegevens te tonen of iets te wijzigen.

![FTP-importopties voor bestandsselectie en nieuwe pogingen](../../.gitbook/assets/import-ftp-wizard-options-20261207-nl.png)

Controleer het bestandsnaampatroon en de wachttijd tussen pogingen. Het verbindingsoverzicht bevat geen paden of patronen.

| Taak|MCP-hulpmiddelen |
| --- | --- |
| Bronnen controleren|`read_import_email` toont de postvakken. `read_import_ftp` toont de FTP-status en mislukte pogingen. Vergelijk beide met de laatste geslaagde import. |

### Waarom is een veld gemarkeerd?

> Toon de opgeslagen resultaten voor deze factuur. Test één regel zonder wijzigingen op te slaan.

![Logboek van regeluitvoeringen met filters voor document en resultaat](../../.gitbook/assets/rule-execution-logs-page-20261207-nl.png)

Zoek de uitvoering in NOVA op document-ID. Een actieve regel is niet noodzakelijk uitgevoerd.

| Taak|MCP-hulpmiddelen |
| --- | --- |
| Resultaten bekijken|`list_validation_rules` toont de regels voor het documenttype. `explain_document_rules` verklaart de opgeslagen resultaten. |
| Eén regel testen|Geef `document_id` en precies één van `rule_id` of `rule` door aan `test_validation_rule`. Bekijk verbetervoorstellen afzonderlijk met `list_improvement_requests`. |

### Waarom is de inkooporder niet gekoppeld?

> Controleer of de order is ontvangen en toon terugkerende afwijkingen voor deze leverancier. Laat de toleranties ongewijzigd.

![Orderinstellingen met toleranties voor hoeveelheid en eenheidsprijs](../../.gitbook/assets/doc-type-settings-po-card-20261207-nl.png)

Controleer de maateenheid voordat u een hogere tolerantie overweegt.

| Taak|MCP-hulpmiddelen |
| --- | --- |
| Import controleren|`get_po_sync_status` zoekt het exacte ordernummer. `read_po_matching` toont de huidige instellingen voor de koppeling. |
| Patronen herkennen|`touchless_get_po_match_patterns` gebruikt `supplier_key` om mislukte automatische koppelingen te analyseren die gebruikers in de afgelopen 90 dagen handmatig hebben hersteld. |

## Status en diagnose

> *"Zijn de DocBits API en de verwerkingsworker op dit moment gezond? Als wie ben ik verbonden?"*

Gebruikt `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Tips

- **Wees specifiek over het document** — een ID of exacte bestandsnaam is het snelst; anders zoekt de assistent eerst.
- **Vraag om een voorvertoning voordat u exporteert** — `get_export_preview` toont een samenvatting van de koptekstvelden en gekoppelde regels voordat `validate_and_export` de export start. Het is niet het bestand dat naar het ERP wordt verzonden.
- **Machtigingen gelden** — de assistent kan alleen doen wat uw DocBits-gebruiker of API-sleutel mag doen. Goedkeuringen en exports respecteren uw rol en ACL's.
- **Voorzichtigheid in productie** — de MCP werkt op echte gegevens. Geef in klant- en productieomgevingen de voorkeur aan lees- en voorvertoningsacties en bevestig voordat u goedkeurt, exporteert of verwijdert.
