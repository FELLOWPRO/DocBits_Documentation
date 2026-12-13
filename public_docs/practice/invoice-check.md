# Rechnung prüfen in 5 Minuten

Verwenden Sie nur eine Testorganisation ohne automatischen Versand, Freigabe oder produktiven Export. Ohne Testzugang können Sie die Werte im PDF prüfen.

{% file src="../.gitbook/assets/transformation-schulungsrechnung-20261028.pdf" %}

[Eingang](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [Bearbeitung](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [Prüfung](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [Bestellung](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) → [Freigabe](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [Export](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [Manueller Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

Laden Sie den Beleg einmal hoch. Notieren Sie die Dokument-ID. Prüfen Sie bei Verzögerung zuerst den Verlauf. [Dokument-Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [Validierungsbildschirm](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

Vergleichen Sie beide Zeilen mit dem Original. Speichern Sie Korrekturen und öffnen Sie den Beleg erneut.

**Erwartet** · `001` 10 × 200 + `002` 5 × 100 = 2 500 EUR

| Rechnungsnummer | Bestellung | Netto | Steuer | Gesamt |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 475,00 | **2.975,00 EUR** |

## 3–5 min · [Bildschirm für den Bestellabgleich](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

Prüfen Sie Nummer, Einheit und Wareneingang. Ändern Sie im Beispiel jeweils nur einen Wert.

| Bestellung · 001 | Beispiel · 10 × 200 EUR | Ergebnis |
| --- | --- | --- |
| Menge | 11 × 200 | +200 |
| Preis | 10 × 205 | +50 |
| Teillieferung | 6 × 200 | 1 200 · 4 × 200 = 800 offen |
| Rabatt | 2 000 − 5 % | 1 900 (−100) |
| Toleranz ±20 | 2 025 − 2 000 | +25 > 20 → Prüfung |

## [Rechnung genehmigen oder ablehnen](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

Prüfen Sie danach die zuständige Freigabestufe. Vergleichen Sie bei einem eingerichteten Testexport die externe Beleg-ID im Zielsystem. Die Wartezeit kommt zur Übung hinzu.

[Genehmigungsverlauf](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [Fehlerhilfe nach Symptom](diagnosis.md) · [Die erste Rechnung in 15 Minuten](first-invoice.md)
