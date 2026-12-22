# Was möchten Sie in DocBits tun?

[Rechnung prüfen in 5 Minuten](invoice-check.md) · [20 Suchbeispiele](search-examples.md) · [Fehlerhilfe nach Symptom](diagnosis.md) · [Einrichtung und Abnahme](implementation.md)

[Die erste Rechnung in 15 Minuten](first-invoice.md) · [50 Praxisfälle nach Aufgabe](50-cases.md) · [Beispiele](../advanced-functions-and-tools/docbits-mcp/examples.md)

## Was funktioniert gerade nicht?

**Rechnung fehlt** · Prüfen Sie Filter und den letzten erfolgreichen Import, bevor Sie erneut hochladen. [Importieren](../administration-and-setup/settings/document-processing/import/README.md)

**Feld ist rot** · Vergleichen Sie OCR-Text und Original. Suchen Sie danach die beanstandete Regel. [Regelausführungsprotokolle](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**Bestellung stimmt nicht** · Prüfen Sie Nummer, Lieferant und Einheit. Bei 118 EUR und 50 EUR zugeordnet bleiben 68 EUR offen. [Bildschirm für den Bestellabgleich](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

**Freigabe steht aus** · Prüfen Sie den Genehmigungsverlauf und die aktuelle Stufe. Prüfen Sie eine Vertretung separat, sofern verfügbar. [Genehmigungsverlauf](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**Export unklar** · Vergleichen Sie Ziel, Zeitpunkt und externe Beleg-ID vor einem erneuten Export. [Checkliste für LN- und CSD-Integrationen](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## Zugriff und Änderungen

Die Berufsbezeichnung verleiht keine Rechte. Für den Einstellungsassistenten benötigen Sie Zugriff auf die Einstellungen und eine Freischaltung. Im Dokument erklärt der Validierungsassistent blockierte Felder. Für eine Verbindung über MCP gelten die Rechte des verbundenen Kontos.

[Zugangskontrolle](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Einstellungs-Assistent](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## Kunde · Rechnung finden und prüfen <a href="#role-1" id="role-1"></a>

Prüfen Sie zuerst Ihre Organisation und den Status der Rechnung. Öffnen Sie den Beleg und vergleichen Sie die markierte Stelle mit dem Original. Fehlt der Zugriff auf Einstellungen, geben Sie Beleg-ID und Zeitpunkt an den Admin weiter.

[Die erste Rechnung in 15 Minuten](first-invoice.md) · [Globale Schnellsuche](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Validierungsbildschirm](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [Bildschirm für den Bestellabgleich](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

[Kunde · Rechnungen fehlen](50-cases.md#chat-1)

## Junior Consultant · Dokumenttyp einrichten <a href="#role-2" id="role-2"></a>

Prüfen Sie für eine Gutschrift zuerst den aktiven Dokumenttyp, dann Feldgruppe und Stammdaten. Testen Sie eine Pflichtfeldregel mit und ohne Bestellung sowie mit leerer Rechnungsnummer. Halten Sie den Entwurf bis zur Abnahme inaktiv.

[Aktivierung](../administration-and-setup/settings/global-settings/document-types/activation.md) · [Hinzufügen und Bearbeiten von Feldern](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [Stammdaten-Einstellungen](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [Benutzerdefinierte Validierungsregeln](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [Importieren](../administration-and-setup/settings/document-processing/import/README.md)

[Junior Consulting · Gutschriften einrichten](50-cases.md#chat-2)

## Senior Consultant · Fehler eingrenzen <a href="#role-3" id="role-3"></a>

Grenzen Sie den ersten abweichenden Schritt mit Dokument-ID, Uhrzeit und Regelversion ein. Vergleichen Sie denselben Lieferanten mit einem fehlerfreien Kontrollbeleg. Bei Abweichungen zuerst Einheit, Menge und Preis getrennt prüfen.

[Regelausführungsprotokolle](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [Welcher Extraktionspfad wurde verwendet?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [M3 API Export Diagnoseleitfaden](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [Checkliste für LN- und CSD-Integrationen](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[Senior Consulting · eine Regel nachvollziehen](50-cases.md#chat-3)

## Organisationsadmin · Zugriffe und Betrieb prüfen <a href="#role-4" id="role-4"></a>

Täglich offene Importe und Exporte prüfen. Wöchentlich Fehler nach Quelle und Regel gruppieren. Monatlich Gruppenrechte und Vertretungen kontrollieren. Für jede Änderung Organisation, bisherigen Wert und erwartete Wirkung dokumentieren.

[Einstellungs-Assistent: Was der Chat kann](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [Zugangskontrolle](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Vertreterregel für Genehmigungen](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [Protokolle und Verlauf](../administration-and-setup/setup/testing/testing-module/logs.md)

[Organisationsadmin · QR-Erkennung ändern](50-cases.md#chat-5)

Bitten Sie den Chat um einen Vorschlag, zum Beispiel „Zeig mir, was sich ändert, wenn wir die QR-Erkennung ausschalten.“ Der technische Name in der Aufnahme ist optional. **Zur Einstellung** öffnet die Seite. **Übernehmen** öffnet die Vorschau.

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-de.png" alt="Vorschau der QR-Erkennung für die gesamte Organisation" width="375"><figcaption><p>Vorschau der QR-Erkennung für die gesamte Organisation</p></figcaption></figure>

Prüfen Sie die Organisation und die Richtung **An → Aus**. **Abbrechen** lässt alles unverändert, wie in diesem Beispiel. Nur wenn der Vorschlag stimmt und die Änderung freigegeben ist, wählen Sie **Bestätigen**. Lesen Sie den Wert danach erneut. Wenn eine Rücknahme angeboten wird, beachten Sie die angezeigte Frist.

## Partner · Kundenabnahme vorbereiten <a href="#role-5" id="role-5"></a>

Prüfen Sie Umgebung, Organisation und freigegebene Module. Verwenden Sie synthetische Belege. Dokumentieren Sie Sollwert, Ergebnis, Version und Verantwortliche. Lösen Sie Gruppen und Referenzen für jeden Mandanten neu auf.

[Rechnungsautomatisierung mit DocBits testen](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Templates](../administration-and-setup/setup/testing/testing-module/templates.md) · [Eingaben](../administration-and-setup/setup/testing/testing-module/inputs.md) · [Protokolle und Verlauf](../administration-and-setup/setup/testing/testing-module/logs.md)

## Drei Freigabefälle zum Testen

Betragsgrenze mit Gleichheit und kleinstem Mehrbetrag prüfen. [Advanced-Geschäftsfall: Rechnungsrouting](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

Sofern die Vertretung verfügbar ist, je einen Vorgang vor, während und nach der Vertretung testen. [Vertreterregel für Genehmigungen](../end-user-and-partner-section/end-user-section/approval-delegation.md)

Bei zwei Stufen Empfänger je Kostenstelle und Reihenfolge prüfen. Bei fehlender Zuordnung die Eskalation dokumentieren und den Export stoppen. [Rechnungsfreigaben konfigurieren und testen](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[Zweistufige Genehmigung mit Entscheidungstabellen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/de/b4e0e626e99a1297/index.html?v=short-workflow-two-step)

Nichts gefunden? Nennen Sie im Support-Ticket den Suchbegriff, die Seite, Ihre Sprache und das erwartete Ergebnis. Entfernen Sie Kundendaten und Zugangsdaten aus Screenshots. [Ticket erstellen](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)
