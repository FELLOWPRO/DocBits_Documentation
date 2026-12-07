# Fall 14: Kopfzuschlag – Zuschlag je Einheit außerhalb der Toleranz (genehmigt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag auf Kopfebene je Einheit liegt außerhalb der Toleranz, wurde jedoch genehmigt.

## Aktion:

Die Beispielzuordnung übernimmt den genehmigten Zuschlag je Einheit in die Transaktion.

## Beispiel:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $2.50
  * Quantity: 2,000 units
  * Total Header Charge Amount: $5,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.00 — 20% above the PO value, outside the configured ±5% tolerance; approved.
  * Quantity: 2,000 units
  * Total Header Charge Amount: $6,000.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

Der Zuschlag auf Kopfebene je Einheit ($3.00) überschreitet die zulässige Toleranz von 5%, wurde jedoch genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Accept the Approved Header Charge Per Unit:** Die Beispielzuordnung akzeptiert den berechneten Zuschlag von $3.00, da er trotz Überschreitung der Toleranzgrenze genehmigt wurde.
2. **Process the Header Charge:** Die Beispielzuordnung verarbeitet die Rechnung anhand des genehmigten Zuschlags je Einheit und der Menge:
   * **Total Header Charge Amount = Quantity × Approved Header Charge Per Unit**
   * **Total Header Charge Amount = 2,000 units × $3.00 = $6,000.00**
3. **Finalize the Invoice:** Die Beispielzuordnung verarbeitet die Transaktion mit den genehmigten Zuschlägen und dem Gesamtbetrag von $6,000.00.
