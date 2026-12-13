# Infor LN · Einrichtung und Abnahme

Prüfen Sie finanzielle und logistische Gesellschaft sowie Lieferanten-ID. Wählen Sie den vereinbarten Weg über die LN-Rechnungs-API oder ION/BOD und prüfen Sie die Belegnummer in LN.

[Infor-LN-Integration](../infor-integration-and-configuration/exporting-to-infor/ln/README.md)

1. **Auftrag** — Vereinbaren Sie Testorganisation, Rollen und ein messbares Abnahmekriterium. Prüfen Sie mit einem normalen Konto auch einen verweigerten Zugriff. [Einrichtung und Abnahme](implementation.md)
2. **Stammdaten** — Vergleichen Sie den Lieferanten und die Bestellposition mit den Stammdaten. Ordnen Sie Nummer, Währung und Steuer den Zielfeldern zu. [LN](../infor-integration-and-configuration/importing-customer-master-data/ln/README.md)
3. **Zuordnung** — `inv-4711` → `PO-45001234` → 2.975,00 EUR · [Infor-LN-Integration](../infor-integration-and-configuration/exporting-to-infor/ln/README.md) · [Rechnung prüfen in 5 Minuten](invoice-check.md)
4. **Test** — Testen Sie einen korrekten Beleg und eine Abweichung. Protokollieren Sie Sollwert, Istwert und externe ID. Bei Abweichung stoppen und die letzte geprüfte Konfiguration wiederherstellen. [Rechnungsautomatisierung mit DocBits testen](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Checkliste für LN- und CSD-Integrationen](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

Vergleichen Sie Ziel, Zeitpunkt und externe ID vor einem erneuten Versand. [Dokument-Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
