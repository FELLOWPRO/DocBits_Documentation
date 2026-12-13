# Infor CSD · Einrichtung und Abnahme

Verfolgen Sie die Rechnungsnachricht über ION bis zur Lieferantenrechnung in CSD. Testen Sie die Rückschreibung von Lieferanten separat.

[Infor-CSD-Integration](../infor-integration-and-configuration/exporting-to-infor/csd/README.md)

1. **Auftrag** — Vereinbaren Sie Testorganisation, Rollen und ein messbares Abnahmekriterium. Prüfen Sie mit einem normalen Konto auch einen verweigerten Zugriff. [Einrichtung und Abnahme](implementation.md)
2. **Stammdaten** — Vergleichen Sie den Lieferanten und die Bestellposition mit den Stammdaten. Ordnen Sie Nummer, Währung und Steuer den Zielfeldern zu. [API-Integration mit DocBits planen](../advanced-functions-and-tools/api-integration/README.md)
3. **Zuordnung** — `inv-4711` → `PO-45001234` → 2.975,00 EUR · [Infor-CSD-Integration](../infor-integration-and-configuration/exporting-to-infor/csd/README.md) · [Rechnung prüfen in 5 Minuten](invoice-check.md)
4. **Test** — Testen Sie einen korrekten Beleg und eine Abweichung. Protokollieren Sie Sollwert, Istwert und externe ID. Bei Abweichung stoppen und die letzte geprüfte Konfiguration wiederherstellen. [Daten mit der DocBits API importieren und exportieren](../advanced-functions-and-tools/api-integration/import-and-export.md) · [Checkliste für LN- und CSD-Integrationen](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

Vergleichen Sie Ziel, Zeitpunkt und externe ID vor einem erneuten Versand. [Dokument-Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
