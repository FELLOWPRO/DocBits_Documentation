# Die erste Rechnung in 15 Minuten

Im Testsystem arbeiten. Automatische Freigaben, Versand und produktive Exporte müssen ausgeschlossen sein. Ohne Uploadrecht können Sie den Beleg und die gespeicherten Testergebnisse offline prüfen.

## 0–3 min · Workflow-Übungspaket

Laden Sie das Übungspaket herunter und öffnen Sie die Musterrechnung. Prüfen Sie Nummer und Währung. Die Rechnung ist fiktiv und darf nicht bezahlt werden.

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [Workflow-Übungspaket](../administration-and-setup/workflow/workflow-training-kit.md)

[Kunde · Rechnungen fehlen](50-cases.md#chat-1)

## 3–6 min · Manueller Import

Importieren Sie die PDF einmal in die Testorganisation. Notieren Sie die Dokument-ID. Prüfen Sie bei Verzögerung den Verlauf und suchen Sie nach der Nummer, bevor Sie einen zweiten Import erwägen.

[Manueller Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [Dokumentstatus](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [Dokument-Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[Junior Consulting · Gutschriften einrichten](50-cases.md#chat-2)

## 6–10 min · Validierungsbildschirm

Vergleichen Sie beide Positionen mit dem Original. Bei einer Abweichung zuerst OCR-Text, Feldzuordnung und Validierungsregel in dieser Reihenfolge prüfen.

| Positionen | Netto | Steuer | Gesamt |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[Kopffeld-Check: Woher die Daten kommen](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [Automatische Überprüfungen im Validierungsbildschirm](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [Fehlender Text in der OCR-Extraktion](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[Senior Consulting · eine Regel nachvollziehen](50-cases.md#chat-3)

## 10–15 min · Advanced-Geschäftsfall: Rechnungsrouting

Lesen Sie die gespeicherten Testantworten. Die Grenze im Übungspaket liegt bei mehr als 1.000 EUR. Für die Musterrechnung ist eine Prüfung vorgesehen. Simulierte Aktionen belegen keine Freigabe und keine ERP-Buchung.

[Organisationsadmin · QR-Erkennung ändern](50-cases.md#chat-5)

[Advanced-Geschäftsfall: Rechnungsrouting](../administration-and-setup/workflow/advanced-workflow-case-study.md) · [Rechnungsfreigaben konfigurieren und testen](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [Genehmigungsverlauf](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## Abnahmetests

Testen Sie den Aufbau vor dem fachlichen Ablauf. Die JSON-Fälle ändern die Werte separat. Prüfen Sie alle sieben gespeicherten Ergebnisse mit dem mitgelieferten Skript.

| JSON | EUR | Erwartetes Ergebnis |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[Workflow-Übungspaket](../administration-and-setup/workflow/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

Kurzvideo · [Einen Workflow validieren](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/de/b4e0e626e99a1297/index.html?v=short-workflow-validate) · [Untertitel](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/de.vtt)

* `00:00` · Validieren prüft den Aufbau
* `00:16` · Meldung anklicken, Karte finden
* `00:27` · Keine Meldungen: gültig
* `00:35` · Erst validieren, dann testen

## Zielsystem nach der Freigabe prüfen

**M3** · Vergleichen Sie Firma, Rechnungsnummer, Betrag und Rückmeldung der Transaktion. [M3 API Export Diagnoseleitfaden](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · Kontrollieren Sie die Zuordnung von Steuer und Positionen sowie die externe Nummer. [LN-Konfiguration](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · Suchen Sie im Archiv nach Dokumenttyp und Schlüssel. Ein Archivtreffer allein belegt keine Buchung. [Export nach IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[Checkliste für LN- und CSD-Integrationen](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [Dokumentexport-Mapping](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

Nächster Schritt · [50 Praxisfälle nach Aufgabe](50-cases.md) · [Was möchten Sie in DocBits tun?](README.md)
