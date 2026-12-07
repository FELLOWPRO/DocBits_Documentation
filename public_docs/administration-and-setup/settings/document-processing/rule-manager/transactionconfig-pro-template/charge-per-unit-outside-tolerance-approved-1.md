# Fall 14: Positionszuschlag – Zuschlag je Einheit außerhalb der Toleranz (genehmigt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag je Einheit liegt außerhalb der Toleranz, wurde jedoch genehmigt.

## Aktion:

Die Beispielzuordnung akzeptiert den Zuschlag je Einheit, berücksichtigt die genehmigten Zuschläge und verarbeitet die Transaktion entsprechend.

## Beispiel:

* **Purchase Order (PO):**
  * Charge Per Unit: $4.50
  * Quantity: 1,000 units
  * Total Charge Amount: $4,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.00 — 11.11% above the PO value, outside the configured ±5% tolerance; approved.
  * Quantity: 1,000 units
  * Total Charge Amount: $5,000.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±5%

Der Zuschlag je Einheit ($5.00) liegt außerhalb der zulässigen Toleranz von 5%, wurde jedoch genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Accept the Approved Charge Per Unit:** Die Beispielzuordnung akzeptiert den berechneten Zuschlag von $5.00, da er trotz Überschreitung der Toleranzgrenze genehmigt wurde.
2. **Process the Transaction:** Die Beispielzuordnung verarbeitet die Rechnung anhand des genehmigten Zuschlags je Einheit und der Menge:
   * **Total Charge Amount = Quantity × Approved Charge Per Unit**
   * **Total Charge Amount = 1,000 units × $5.00 = $5,000.00**
3. **Finalize the Invoice:** Die Beispielzuordnung verarbeitet die Transaktion mit den genehmigten Zuschlägen und dem Gesamtbetrag von $5,000.00.
