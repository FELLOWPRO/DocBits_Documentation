# Voorbeelden

Zodra DocBits MCP is verbonden (zie [Installatie en configuratie](setup-and-configuration.md)), praat u in gewone taal met uw assistent — die kiest zelf de juiste DocBits-tools voor u. Hieronder staan realistische dingen die klanten doen, met het soort prompt dat u zou typen en de tools die de assistent op de achtergrond gebruikt.

{% hint style="info" %}
Deze werken hetzelfde in Claude Code, Gemini CLI en Codex — de prompts zijn natuurlijke taal, geen commando's.
{% endhint %}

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

> *"In de tabel met artikelregels op deze pakbon ontbreken twee rijen; extraheer hem opnieuw met AI, verberg de kolom *Charges* en houd dat vast voor deze leverancier."*

Gebruikt `extract_table_ai` om de AI-tabel op het document opnieuw uit te voeren, `apply_ai_table_formatting` om de kolom te verbergen en `save_table_training_rules` om het resultaat voor de leverancier op te slaan; de volgende pakbon van die leverancier wordt op dezelfde manier geëxtraheerd. `get_extracted_tables` toont de uiteindelijke tabel. Nuttig voor documenten waarbij de regelgebaseerde extractie rijen heeft gemist.

## Analyses en rapportage

> *"Geef me een samenvatting voor het management voor deze maand: volumetrend, touchless-percentage en de top 5 documenttypen."*

Gebruikt `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Ideaal voor een snelle update aan het management zonder het dashboard te openen.

## E-facturatie (eDocs)

> *"Welke formaten voor elektronische facturen zijn voor ons ingeschakeld, en wordt dit ZUGFeRD-bestand correct geëxtraheerd?"*

Gebruikt `list_electronic_document_types` + `test_electronic_document` en daarna `verify_electronic_documents` om de geëxtraheerde velden te bevestigen.

## Stamgegevens en leveranciersverrijking

> *"Voeg een nieuwe leverancier (naam, btw, IBAN) toe aan de stamgegevens en voer daarna de leveranciersopzoeking opnieuw uit op document 84500."*

Gebruikt `upsert_vendor_master_data` + `trigger_supplier_lookup`.

## Configuratiewijzigingen

> *"Schakel QR-code-extractie in voor onze organisatie en bevestig dat de voorkeur is ingesteld."*

Gebruikt `set_preference` (waardoor de cache automatisch wordt gewist) + `get_preference` om te bevestigen.

> *"Toon onze documenttypen en de veldinstellingen voor 'Invoice'."*

Gebruikt `list_document_types` + `get_field_settings`.

## Status en diagnose

> *"Zijn de DocBits API en de verwerkingsworker op dit moment gezond? Als wie ben ik verbonden?"*

Gebruikt `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Tips

- **Wees specifiek over het document** — een ID of exacte bestandsnaam is het snelst; anders zoekt de assistent eerst.
- **Vraag om een voorvertoning voordat u exporteert** — met `get_export_preview` bevestigt u de ERP-payload voordat `validate_and_export` die verzendt.
- **Machtigingen gelden** — de assistent kan alleen doen wat uw DocBits-gebruiker of API-sleutel mag doen. Goedkeuringen en exports respecteren uw rol en ACL's.
- **Voorzichtigheid in productie** — de MCP werkt op echte gegevens. Geef in klant- en productieomgevingen de voorkeur aan lees- en voorvertoningsacties en bevestig voordat u goedkeurt, exporteert of verwijdert.
