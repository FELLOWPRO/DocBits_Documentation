# Infor M3 · Einrichtung und Abnahme

Prüfen Sie für ION den Connection Point und die Zieldivision. Vergleichen Sie beim API-Export die erste abgewiesene Position mit dem Mapping und der M3-Antwort.

[M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md)

1. **Auftrag** — Vereinbaren Sie Testorganisation, Rollen und ein messbares Abnahmekriterium. Prüfen Sie mit einem normalen Konto auch einen verweigerten Zugriff. [Einrichtung und Abnahme](implementation.md)
2. **Stammdaten** — Vergleichen Sie den Lieferanten und die Bestellposition mit den Stammdaten. Ordnen Sie Nummer, Währung und Steuer den Zielfeldern zu. [M3](../infor-integration-and-configuration/importing-customer-master-data/m3/README.md)
3. **Zuordnung** — `inv-4711` → `PO-45001234` → 2.975,00 EUR · [M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md) · [Rechnung prüfen in 5 Minuten](invoice-check.md)
4. **Test** — Testen Sie einen korrekten Beleg und eine Abweichung. Protokollieren Sie Sollwert, Istwert und externe ID. Bei Abweichung stoppen und die letzte geprüfte Konfiguration wiederherstellen. [Rechnungsautomatisierung mit DocBits testen](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [M3 API Export Diagnoseleitfaden](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

Vergleichen Sie Ziel, Zeitpunkt und externe ID vor einem erneuten Versand. [Dokument-Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
