# Beispiele

Sobald DocBits MCP verbunden ist (siehe [Einrichtung & Konfiguration](setup-and-configuration.md)), wird mit dem Assistenten in einfacher Sprache gesprochen – er wählt die passenden DocBits-Tools aus. Nachfolgend finden sich realistische Aufgaben von Kunden, mit der Art von Prompt, die eingegeben wird, und den Tools, die der Assistent im Hintergrund verwendet.

{% hint style="info" %}
Diese funktionieren in Claude Code, Gemini CLI und Codex gleichermaßen – die Prompts sind natürliche Sprache, keine Befehle.
{% endhint %}

## Schnelle Hilfe im DocBits-Chat

Öffnen Sie in DocBits die **Einstellungen** und klicken Sie auf die **Glühbirne**. Stellen Sie auf der passenden Seite eine kurze Frage und drücken Sie **Enter**. Eine Werkzeug-ID brauchen Sie dafür nicht. Die Beispiele stammen aus einer Testorganisation. Der Chat zeigt die Navigation, aus dem Bild lässt sich kein bestimmter MCP-Aufruf ableiten.

Ihre Aufgabe bestimmt die Frage. Für den Chat brauchen Sie Zugang zu den Einstellungen und einen aktivierten Assistenten. Nur Organisationsadmins können angebotene Änderungen bestätigen. Fehlt Ihnen der Zugriff, geben Sie die Frage an Ihren Admin weiter. Der Validierungsassistent am Beleg erklärt blockierte Felder und ändert keine Einstellungen.

### Kunde · Rechnungen fehlen

> Wo prüfe ich fehlgeschlagene FTP-Importe und das Wiederholungsintervall? Keine Verbindungsdaten anzeigen und nichts ändern.

Öffnen Sie **Importieren**. Fragen Sie nach den FTP-Fehlern. Prüfen Sie über **Zur Einstellung** die betroffene Verbindung und den letzten Import. Null Anmeldefehler belegen noch keinen erfolgreichen Import.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-de.png" alt="Einstellungsassistent · Wo prüfe ich fehlgeschlagene FTP-Importe und das Wiederholungsintervall?" width="375"><figcaption><p>Einstellungsassistent · Wo prüfe ich fehlgeschlagene FTP-Importe und das Wiederholungsintervall?</p></figcaption></figure>

### Junior Consulting · Gutschriften einrichten

> Wo finde ich die Felder des Dokumenttyps Gutschrift (CREDIT_NOTE)? Zeige den Link, ohne etwas zu ändern.

Fragen Sie unter **Dokumenttypen** nach den Feldern der Gutschrift. Öffnen Sie die Karte **Felder** und prüfen Sie die benötigte Feldgruppe, bevor Sie ein neues Feld anlegen.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-de.png" alt="Einstellungsassistent · Wo finde ich die Felder des Dokumenttyps Gutschrift (CREDIT_NOTE)?" width="375"><figcaption><p>Einstellungsassistent · Wo finde ich die Felder des Dokumenttyps Gutschrift (CREDIT_NOTE)?</p></figcaption></figure>

### Senior Consulting · eine Regel nachvollziehen

> Wo ist das Ausführungsprotokoll (Rule Execution Log) für Rechnungen? Nur den Link zeigen. Nichts ändern.

Öffnen Sie das genannte Protokoll und suchen Sie mit der Dokument-ID nach dem Lauf. Prüfen Sie, welche Regel das Feld beanstandet hat. So lässt sich der Fall eingrenzen, ohne die Regel zu ändern.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-de.png" alt="Einstellungsassistent · Wo ist das Ausführungsprotokoll (Rule Execution Log) für Rechnungen?" width="375"><figcaption><p>Einstellungsassistent · Wo ist das Ausführungsprotokoll (Rule Execution Log) für Rechnungen?</p></figcaption></figure>

### Senior Consulting · Abweichungen beim Bestellabgleich

> Wo prüfe ich die Mengen- und Einzelpreistoleranzen beim Bestellabgleich (PO Matching) unter Weitere Einstellungen? Bitte nichts ändern.

Öffnen Sie die Einstellungen des Dokumenttyps und vergleichen Sie Mengen- und Preistoleranz mit dem Beleg. Prüfen Sie auch die Einheit. Bei einer Abweichung zuerst die Ursache klären.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-de.png" alt="Einstellungsassistent · Wo prüfe ich die Mengen- und Einzelpreistoleranzen beim Bestellabgleich (PO Matching) unter Weitere Einstellungen?" width="375"><figcaption><p>Einstellungsassistent · Wo prüfe ich die Mengen- und Einzelpreistoleranzen beim Bestellabgleich (PO Matching) unter Weitere Einstellungen?</p></figcaption></figure>

### Organisationsadmin · QR-Erkennung ändern

> Bitte schlage vor, die QR-Code-Extraktion (QR_CODE_EXTRACTION) auszuschalten. Zeige mir die Änderung zur Bestätigung.

Bitten Sie den Chat um einen Vorschlag, zum Beispiel „Zeig mir, was sich ändert, wenn wir die QR-Erkennung ausschalten.“ Der technische Name in der Aufnahme ist optional. **Zur Einstellung** öffnet die Seite. **Übernehmen** öffnet die Vorschau.

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-de.png" alt="Organisationsadmin · QR-Erkennung ändern" width="375"><figcaption><p>Organisationsadmin · QR-Erkennung ändern</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-de.png" alt="Vorschau der QR-Erkennung für die gesamte Organisation" width="375"><figcaption><p>Vorschau der QR-Erkennung für die gesamte Organisation</p></figcaption></figure>

Prüfen Sie die Organisation und die Richtung **An → Aus**. **Abbrechen** lässt alles unverändert, wie in diesem Beispiel. Nur wenn der Vorschlag stimmt und die Änderung freigegeben ist, wählen Sie **Bestätigen**. Lesen Sie den Wert danach erneut. Wenn eine Rücknahme angeboten wird, beachten Sie die angezeigte Frist.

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

> *„In der Positionstabelle dieses Lieferscheins fehlen zwei Zeilen; extrahiere die Tabelle erneut mit KI, blende die Spalte *Charges* aus und behalte das für die nächsten Lieferscheine mit diesem Layout bei."*

Verwendet `extract_table_ai`, um die KI-Tabelle auf dem Dokument erneut auszuführen, `apply_ai_table_formatting`, um die Spalte auszublenden, und `save_table_training_rules`, um das Ergebnis für das erkannte Layout zu speichern; der nächste Lieferschein mit diesem Layout wird genauso extrahiert. `get_extracted_tables` zeigt die endgültige Tabelle. Nützlich bei Dokumenten, bei denen die regelbasierte Extraktion Zeilen übersehen hat.

## Analysen & Berichte

> *„Erstelle eine Management-Zusammenfassung für diesen Monat: Volumentrend, Touchless-Rate und die Top-5-Dokumenttypen."*

Verwendet `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Ideal für ein schnelles Management-Update, ohne das Dashboard zu öffnen.

## E-Rechnung (eDocs)

> *„Welche elektronischen Rechnungsformate sind für uns aktiviert, und wird diese ZUGFeRD-Datei korrekt extrahiert?"*

Verwendet `list_electronic_document_types` + `test_electronic_document`, anschließend `verify_electronic_documents`, um die extrahierten Felder zu bestätigen.

## Konfigurationsänderungen

> *„Aktiviere die QR-Code-Extraktion für unsere Organisation und bestätige, dass die Einstellung gesetzt ist."*

Verwendet `set_preference` (der den Cache automatisch leert) + `get_preference` zur Bestätigung. Die Schlüssel für die Dokumentextraktion stehen unter [Preference-Schlüssel](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#preference-schlussel).

> *„Liste unsere Dokumenttypen auf und zeige die Feldeinstellungen für ‚Invoice'."*

Verwendet `list_document_types` + `get_field_settings`.

## Einstellungen prüfen und Fehler mit MCP eingrenzen

Welche Werkzeuge Sie nutzen können, hängt von Version, Berechtigungen und aktivierten Modulen ab. Prüfen Sie die Werkzeugliste Ihrer Verbindung. Die Bilder zeigen, wo Sie die Ergebnisse in DocBits kontrollieren. Bestätigen Sie jede Änderung und jede Rücknahme einzeln.

### Welche Dokumenttypen wären betroffen?

> Zeige die aktuellen Einstellungen für Gutschriften und eine Vorschau der Änderungen. Warte auf meine Freigabe.

![Dokumenttypen mit getrennten Schaltern für Aktivierung und Extraktion](../../.gitbook/assets/doctypes-activation-20261207-de.png)

Prüfen Sie Zeile und Schalter. Hat sich der Istwert geändert, fordern Sie eine neue Vorschau an.

| Aufgabe|MCP-Werkzeuge |
| --- | --- |
| Einstellung finden|`find_setting` findet passende Einträge. `run_config_checks` prüft die Konfiguration. `search_docs` durchsucht die öffentliche Hilfe. |
| Einzelwert ändern|`apply_setting` erstellt eine Vorschau. Nach Freigabe speichert `confirm_setting_change` den Wert. `undo_setting_change` stellt den vorherigen Wert wieder her. |
| Zusammenhängende Einstellungen ändern|Prüfen Sie den Umfang mit `preview_settings_action`. Bestätigen Sie mit `confirm_settings_action`. Eine freigegebene Rücknahme erfolgt mit `undo_settings_action`. |

### Warum fehlen Importe?

> Vergleiche die Fehler bei E-Mail und FTP. Zeige keine Verbindungsdaten und ändere nichts.

![FTP-Importoptionen für Dateiauswahl und Wiederholungen](../../.gitbook/assets/import-ftp-wizard-options-20261207-de.png)

Prüfen Sie hier Dateimuster und Wiederholungsintervall. Die Verbindungsübersicht enthält keine Pfade oder Dateimuster.

| Aufgabe|MCP-Werkzeuge |
| --- | --- |
| Quellen prüfen|`read_import_email` listet Postfächer auf. `read_import_ftp` zeigt FTP-Status und Fehlversuche. Vergleichen Sie beide mit dem letzten erfolgreichen Import. |

### Warum wurde ein Feld beanstandet?

> Zeige die gespeicherten Prüfergebnisse der Rechnung. Teste eine Regel, ohne Änderungen zu speichern.

![Protokoll der Regelausführung mit Filtern für Dokument und Ergebnis](../../.gitbook/assets/rule-execution-logs-page-20261207-de.png)

Suchen Sie in NOVA mit der Dokument-ID nach dem Lauf. Eine aktive Regel allein belegt keine Ausführung.

| Aufgabe|MCP-Werkzeuge |
| --- | --- |
| Nachweise prüfen|`list_validation_rules` listet die Regeln des Dokumenttyps auf. `explain_document_rules` erklärt die gespeicherten Ergebnisse. |
| Eine Regel testen|Übergeben Sie `document_id` und entweder `rule_id` oder `rule` an `test_validation_rule`. Prüfen Sie Verbesserungsvorschläge separat mit `list_improvement_requests`. |

### Warum schlug der Bestellabgleich fehl?

> Prüfe, ob die Bestellung eingetroffen ist, und zeige wiederkehrende Abweichungen für diesen Lieferanten. Lass die Toleranzen unverändert.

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
- **Vor dem Export eine Vorschau anfordern** – `get_export_preview` zeigt eine Zusammenfassung der Kopffelder und abgeglichenen Zeilen, bevor `validate_and_export` den Export startet. Sie ist nicht die Datei, die an das ERP gesendet wird.
- **Berechtigungen gelten** – der Assistent kann nur das tun, was der eigene DocBits-Benutzer oder API-Schlüssel erlaubt. Genehmigungen und Exporte berücksichtigen Rolle und ACLs.
- **Vorsicht in Produktion** – der MCP arbeitet auf echten Daten. In Kunden- und Produktionsumgebungen sind Lese- und Vorschau-Aktionen zu bevorzugen, und vor dem Genehmigen, Exportieren oder Löschen ist eine Bestätigung einzuholen.
