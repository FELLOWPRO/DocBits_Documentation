# Welcher Extraktionspfad wurde verwendet?

„Warum sieht diese Tabelle so aus?“ beantworten Sie, indem Sie herausfinden, *was* DocBits für dieses Dokument getan hat: gespeicherte Regeln, die KI-Tabelle, welche KI-Stufe, und wo es schiefgelaufen ist. Diese Seite ist die Checkliste, die Support und Partner durchgehen, bevor sie eine Konfiguration ändern.

## 1. Die Tabs im Validierungsbildschirm ansehen

Öffnen Sie das Dokument und sehen Sie sich die Tabs über der Positionstabelle an:

| Was Sie sehen | Pfad |
|---|---|
| Zeilen im Tab **Extracted table** | Regelbasierter Pfad. Der Lieferant hat eine trainierte Tabelle; die Zeilen stammen aus den gespeicherten Koordinatenregeln, und die KI war nicht beteiligt (außer bei Spalten mit *KI nutzen*). |
| Zeilen im Tab **AI Extracted table**, Feld *Tags* darunter | KI-Pfad. Keine gespeicherten Regeln haben gepasst; die KI-Tabellenextraktion hat die Zeilen erzeugt, mit der KI-Stufe der Organisation oder der Stufe, die für diesen Lieferanten unter *More Settings* → *Lieferantenbasiertes KI-Modell* festgelegt ist. |
| Der Tab **KI Extrahierte Tabelle** ist ausgegraut, Tooltip *Tabelle AI Deaktiviert: Es wird eine benutzerdefinierte Tabelle verwendet.* | Dieses Dokument hat keine KI-Tabelle. Entweder haben gespeicherte Regeln die Tabelle erzeugt oder die KI hat keine geliefert. Der Tooltip ist in beiden Fällen gleich; prüfen Sie die Zeilen im anderen Tab. |
| Gar keine Tabellen-Tabs | Beide Tabelleneinstellungen sind für die Organisation ausgeschaltet; nichts hat die Tabelle extrahiert. |
| *No line items yet* (Noch keine Einzelposten) | Der Pfad ist gelaufen, hat aber keine Zeilen gefunden (kein lesbarer Text, keine Tabelle auf der Seite, oder die Regeln haben auf dieses Layout nicht gepasst). |

Kopffelder tragen neben dem Wert ein eigenes Quellensymbol. Der Text erscheint, wenn Sie mit der Maus darauf zeigen. Er beschreibt das Kopffeld, nicht die Tabelle.

| Text am Symbol | Woher der Wert kommt |
|---|---|
| *Von der KI erkannt* | Die KI hat den Wert aus dem Dokument gelesen. |
| *Von einer trainierten Regel gefunden* | DocBits hat den Wert aus einem früheren Dokument oder einer früheren Auswahl gelernt. |
| *Trainierte Regel* | Eine gespeicherte Extraktionsregel hat den Wert an der trainierten Position gelesen. |
| *Aus der elektronischen Rechnung übernommen* | Der Wert stammt aus den XML- oder EDI-Daten des Dokuments und wurde nicht von der Seite gelesen. |
| *Aus anderen Feldern berechnet* | DocBits hat den Wert berechnet. |
| *Aus Stammdaten übernommen* | Der Wert kommt aus den Stammdaten. Ein genauerer Text kann die Stammdatentabelle nennen oder angeben, dass der Wert aus der Bestellung übernommen wurde. |
| *Nicht hinterlegt* | Für diesen Wert wurde keine Quelle gespeichert. |

## 2. Die Konfiguration des Lieferanten prüfen

* **Settings → Document Processing → Classification and Extraction → AI-Modell**: Die Tabelle unter der Auswahl listet jeden Lieferanten mit einem gespeicherten Modell oder Training. Ein Lieferant in dieser Liste mit *Trainingsdaten* hat gespeicherte Regeln; *Trainingsdaten zurücksetzen* entfernt sie.
* **Settings → Document Processing → OCR Settings**: *E-Text verwenden, falls verfügbar* und *Verwenden Sie AI-Daten für Tabellen, falls verfügbar* ändern, welchen Text die Extraktion sieht. Ein Lieferant kann E-Text unter *More Settings* im Validierungsbildschirm überschreiben.
* **Settings → Document Processing → Document Types → Table Columns**: die Kennzeichen Versteckt, Erforderlich und *KI nutzen*. Eine versteckte Spalte wird nie gefüllt; eine Spalte mit *KI nutzen* wird auch bei Lieferanten mit Regeln von der KI gefüllt.

## 3. Ohne die Oberfläche reproduzieren (API / MCP)

Mit API- oder MCP-Zugang können Sie dieselben Fragen programmatisch stellen:

| Frage | Tool |
|---|---|
| Was hat DocBits insgesamt extrahiert? | `get_document(doc_id)`: Status und die vollständigen `extracted_data` mit Kopffeldern und Tabellen. |
| Wurde diese Tabelle von der KI erzeugt? | `get_extracted_tables(doc_id)`: Jede Tabelle trägt `is_ai_table: true/false`. |
| Was liefern die Regeln, was liefert die KI? | `get_table_extraction_report(doc_id, mode="nonai")` und noch einmal mit `mode="ai"`; der Bericht zeigt die konfigurierte Struktur, die extrahierten Zeilen und die Seitenvorschau für jeden Pfad. Vergleichen Sie beide. |
| Welcher Lauf hat die Tabelle mit welchen Einstellungen erzeugt? | `extraction_evidence` in der Antwort von `get_table_extraction_report(doc_id)`: `saved_document_runs` enthält die mit dem Dokument gespeicherten Nachweise, `report_runs` die Läufe für diesen Bericht, `current_organization_policy` die heutige Einstellung. Bei älteren Dokumenten kann `historic_evidence_available` `false` sein; der gespeicherte Lauf ist dann unbekannt. |
| Wie werden die Tabellen dieses Lieferanten allgemein extrahiert? | `get_table_extraction_report(supplier_number="…", scope="supplier")`, ohne `doc_id`: Übersicht über die Dokumente des Lieferanten, optional eingegrenzt mit `start_date`, `end_date` und `limit`. |
| Welche Spalten sind konfiguriert, mit welchen Kennzeichen? | `get_table_config(doc_type)` |
| Spielt die KI-Stufe eine Rolle? | `compare_table_extraction_models(supplier_number, doc_id)` führt Full, Fast und Nexus auf demselben Dokument des Lieferanten aus. Nichts wird gespeichert; die KI-Aufrufe sind kostenpflichtig. |
| Die Extraktion auf diesem Dokument wiederholen | `extract_table_ai(doc_id)` (KI) oder `restart_document(doc_id)` (gesamte Pipeline). |
| Was hat die Pipeline für dieses Dokument protokolliert? | `get_document_logs(doc_id)` |

Die DocBits-MCP-Tools sind unter [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md) beschrieben.

## 4. Die Protokolle lesen

Öffnen Sie **Einstellungen → System & Administration**. Je nach DocBits zeigt das Menü eine von zwei Seiten:

* **Aktivitätsprotokollierung** zeigt die Ereignisse der DocBits-Dienste. Filtern Sie unter *Protokolle durchsuchen* nach dem Dateinamen oder der ID des Dokuments und verwenden Sie den Filter *Dienst*.
* **Aktivität & Audit** ersetzt die Aktivitätsprotokollierung. Im Tab *System* zeigt *Probleme mit Dokumenten*, was bei welchem Dokument schiefgelaufen ist. Diese Seite hat keine Protokollsuche und keinen Dienstfilter.

Wenn Sie eine DocBits-MCP-Verbindung eingerichtet haben, liefert `get_document_logs(doc_id, hours=24, services="api-celery,extraction-service")` die Protokollzeilen dieser Dienste, unabhängig davon, welche Seite Ihr Menü zeigt. Ohne `hours` reicht die Suche nur eine Stunde zurück; höchstens sind 168 Stunden möglich.

Für eine Tabellenfrage:

* Die Dokumentschritte laufen in `api-celery`, die Tabellenextraktion in `extraction-service` und die Texterkennung in den Diensten, deren Name mit `ocr` beginnt. Wenn Sie nur den Dienst `api` ansehen, fehlen diese Zeilen. Der Filter *Dienst* zeigt nur Dienste, die in den letzten 30 Tagen etwas für Ihre Organisation protokolliert haben.
* Ein normaler Lauf protokolliert der Reihe nach: Dokument empfangen → OCR / E-Text → Klassifizierung → Feldextraktion → Tabellenextraktion (Regelsuche, dann KI, wenn keine Regeln passen) → Validierung → Statuswechsel. Der Schritt, der fehlt oder einen Fehler meldet, ist der, den Sie sich ansehen müssen.

## 5. Entscheiden: Konfiguration, Daten oder Fehler

| Symptom | Wahrscheinlichste Ursache | Nächster Schritt |
|---|---|---|
| Tabelle bei Lieferant A richtig, bei Lieferant B falsch, gleicher Dokumenttyp | Layoutspezifisch: Für das Layout von B gibt es keine Regeln, oder alte Regeln, die nicht mehr dazu passen | Tabelle von B einmal trainieren (oder die Regeln von B löschen, damit die KI übernimmt). |
| Tabelle seit einem bestimmten Datum bei jedem Lieferanten falsch | Organisationseinstellung geändert (KI-Stufe, strukturierte Extraktion, Vision, Tabellenspalten) | Einstellungen mit dem Änderungsdatum vergleichen; ein Dokument neu starten, um es zu bestätigen. |
| Gleiches Dokument: Regelpfad leer, KI-Pfad richtig | Die Regeln passen nicht auf diese Layoutvariante | Mit diesem Dokument neu trainieren, oder die Regeln löschen. |
| Gleiches Dokument: beide Pfade leer | Kein lesbarer Text (Scan ohne OCR-Text, reines Bild-PDF) | OCR-Ansicht im Validierungsbildschirm; E-Text aktivieren, wenn das PDF eine Textebene hat; eine andere OCR-Version ausprobieren. |
| Eine Spalte in jeder Zeile falsch, der Rest in Ordnung | Spaltenzuordnung oder Kennzeichen *KI nutzen* | Tabellenspalten-Einstellungen; im Tabellentraining neu zuordnen. |
| Zeilen fehlen bei Seitenumbrüchen oder nach einer Zwischensumme | Layout, dem die KI oder die Regeln nicht gefolgt sind | Tabelle mit einem mehrseitigen Dokument trainieren; ein Tag wie *„Tabelle wird auf Seite 2 fortgesetzt“* hinzufügen. |
| Extraktionsschritt fehlt in den Protokollen, Dokument hängt in *running* | Infrastruktur (Worker-Rückstau), keine Konfiguration | Ausstehende Aufgaben prüfen (`get_pending_tasks_detail` über MCP) und den Support mit der Dokument-ID kontaktieren. |

## Was Sie an den Support senden

* Dokument-ID und Organisation
* Welcher Tab die Zeilen enthält (Extrahierte Tabelle / KI Extrahierte Tabelle / keiner) und die verwendete KI-Stufe
* Ob der Lieferant gespeicherte Regeln hat und wann sie zuletzt gespeichert wurden
* Ein Beispieldokument, bei dem es funktioniert, und eines, bei dem nicht, falls Sie beide haben

## Weitere Seiten

* [Tabellenauszug Fehlerbehebung](table-extraction-troubleshoot.md): Extraktionsqualität, OCR, E-Text, Meldungen an der Tabelle
* [Positionsfelder und Tabellen trainieren](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md)
* [KI-Tabelle](../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Aktivitätsprotokollierung](../../../administration-and-setup/settings/log-settings/README.md)

**Welches Verfahren hat den Wert erkannt?** · [Fehleranalyse](../../../practice/50-cases.md#set-6)
