# Fälle 12, 13: Positionszuschlag – Zuschlag je Einheit innerhalb der Toleranz

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag je Einheit auf der Rechnung liegt im Vergleich zur Bestellung innerhalb der zulässigen Toleranz.

## Aktion:

Die Beispielzuordnung übernimmt den Zuschlag je Einheit aus der Rechnung und verarbeitet die Transaktion ohne Anpassungen.

## Beispiel:

* **Purchase Order (PO):**
  * Charge Per Unit: $5.00
  * Quantity: 500 units
  * Total Charge Amount: $2,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.10 — 2% above the PO value, within the configured ±3% tolerance.
  * Quantity: 500 units
  * Total Charge Amount: $2,550.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±3%

Da der Zuschlag je Einheit ($5.10) im Vergleich zur Bestellung innerhalb der zulässigen Toleranz von 3% liegt, führt die Beispielzuordnung folgende Schritte aus:

1. **Accept the Charge Per Unit:** Die Beispielzuordnung akzeptiert den berechneten Zuschlag je Einheit von $5.10, da er innerhalb der festgelegten Toleranzgrenze liegt.
2. **Process the Transaction:** Die Beispielzuordnung verarbeitet die Rechnung mit dem Gesamtzuschlag, der sich aus Zuschlag je Einheit und Menge der Rechnung ergibt:
   * **Total Charge Amount = Quantity × Charge Per Unit**
   * **Total Charge Amount = 500 units × $5.10 = $2,550.00**
3. **Finalize the Invoice:** Die Beispielzuordnung verarbeitet die Transaktion ohne Anpassungen und übernimmt die Rechnung unverändert.
