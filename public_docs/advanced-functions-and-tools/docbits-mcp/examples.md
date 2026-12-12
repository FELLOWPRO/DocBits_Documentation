# Beispiele

Sobald DocBits MCP verbunden ist (siehe [Einrichtung & Konfiguration](setup-and-configuration.md)), wird mit dem Assistenten in einfacher Sprache gesprochen – er wählt die passenden DocBits-Tools aus. Nachfolgend finden sich realistische Aufgaben von Kunden, mit der Art von Prompt, die eingegeben wird, und den Tools, die der Assistent im Hintergrund verwendet.

{% hint style="info" %}
Diese funktionieren in Claude Code, Gemini CLI und Codex gleichermaßen – die Prompts sind natürliche Sprache, keine Befehle.
{% endhint %}

## Die Video-Beispiele ansehen

Siehe [DocBits MCP in der Praxis](video-examples/README.md): Alltagsarbeit, Administration, Workflow-Planung sowie Infor-Insights mit Diagrammen und Morgenbriefings.

## Die Arbeitswarteschlange sichten

> *„Wie viele Dokumente warten auf Validierung, und welche Typen sind das?"*

Verwendet `get_pending_documents_count`, `get_pending_tasks_detail`, `get_top_document_types`. Der Assistent fasst den Rückstand zusammen und kann in jedes Dokument hineinschauen.

> *„Zeige die Rechnungen, die heute einen Fehler hatten, und nenne den Grund."*

Verwendet `search_documents` / `query_document_dashboard` + `get_document_logs`, um fehlerhafte Dokumente zu finden und den Fehler anhand der Protokolle zu erklären.

## Ein Dokument finden und prüfen

> *„Öffne die Rechnung INV-2026-00231 und zeige die extrahierten Felder und die Positionen."*

Verwendet `get_document_by_name`, `get_extracted_fields`, `get_extracted_tables`. Der Assistent liefert die Kopfdaten und die Tabelle und kann mit `get_page_image` das Seitenbild abrufen, wenn die Quelle geprüft werden soll.

> *„Suche alle Dokumente des Lieferanten ‚ACME GmbH' vom letzten Monat über 10.000 €."*

Verwendet `search_documents` / `query_document_dashboard` mit feldbezogenen Filtern.

## Korrigieren und genehmigen

> *„Setze bei Dokument 84213 die Bestellnummer auf 4500098123 und das Fälligkeitsdatum auf 2026-07-15 und validiere es anschließend."*

Verwendet `update_document_fields` und anschließend `validate_document`. Der Assistent meldet etwaige Validierungsfehler, damit sie behoben werden können.

> *„Validiere und exportiere Dokument 84213 ins ERP, aber zeige zuerst die Exportvorschau."*

Verwendet `get_export_preview` und nach der Bestätigung `validate_and_export`.

## Eine Tabellenextraktion korrigieren

> *„In der Positionstabelle dieses Lieferscheins fehlen zwei Zeilen; extrahiere die Tabelle erneut mit KI, blende die Spalte *Charges* aus und behalte das für diesen Lieferanten bei."*

Verwendet `extract_table_ai`, um die KI-Tabelle auf dem Dokument erneut auszuführen, `apply_ai_table_formatting`, um die Spalte auszublenden, und `save_table_training_rules`, um das Ergebnis für den Lieferanten zu speichern; der nächste Lieferschein dieses Lieferanten wird genauso extrahiert. `get_extracted_tables` zeigt die endgültige Tabelle. Nützlich bei Dokumenten, bei denen die regelbasierte Extraktion Zeilen übersehen hat.

## Analysen & Berichte

> *„Erstelle eine Management-Zusammenfassung für diesen Monat: Volumentrend, Touchless-Rate und die Top-5-Dokumenttypen."*

Verwendet `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Ideal für ein schnelles Management-Update, ohne das Dashboard zu öffnen.

## E-Rechnung (eDocs)

> *„Welche elektronischen Rechnungsformate sind für uns aktiviert, und wird diese ZUGFeRD-Datei korrekt extrahiert?"*

Verwendet `list_electronic_document_types` + `test_electronic_document`, anschließend `verify_electronic_documents`, um die extrahierten Felder zu bestätigen.

## Stammdaten & Lieferantenanreicherung

> *„Lege einen neuen Lieferanten (Name, USt-ID, IBAN) in den Stammdaten an und führe anschließend die Lieferantensuche für Dokument 84500 erneut aus."*

Verwendet `upsert_vendor_master_data` + `trigger_supplier_lookup`.

## Konfigurationsänderungen

> *„Aktiviere die QR-Code-Extraktion für unsere Organisation und bestätige, dass die Einstellung gesetzt ist."*

Verwendet `set_preference` (der den Cache automatisch leert) + `get_preference` zur Bestätigung.

> *„Liste unsere Dokumenttypen auf und zeige die Feldeinstellungen für ‚Invoice'."*

Verwendet `list_document_types` + `get_field_settings`.

## Einstellungen prüfen und Fehler mit MCP eingrenzen

Welche Werkzeuge Sie nutzen können, hängt von Version, Berechtigungen und aktivierten Modulen ab. Prüfen Sie die Werkzeugliste Ihrer Verbindung. Die Bilder zeigen, wo Sie die Ergebnisse in DocBits kontrollieren. Bestätigen Sie jede Änderung und jede Rücknahme einzeln.

Die Chatbeispiele stammen aus dem Einstellungsassistenten einer Testorganisation. Stellen Sie die Frage in den Einstellungen. Prüfen Sie den passenden Link und vergleichen Sie das Ergebnis mit Ihrer Konfiguration. Die Antworten können abweichen. Die Bilder zeigen die Navigation und belegen keine MCP-Ausführung.

### Welche Dokumenttypen wären betroffen?

> Zeige die aktuellen Einstellungen für Gutschriften und eine Vorschau der Änderungen. Warte auf meine Freigabe.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-de.png" alt="Einstellungsassistent · Wo finde ich die Felder des Dokumenttyps Gutschrift (CREDIT_NOTE)?" width="375"><figcaption><p>Einstellungsassistent · Wo finde ich die Felder des Dokumenttyps Gutschrift (CREDIT_NOTE)?</p></figcaption></figure>

![Dokumenttypen mit getrennten Schaltern für Aktivierung und Extraktion](../../.gitbook/assets/doctypes-activation-20261207-de.png)

Prüfen Sie Zeile und Schalter. Hat sich der Istwert geändert, fordern Sie eine neue Vorschau an.

| Aufgabe|MCP-Werkzeuge |
| --- | --- |
| Einstellung finden|`find_setting` findet passende Einträge. `run_config_checks` prüft die Konfiguration. `search_docs` durchsucht die öffentliche Hilfe. |
| Einzelwert ändern|`apply_setting` erstellt eine Vorschau. Nach Freigabe speichert `confirm_setting_change` den Wert. `undo_setting_change` stellt den vorherigen Wert wieder her. |
| Zusammenhängende Einstellungen ändern|Prüfen Sie den Umfang mit `preview_settings_action`. Bestätigen Sie mit `confirm_settings_action`. Eine freigegebene Rücknahme erfolgt mit `undo_settings_action`. |

### Warum fehlen Importe?

> Vergleiche die Fehler bei E-Mail und FTP. Zeige keine Verbindungsdaten und ändere nichts.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-de.png" alt="Einstellungsassistent · Wo prüfe ich fehlgeschlagene FTP-Importe und das Wiederholungsintervall?" width="375"><figcaption><p>Einstellungsassistent · Wo prüfe ich fehlgeschlagene FTP-Importe und das Wiederholungsintervall?</p></figcaption></figure>

![FTP-Importoptionen für Dateiauswahl und Wiederholungen](../../.gitbook/assets/import-ftp-wizard-options-20261207-de.png)

Prüfen Sie hier Dateimuster und Wiederholungsintervall. Die Verbindungsübersicht enthält keine Pfade oder Dateimuster.

| Aufgabe|MCP-Werkzeuge |
| --- | --- |
| Quellen prüfen|`read_import_email` listet Postfächer auf. `read_import_ftp` zeigt FTP-Status und Fehlversuche. Vergleichen Sie beide mit dem letzten erfolgreichen Import. |

### Warum wurde ein Feld beanstandet?

> Zeige die gespeicherten Prüfergebnisse der Rechnung. Teste eine Regel, ohne Änderungen zu speichern.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-de.png" alt="Einstellungsassistent · Wo ist das Ausführungsprotokoll (Rule Execution Log) für Rechnungen?" width="375"><figcaption><p>Einstellungsassistent · Wo ist das Ausführungsprotokoll (Rule Execution Log) für Rechnungen?</p></figcaption></figure>

![Protokoll der Regelausführung mit Filtern für Dokument und Ergebnis](../../.gitbook/assets/rule-execution-logs-page-20261207-de.png)

Suchen Sie in NOVA mit der Dokument-ID nach dem Lauf. Eine aktive Regel allein belegt keine Ausführung.

| Aufgabe|MCP-Werkzeuge |
| --- | --- |
| Nachweise prüfen|`list_validation_rules` listet die Regeln des Dokumenttyps auf. `explain_document_rules` erklärt die gespeicherten Ergebnisse. |
| Eine Regel testen|Übergeben Sie `document_id` und entweder `rule_id` oder `rule` an `test_validation_rule`. Prüfen Sie Verbesserungsvorschläge separat mit `list_improvement_requests`. |

### Warum schlug der Bestellabgleich fehl?

> Prüfe, ob die Bestellung eingetroffen ist, und zeige wiederkehrende Abweichungen für diesen Lieferanten. Lass die Toleranzen unverändert.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-de.png" alt="Einstellungsassistent · Wo prüfe ich die Mengen- und Einzelpreistoleranzen beim Bestellabgleich (PO Matching) unter Weitere Einstellungen?" width="375"><figcaption><p>Einstellungsassistent · Wo prüfe ich die Mengen- und Einzelpreistoleranzen beim Bestellabgleich (PO Matching) unter Weitere Einstellungen?</p></figcaption></figure>

![Bestellabgleich mit Toleranzen für Menge und Einzelpreis](../../.gitbook/assets/doc-type-settings-po-card-20261207-de.png)

Prüfen Sie die Mengeneinheit, bevor Sie eine höhere Toleranz erwägen.

| Aufgabe|MCP-Werkzeuge |
| --- | --- |
| Import prüfen|`get_po_sync_status` sucht die genaue Bestellnummer. `read_po_matching` zeigt die aktuellen Einstellungen zum Abgleich. |
| Muster erkennen|`touchless_get_po_match_patterns` untersucht anhand von `supplier_key` die fehlgeschlagenen automatischen Zuordnungen, die Nutzer in den letzten 90 Tagen manuell gelöst haben. |

## Health & Diagnose

> *„Sind die DocBits API und der Verarbeitungs-Worker gerade gesund? Als wer bin ich verbunden?"*

Verwendet `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Tipps

- **Beim Dokument konkret sein** – eine ID oder ein exakter Dateiname ist am schnellsten; andernfalls sucht der Assistent zuerst.
- **Vor dem Export eine Vorschau anfordern** – mit `get_export_preview` lässt sich die ERP-Payload bestätigen, bevor `validate_and_export` sie sendet.
- **Berechtigungen gelten** – der Assistent kann nur das tun, was der eigene DocBits-Benutzer oder API-Schlüssel erlaubt. Genehmigungen und Exporte berücksichtigen Rolle und ACLs.
- **Vorsicht in Produktion** – der MCP arbeitet auf echten Daten. In Kunden- und Produktionsumgebungen sind Lese- und Vorschau-Aktionen zu bevorzugen, und vor dem Genehmigen, Exportieren oder Löschen ist eine Bestätigung einzuholen.
