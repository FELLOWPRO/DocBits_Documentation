# DocBits MCP

Die Berufsbezeichnung verleiht keine Rechte. Für den Einstellungsassistenten benötigen Sie Zugriff auf die Einstellungen und eine Freischaltung. Im Dokument erklärt der Validierungsassistent blockierte Felder. Für eine Verbindung über MCP gelten die Rechte des verbundenen Kontos.

[Beispiele](examples.md) · [50 Praxisfälle nach Aufgabe](../../practice/50-cases.md) · [Einstellungs-Assistent](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v2/de.mp4" %}

DocBits stellt einen **Model Context Protocol (MCP)**-Server bereit, mit dem KI-Assistenten direkt aus einem Chat oder einer Coding-Sitzung heraus mit Ihren Dokumenten, der Extraktion, der Suche, den Analysen und der Konfiguration arbeiten können. Jeder MCP-kompatible Client kann sich verbinden: **Claude Code**, **Claude Desktop**, **Google Gemini CLI**, **OpenAI Codex** oder jede benutzerdefinierte Integration.

Der Server ist in die DocBits-API unter `/v3/mcp` eingebunden und auf Ihre Organisation beschränkt – jeder Aufruf läuft mit den Berechtigungen des Benutzers (oder API-Schlüssels), der die Verbindung hergestellt hat.

{% hint style="info" %}
**Endpunkt – verwenden Sie Ihre Region (EU oder US):**

- Produktion (EU) — `https://eu.api.docbits.com/v3/mcp`
- Produktion (US) — `https://us.api.docbits.com/v3/mcp`

Kopierfertige Befehle je Umgebung (Sandbox und Produktion, EU und US) finden Sie unter [Schnellverbindung](quick-connect.md). Anmeldung per API-Schlüssel und die Funktionsweise der OAuth-Anmeldung stehen unter [Einrichtung & Konfiguration](setup-and-configuration.md).
{% endhint %}

## Was können Sie tun?

Mit DocBits MCP kann ein Assistent in Ihrem Auftrag:

- **Dokumente finden und lesen** — auflisten, suchen (Volltext und feldbezogen), ein Dokument öffnen, seinen Status, seine Protokolle, Seitenbilder und die Exportvorschau lesen
- **Mit extrahierten Daten arbeiten** — extrahierte Felder und Tabellen lesen, Feldwerte korrigieren, Tabellen mit KI extrahieren, validieren, genehmigen und in Ihr ERP exportieren
- **Das Dashboard abfragen** — Dashboard-Abfragen in natürlicher Sprache ausführen und Suchfunktionen einsehen
- **Analysen abrufen** — Management-Zusammenfassungen, Erfolgsraten, Volumentrends, häufigste Dokumenttypen und Details zu offenen Aufgaben
- **E-Rechnungen (eDocs) verarbeiten** — Typen elektronischer Dokumente auflisten, E-Dokumente testen und verifizieren, benutzerdefinierte Extraktionsattribute verwalten
- **Konfiguration lesen und ändern** — Organisationseinstellungen, Dokumenttypen, Feldeinstellungen, Benutzer und Cache
- **Den Zustand prüfen** — API- und Celery-Health, aktueller Benutzer und API-Informationen

## Tools-Übersicht

DocBits MCP gruppiert weit über hundert Tools in die unten stehenden Kategorien (die genaue Anzahl wächst mit jedem Release; Ihr Assistent listet den aktuellen Umfang auf). Die meisten entsprechen bestehenden DocBits-REST-Endpunkten, Details zu Anfrage und Antwort finden Sie in der [API-Referenz](../../README.md). Ein Assistent wählt anhand Ihrer Anfrage automatisch das passende Tool; die Tabellen sind eine Übersicht darüber, was verfügbar ist.

**Wirkung** zeigt, ob ein Tool nur Daten liest (*Lesen*) oder etwas ändern kann (*Schreiben*). Schreibende Tools ändern Dokumente, Einstellungen oder Regeln Ihrer Organisation oder starten eine Verarbeitung. **Wichtige Parameter** nennt die wichtigsten Parameter; `*` kennzeichnet einen Pflichtparameter.

### Dokumente & Verarbeitung

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `list_documents` | Dokumente der Organisation auflisten (filterbar) | Lesen | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | Ein Dokument anhand von ID oder Dateiname öffnen | Lesen<br>Lesen | `doc_id`\*<br>`name`\* |
| `upload_document` | Ein neues Dokument zur Verarbeitung hochladen | Schreiben | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | Aktueller Pipeline-Status eines Dokuments | Lesen | `doc_id`\* |
| `get_document_logs` | Verarbeitungsprotokolleinträge eines Dokuments | Lesen | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | Die Service-Protokolle der Organisation seitenweise durchblättern | Lesen | `page` |
| `restart_document` | Die Verarbeitungspipeline erneut ausführen | Schreiben | `doc_id`\* |
| `delete_document` | Ein Dokument löschen | Schreiben | `doc_id`\* |
| `get_pending_documents_count` | Wie viele Dokumente auf Validierung warten | Lesen | – |

### Extraktion & Validierung

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | Extrahierte Kopffelder lesen | Lesen<br>Lesen | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | Ein Dokument so öffnen, wie es der Validierungsbildschirm tut; das nächste in der Warteschlange abrufen | Lesen<br>Lesen | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | Seitenbild für visuelle Prüfungen | Lesen | `doc_id`\*, `page` |
| `update_document_fields` | Feldwerte korrigieren oder setzen | Schreiben | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | Feldvalidierungsregeln ausführen | Schreiben | `doc_id`\* |
| `approve_document` | Ein validiertes Dokument genehmigen | Schreiben | `doc_id`\*, `notes` |
| `validate_and_export` | Validieren und anschließend ins ERP exportieren | Schreiben | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | Zusammenfassung der Kopffelder und abgeglichenen Zeilen vor dem Export; nicht die Datei, die an das ERP gesendet wird | Lesen | `doc_id`\* |

### Tabellenextraktion

Alles, was der Validierungsbildschirm und die Einstellungen der Tabellenspalten mit Positionstabellen tun können. Konfigurations-Tools ändern die Dokumenttypen der Organisation; Extraktions- und Korrektur-Tools arbeiten an einem Dokument; Regel-Tools speichern, was DocBits für ein erkanntes Layout gelernt hat.

#### Konfiguration

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `list_tables` | Alle Positionstabellen der Organisation, einschließlich der geerbten Standardtabellen | Lesen | – |
| `get_table_config` | Spalten eines Dokumenttyps mit den Kennzeichen Required / Read Only / Hidden / Use AI | Lesen | `doc_type`\* |
| `create_table` | Einem Dokumenttyp eine zweite Positionstabelle hinzufügen | Schreiben | `doc_type_name`\*, `table_name`\* |
| `delete_table` | Eine Positionstabelle mit ihren Spalten aus einem Dokumenttyp entfernen; Standardtabellen lassen sich nicht löschen | Schreiben | `table_id`\* |
| `add_table_column` | Einer Tabelle eine Spalte hinzufügen | Schreiben | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | Eine Spalte aus einer Tabelle entfernen | Schreiben | `column_id`\* |
| `set_ai_table_config` | Tabellenextraktion und KI-Tabellenextraktion für die Organisation ein- oder ausschalten und den Vision-Modus festlegen (`off`, `vision`, `hybrid`, `auto`) | Schreiben | `enabled`, `use_vision`, `vision_mode` |

#### Extraktion

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `extract_table_ai` | Die KI-Tabellenextraktion auf einem Dokument ausführen (Text oder Vision) | Schreiben | `doc_id`\*, `table_name` |
| `extract_table_only` | Die Tabelle extrahieren, ohne die Kopffelder anzutasten (Regeln oder KI) | Schreiben | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | Regelbasierte Extraktion anhand übergebener Koordinaten, der erste Schritt eines Tabellentrainings über die API | Schreiben | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | Extrahierte Positionstabellen lesen | Lesen | `doc_id`\*, `table_name` |

#### Korrektur

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | Zeigen, was eine Formatierungsänderung an einer KI-Tabelle bewirken würde, ohne das Dokument oder eine Regel zu speichern | Lesen | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | Eine KI-Tabelle neu formatieren: KI-Anweisungen ergänzen, Spalten neu zuordnen oder ausblenden | Schreiben | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | Die Korrektur eines Benutzers auf eine KI-Tabelle oder eine regelbasierte Tabelle anwenden | Schreiben | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | Ändern, welche extrahierte Spalte welche konfigurierte Spalte befüllt; nur für regelbasierte Tabellen | Schreiben | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### Regeln

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `list_table_rules` | Alle gespeicherten Tabellenregeln, die für ein Dokument gelten | Lesen | `doc_id`\* |
| `save_table_rules` | Die Koordinatenregeln aus `extract_table_nonai` für das erkannte Layout speichern | Schreiben | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | Die fertige, korrigierte Tabelle als Regel speichern, damit das nächste Dokument dieses Layouts genauso extrahiert wird | Schreiben | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | Die gespeicherten Regeln für das Layout des Dokuments entfernen; das nächste Dokument mit diesem Layout wird wieder von der KI extrahiert | Schreiben | `doc_id`\* |

#### Bericht

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `get_table_extraction_report` | Wie die Tabelle eines Dokuments oder die Tabellen eines Lieferanten extrahiert wurden (Regeln, KI, Modell), mit Vorschau | Lesen | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | Lieferanten, für die Sie den Bericht ausführen können | Lesen | `limit`, `include_configuration` |
| `explain_table_extraction` | Erklären, wie die KI-Tabelle eines Dokuments zu ihren Werten kam: Konfiguration, Lauf, Spaltenzuordnung und Empfehlungen | Lesen | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | Ein Dokument eines Lieferanten mit den Stufen Full, Fast und Nexus extrahieren und die Tabellen vergleichen; nichts wird gespeichert, die KI-Aufrufe sind kostenpflichtig | Lesen | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### Suche & Dashboard

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | Volltext- und Dateinamensuche | Lesen<br>Lesen | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | Dashboard-Abfrage in natürlicher Sprache | Lesen | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | Anzeigen, wie eine Abfrage interpretiert wurde | Lesen | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | Welche Suchfunktionen die Organisation aktiviert hat | Lesen | – |
| `diagnose_document_search` | Warum ein Dokument bei einer bestimmten Suche erscheint oder nicht, klassisch und Volltext nebeneinander | Lesen | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | Ob ein Dokument in den Dokument-, Text- und Vektorindizes vorhanden ist und wann jeweils geschrieben wurde | Lesen | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | Die im Dokumenten-Dashboard angezeigten Spalten lesen | Lesen | `dashboard_type`, `doc_type` |

### Touchless Intelligence

Warum Dokumente menschliches Eingreifen benötigen und was zu ändern ist, damit es weniger werden. Jedes Tool hier ist schreibgeschützt, außer `touchless_apply_change`, das genau eine zuvor in der Vorschau geprüfte Einstellungsänderung schreibt.

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `touchless_get_summary` | Touchless-Scorecard der Organisation: wie viele Dokumente unberührt durchgelaufen sind, nach Zeitraum und Segment | Lesen | `period`, `doc_type` |
| `touchless_list_segments` | Werte, nach denen Sie die Zahlen segmentieren können (Lieferant, Dokumenttyp, …) | Lesen | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | Lieferanten, geordnet danach, wie viel manuelle Arbeit sie verursachen | Lesen | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | Warum die Dokumente eines Lieferanten für einen Menschen anhalten | Lesen | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | Ein wiederkehrendes Problem und die davon betroffenen Dokumente | Lesen | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | Vollständiger Touchless-Verlauf eines Dokuments | Lesen | `doc_id`\* |
| `touchless_explain_pipeline` | Wo in der Pipeline ein Dokument oder ein Cluster angehalten hat | Lesen | genau einer von `doc_id`, `issue_signature`; `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | Warum das PO-Matching erfolgreich war oder fehlschlug, mit Regelsatz und Toleranzrechnung | Lesen<br>Lesen | genau einer von `doc_id`, `issue_signature`; `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | Was zu ändern ist, nicht nur, was schiefgelaufen ist | Lesen | `supplier_key`, `window` |
| `touchless_list_change_proposals` | Einstellungsänderungen, die die Touchless-Rate erhöhen würden, mit dem erwarteten Zuwachs | Lesen | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | Einen Vorschlag im Trockenlauf prüfen: Es wird nichts geschrieben | Lesen | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | Einen zuvor in der Vorschau geprüften Vorschlag auf die Organisation anwenden | Schreiben | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | Was eine angewendete Änderung tatsächlich gebracht hat | Lesen | `change_id`\*, `window` |

Den ganzen Ablauf, vom Finden eines Problems bis zur Prüfung einer angewendeten Änderung, beschreibt [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md).

### Analysen & BI

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `get_executive_summary` | Übergeordnete KPIs der Organisation | Lesen | `period` |
| `get_success_rates` | Touchless- / Straight-Through-Raten | Lesen | `period` |
| `get_volume_trends` | Dokumentvolumen im Zeitverlauf | Lesen | `period`, `step` |
| `get_top_document_types` | Häufigste Dokumenttypen | Lesen | `period` |
| `get_pending_tasks_detail` | Details zu offenen Aufgaben | Lesen | `max_age_hours` |

### Elektronische Dokumente (E-Rechnungen)

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `list_electronic_document_types` | Unterstützte E-Rechnungsformate (ZUGFeRD, XRechnung, Factur-X, UBL, …) | Lesen | – |
| `test_electronic_document` | Ein Beispiel-E-Dokument klassifizieren und extrahieren | Lesen | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | Die Extraktion von E-Dokumenten verifizieren | Schreiben<br>Lesen | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | Benutzerdefinierte Extraktionsattribute verwalten | Lesen<br>Schreiben | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### Stammdaten

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `get_supplier_invoice` | Die gespeicherten Lieferantenrechnungsdaten (BOD) nach Rechnung, Lieferant oder Dokument lesen | Lesen | genau einer von `invoice_id`, `supplier_id`, `document_id` |

### Konfiguration, Administration & Health

| Tool | Beschreibung | Wirkung | Wichtige Parameter |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | Organisationseinstellungen lesen und ändern | Lesen<br>Lesen<br>Schreiben | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | Die Einrichtung von Dokumenttypen und Feldern einsehen | Lesen<br>Lesen | –<br>`doc_type`\*, `profile` |
| `list_users` | Benutzer der Organisation auflisten | Lesen | – |
| `clear_org_cache` | Zwischengespeicherte Konfiguration leeren | Schreiben | – |
| `check_api_health`<br>`check_celery_health` | Service-Health | Lesen<br>Lesen | –<br>– |
| `get_current_user`<br>`get_api_info` | Identität und API-Metadaten | Lesen<br>Lesen | –<br>– |

Die Schlüssel für die Dokumentextraktion stehen unter [Preference-Schlüssel](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#preference-schlussel).

## Nächste Schritte

- [**Einrichtung & Konfiguration**](setup-and-configuration.md) — Claude Code, Gemini CLI oder Codex verbinden (mit Anmeldung oder API-Schlüssel)
- [**Beispiele**](examples.md) — reale Aufgaben, die Kunden ihrem Assistenten stellen
- [**Elektronische Dokumente (eDocs)**](../edocs-mcp/README.md) — Vertiefung zu den eDoc-Tools: Verarbeitung von E-Rechnungen einsehen/testen und benutzerdefinierte Extraktions-/Vorschauregeln verwalten (gleicher Endpunkt, gleiche Anmeldung)
- [**Workflows & Karten (DocFlow)**](docflow-mcp/README.md) — erweiterte Workflows und Partner-Karten verwalten

{% hint style="info" %}
**Ein MCP für alles.** Die eDoc-Tools und die Tools für **Workflows & Karten (DocFlow)** laufen auf **demselben** Endpunkt `api.docbits.com/v3/mcp` mit derselben DocBits-Anmeldung. DocFlow-Tools erscheinen dort mit dem Präfix `docflow_` (zum Beispiel `docflow_list_workflows`); die DocFlow-Seite dokumentiert sie unter ihren einfachen Namen. Die direkte Verbindung zum DocFlow-Host ist weiterhin möglich, aber nicht mehr nötig.
{% endhint %}

[DocBits mit Claude oder Codex konfigurieren](configuration-with-claude-or-codex.md): Verbindung, kopierbare Prompts, Vorschauen, versionierte Änderungen, Prüfungen und Rückkehr.
