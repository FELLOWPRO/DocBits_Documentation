# 50 Praxisfälle nach Aufgabe

Die Aufnahmen stammen aus einer Testorganisation mit Adminrechten. Die Rollen beschreiben Aufgaben. Die folgenden 45 Lernfragen führen zur passenden Anleitung. Sie sind keine protokollierten Chatantworten.

## Fünf Fragen mit echten Chatantworten

Öffnen Sie in DocBits die **Einstellungen** und klicken Sie auf die **Glühbirne**. Stellen Sie auf der passenden Seite eine kurze Frage und drücken Sie **Enter**. Eine Werkzeug-ID brauchen Sie dafür nicht. Die Beispiele stammen aus einer Testorganisation. Der Chat zeigt die Navigation, aus dem Bild lässt sich kein bestimmter MCP-Aufruf ableiten.

Ihre Aufgabe bestimmt die Frage. Für den Chat brauchen Sie Zugang zu den Einstellungen und einen aktivierten Assistenten. Nur Organisationsadmins können angebotene Änderungen bestätigen. Fehlt Ihnen der Zugriff, geben Sie die Frage an Ihren Admin weiter. Der Validierungsassistent am Beleg erklärt blockierte Felder und ändert keine Einstellungen.

Stand der Chatbeispiele · 12.12.2026 · NOVA 11.36.8 / 11.36.9 · [Beispiele](../advanced-functions-and-tools/docbits-mcp/examples.md)

### 01 · Kunde · Rechnungen fehlen <a href="#chat-1" id="chat-1"></a>

> Wo prüfe ich fehlgeschlagene FTP-Importe und das Wiederholungsintervall? Keine Verbindungsdaten anzeigen und nichts ändern.

Öffnen Sie **Importieren**. Fragen Sie nach den FTP-Fehlern. Prüfen Sie über **Zur Einstellung** die betroffene Verbindung und den letzten Import. Null Anmeldefehler belegen noch keinen erfolgreichen Import.

<figure><img src="../.gitbook/assets/mcp-assistant-a04-20261212-de.png" alt="Einstellungsassistent · Wo prüfe ich fehlgeschlagene FTP-Importe und das Wiederholungsintervall?" width="375"><figcaption><p>Einstellungsassistent · Wo prüfe ich fehlgeschlagene FTP-Importe und das Wiederholungsintervall?</p></figcaption></figure>

### 02 · Junior Consulting · Gutschriften einrichten <a href="#chat-2" id="chat-2"></a>

> Wo finde ich die Felder des Dokumenttyps Gutschrift (CREDIT\_NOTE)? Zeige den Link, ohne etwas zu ändern.

Fragen Sie unter **Dokumenttypen** nach den Feldern der Gutschrift. Öffnen Sie die Karte **Felder** und prüfen Sie die benötigte Feldgruppe, bevor Sie ein neues Feld anlegen.

<figure><img src="../.gitbook/assets/mcp-assistant-a03-20261212-de.png" alt="Einstellungsassistent · Wo finde ich die Felder des Dokumenttyps Gutschrift (CREDIT_NOTE)?" width="375"><figcaption><p>Einstellungsassistent · Wo finde ich die Felder des Dokumenttyps Gutschrift (CREDIT_NOTE)?</p></figcaption></figure>

### 03 · Senior Consulting · eine Regel nachvollziehen <a href="#chat-3" id="chat-3"></a>

> Wo ist das Ausführungsprotokoll (Rule Execution Log) für Rechnungen? Nur den Link zeigen. Nichts ändern.

Öffnen Sie das genannte Protokoll und suchen Sie mit der Dokument-ID nach dem Lauf. Prüfen Sie, welche Regel das Feld beanstandet hat. So lässt sich der Fall eingrenzen, ohne die Regel zu ändern.

<figure><img src="../.gitbook/assets/mcp-assistant-u04-20261212-de.png" alt="Einstellungsassistent · Wo ist das Ausführungsprotokoll (Rule Execution Log) für Rechnungen?" width="375"><figcaption><p>Einstellungsassistent · Wo ist das Ausführungsprotokoll (Rule Execution Log) für Rechnungen?</p></figcaption></figure>

### 04 · Senior Consulting · Abweichungen beim Bestellabgleich <a href="#chat-4" id="chat-4"></a>

> Wo prüfe ich die Mengen- und Einzelpreistoleranzen beim Bestellabgleich (PO Matching) unter Weitere Einstellungen? Bitte nichts ändern.

Öffnen Sie die Einstellungen des Dokumenttyps und vergleichen Sie Mengen- und Preistoleranz mit dem Beleg. Prüfen Sie auch die Einheit. Bei einer Abweichung zuerst die Ursache klären.

<figure><img src="../.gitbook/assets/mcp-assistant-s11-20261212-de.png" alt="Einstellungsassistent · Wo prüfe ich die Mengen- und Einzelpreistoleranzen beim Bestellabgleich (PO Matching) unter Weitere Einstellungen?" width="375"><figcaption><p>Einstellungsassistent · Wo prüfe ich die Mengen- und Einzelpreistoleranzen beim Bestellabgleich (PO Matching) unter Weitere Einstellungen?</p></figcaption></figure>

### 05 · Organisationsadmin · QR-Erkennung ändern <a href="#chat-5" id="chat-5"></a>

> Bitte schlage vor, die QR-Code-Extraktion (QR\_CODE\_EXTRACTION) auszuschalten. Zeige mir die Änderung zur Bestätigung.

Bitten Sie den Chat um einen Vorschlag, zum Beispiel „Zeig mir, was sich ändert, wenn wir die QR-Erkennung ausschalten.“ Der technische Name in der Aufnahme ist optional. **Zur Einstellung** öffnet die Seite. **Übernehmen** öffnet die Vorschau.

<figure><img src="../.gitbook/assets/mcp-assistant-a02-20261212-de.png" alt="Organisationsadmin · QR-Erkennung ändern" width="375"><figcaption><p>Organisationsadmin · QR-Erkennung ändern</p></figcaption></figure>

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-de.png" alt="Vorschau der QR-Erkennung für die gesamte Organisation" width="375"><figcaption><p>Vorschau der QR-Erkennung für die gesamte Organisation</p></figcaption></figure>

Prüfen Sie die Organisation und die Richtung **An → Aus**. **Abbrechen** lässt alles unverändert, wie in diesem Beispiel. Nur wenn der Vorschlag stimmt und die Änderung freigegeben ist, wählen Sie **Bestätigen**. Lesen Sie den Wert danach erneut. Wenn eine Rücknahme angeboten wird, beachten Sie die angezeigte Frist.

## Import und Suche <a href="#set-1" id="set-1"></a>

[Kunde](README.md#role-1)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 6 | Wie lade ich eine Rechnung einmalig hoch? | [Manueller Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) |
| 7 | Welcher Filter blendet den Beleg aus? | [Dokumente filtern](../end-user-and-partner-section/end-user-section/dashboard/filtering-documents.md) |
| 8 | Wie suche ich nach der Rechnungsnummer? | [Globale Schnellsuche](../end-user-and-partner-section/end-user-section/global-quick-search.md) |
| 9 | Was bedeutet der aktuelle Status? | [Dokumentstatus](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) |
| 10 | Wo sehe ich den letzten Verarbeitungsschritt? | [Dokument-Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) |

**Erwartetes Ergebnis** · Ein Beleg, eine ID und ein nachvollziehbarer Status.

## Belegprüfung <a href="#set-2" id="set-2"></a>

[Kunde](README.md#role-1)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 11 | Welche Kopfdaten weichen vom Original ab? | [Kopffeld-Check: Woher die Daten kommen](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) |
| 12 | Was blockiert die Validierung? | [Automatische Überprüfungen im Validierungsbildschirm](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) |
| 13 | Warum fehlt Text im OCR-Ergebnis? | [Fehlender Text in der OCR-Extraktion](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md) |
| 14 | Wie wurden die Tabellenzeilen erkannt? | [Extraktion erklären und Fehler eingrenzen](../end-user-and-partner-section/end-user-section/ai-table/explain-extraction.md) |
| 15 | Wie prüfe ich eine verschobene Spalte? | [Spalten und Korrekturen](../end-user-and-partner-section/end-user-section/ai-table/columns-and-corrections.md) |

**Erwartetes Ergebnis** · Feld und Position stimmen mit der Quelle überein.

## Felder und Regeln <a href="#set-3" id="set-3"></a>

[Junior Consultant](README.md#role-2)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 16 | Ist der Dokumenttyp aktiv? | [Aktivierung](../administration-and-setup/settings/global-settings/document-types/activation.md) |
| 17 | Wo lege ich ein Feld an? | [Hinzufügen und Bearbeiten von Feldern](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) |
| 18 | Welcher Stammdatensatz füllt das Feld? | [Stammdaten-Einstellungen](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) |
| 19 | Wie mache ich die Rechnungsnummer zum Pflichtfeld? | [Benutzerdefinierte Validierungsregeln](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) |
| 20 | Wann soll die Regel greifen? | [Regelbedingungen (Applies when)](../administration-and-setup/settings/global-settings/document-types/rule-conditions-applies-when.md) |

**Erwartetes Ergebnis** · Die Regel greift nur im vorgesehenen Fall.

## Verbindungen und Rechte <a href="#set-4" id="set-4"></a>

[Organisationsadmin](README.md#role-4)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 21 | Welche E-Mails werden importiert? | [Importieren](../administration-and-setup/settings/document-processing/import/README.md) |
| 22 | Wo prüfe ich den FTP-Ordner? | [Importieren](../administration-and-setup/settings/document-processing/import/README.md) |
| 23 | Welche Gruppe sieht Rechnungen? | [Zugangskontrolle](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) |
| 24 | Warum darf ich lesen, aber nicht freigeben? | [Fehlerbehebung bei Zugriffssteuerung und Berechtigungsproblemen](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/troubleshooting.md) |
| 25 | Warum fehlt die Glühbirne? | [Einstellungs-Assistent](../administration-and-setup/settings/settings-assistant/README.md) |

**Erwartetes Ergebnis** · Ein fehlendes Recht ist von einer leeren Ergebnisliste unterscheidbar.

## Freigabe und Workflow <a href="#set-5" id="set-5"></a>

[Junior Consultant](README.md#role-2)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 26 | Was passiert bei genau 1.000 EUR? | [Advanced-Geschäftsfall: Rechnungsrouting](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md) |
| 27 | Wer muss als Zweiter freigeben? | [Rechnungsfreigaben konfigurieren und testen](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) |
| 28 | Wie teste ich eine fehlende Summe? | [Workflow-Übungspaket](../administration-and-setup/workflow/workflow-learning-path/workflow-training-kit.md) |
| 29 | Wer hat bereits entschieden? | [Genehmigungsverlauf](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| 30 | Wann startet der Workflow? | [Workflow](../administration-and-setup/workflow/README.md) |

**Erwartetes Ergebnis** · Grenzwert und Genehmiger stimmen mit dem erwarteten Pfad überein.

## Fehleranalyse <a href="#set-6" id="set-6"></a>

[Senior Consultant](README.md#role-3)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 31 | Welche Regel hat das Feld markiert? | [Regelausführungsprotokolle](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) |
| 32 | Welches Verfahren hat den Wert erkannt? | [Welcher Extraktionspfad wurde verwendet?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) |
| 33 | Warum fehlen Zeilen auf Seite zwei? | [Tabellenauszug Fehlerbehebung](../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md) |
| 34 | Wann gilt ein Treffer als sicher? | [Festlegen von Validierung und Match Score](../administration-and-setup/settings/global-settings/document-types/fields/setting-validation-and-match-score.md) |
| 35 | Warum zeigt das Dashboard andere Belege? | [Fehlerbehebung](../end-user-and-partner-section/end-user-section/dashboard/troubleshooting.md) |

**Erwartetes Ergebnis** · Der erste abweichende Schritt ist anhand eines Kontrollbelegs belegt.

## Infor und Export <a href="#set-7" id="set-7"></a>

[Senior Consultant](README.md#role-3)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 36 | Warum hat M3 abgelehnt? | [M3 API Export Diagnoseleitfaden](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) |
| 37 | Wie prüfe ich die LN-Konfiguration? | [LN-Konfiguration](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md) |
| 38 | Ist das Dokument in IDM angekommen? | [Export nach IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md) |
| 39 | Welche Verbindung fehlt noch? | [Checkliste für LN- und CSD-Integrationen](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) |
| 40 | Welches Zielfeld erhält die Rechnungsnummer? | [Dokumentexport-Mapping](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md) |

**Erwartetes Ergebnis** · Externe ID oder genaue Ablehnung ist dokumentiert.

## Testlauf <a href="#set-8" id="set-8"></a>

[Partner](README.md#role-5)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 41 | Welche Vorlage passt zum Test? | [Templates](../administration-and-setup/setup/testing/testing-module/templates.md) |
| 42 | Wie ergänze ich eine zweite Musterdatei? | [Eingaben](../administration-and-setup/setup/testing/testing-module/inputs.md) |
| 43 | Wie starte ich den Test im richtigen Tab? | [Test starten](../administration-and-setup/setup/testing/testing-module/start-a-test.md) |
| 44 | Welcher Schritt ist zuerst fehlgeschlagen? | [Protokolle und Verlauf](../administration-and-setup/setup/testing/testing-module/logs.md) |
| 45 | Wie setze ich nach dem Neuladen fort? | [Neu laden und fortsetzen](../administration-and-setup/setup/testing/testing-module/reload-and-resume.md) |

**Erwartetes Ergebnis** · Vorlage, Eingabe, Version und Ergebnis gehören zum selben Lauf.

## Betrieb und Übergabe <a href="#set-9" id="set-9"></a>

[Organisationsadmin](README.md#role-4)

| № | Lernfrage | Anleitung |
| --- | --- | --- |
| 46 | Welche Organisation ist aktiv? | [Firmeninformationen](../administration-and-setup/settings/global-settings/company-information/README.md) |
| 47 | Wie prüfe ich einen Änderungsvorschlag? | [Einstellungs-Assistent: Was der Chat kann](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) |
| 48 | Wie aktiviere ich Gruppenrechte? | [Berechtigungen aktivieren](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/activating-permissions.md) |
| 49 | Wie belege ich die Abnahme beim Kunden? | [Rechnungsautomatisierung mit DocBits testen](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) |
| 50 | Wie melde ich eine fehlende Anleitung? | [Ticket erstellen](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md) |

**Erwartetes Ergebnis** · Zuständigkeit, Berechtigung und offener Punkt sind dokumentiert.

Nichts gefunden? Nennen Sie im Support-Ticket den Suchbegriff, die Seite, Ihre Sprache und das erwartete Ergebnis. Entfernen Sie Kundendaten und Zugangsdaten aus Screenshots. [Ticket erstellen](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)

[Was möchten Sie in DocBits tun?](README.md) · [Die erste Rechnung in 15 Minuten](first-invoice.md)
