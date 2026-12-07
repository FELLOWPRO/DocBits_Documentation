# Fälle 12, 13: Kopfzuschlag – Zuschlag je Einheit innerhalb der Toleranz

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag auf Kopfebene je Einheit liegt im Vergleich zur Bestellung innerhalb der zulässigen Toleranz.

## Aktion:

Die Beispielzuordnung übernimmt den Zuschlag auf Kopfebene aus der Rechnung ohne Anpassungen.

## Beispiel:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $3.50
  * Quantity: 1,200 units
  * Total Header Charge Amount: $4,200.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.55 — 1.43% above the PO value, within the configured ±2% tolerance.
  * Quantity: 1,200 units
  * Total Header Charge Amount: $4,260.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±2%

Der Zuschlag auf Kopfebene je Einheit ($3.55) liegt im Vergleich zur Bestellung innerhalb der zulässigen Toleranz von 2%. Die Beispielzuordnung führt folgende Schritte aus:

1. **Accept the Header Charge Per Unit:** Die Beispielzuordnung akzeptiert den berechneten Zuschlag von $3.55, da er innerhalb der festgelegten Toleranzgrenze liegt.
2. **Process the Header Charge:** Die Beispielzuordnung verarbeitet die Rechnung mit dem gesamten Kopfzuschlag, der sich aus dem berechneten Zuschlag je Einheit und der Menge ergibt:
   * **Total Header Charge Amount = Quantity × Header Charge Per Unit**
   * **Total Header Charge Amount = 1,200 units × $3.55 = $4,260.00**
3. **Finalize the Invoice:** Die Beispielzuordnung verarbeitet die Transaktion ohne Anpassungen und übernimmt die Rechnung unverändert.
