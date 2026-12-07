# Fall 8b, 9b: Menge außerhalb der Toleranz (genehmigt), Stückpreis außerhalb der Toleranz (genehmigt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Sowohl die Menge als auch der Stückpreis liegen außerhalb der Toleranz, wurden jedoch genehmigt.

## Aktion:

Die Beispielzuordnung verarbeitet die Transaktion anhand der Rechnungswerte für Menge und Stückpreis und berücksichtigt gegebenenfalls erforderliche Anpassungen oder Positionszuschläge.

## Beispiel:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $25.00 per unit
  * Total Amount: $5,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% above the PO value, outside the configured ±5% tolerance; approved.
  * Unit Price: $27.00 per unit — 8% above the PO value, outside the configured ±2% tolerance; approved.
  * Total Amount: $5,940.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Sowohl die Menge (220 Einheiten) als auch der Stückpreis ($27.00) liegen außerhalb der zulässigen Toleranzgrenzen, wurden jedoch genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Accept the Approved Quantity:** Die Beispielzuordnung akzeptiert die berechnete Menge von 220 Einheiten, da sie trotz Überschreitung des Toleranzbereichs genehmigt wurde.
2. **Accept the Approved Unit Price:** Die Beispielzuordnung akzeptiert den berechneten Stückpreis von $27.00 je Einheit, da er trotz Überschreitung des Toleranzbereichs genehmigt wurde.
3. **Calculate the Total Amount:** Die Beispielzuordnung berechnet den Gesamtbetrag anhand der genehmigten Rechnungswerte:
   * **Total Amount = Quantity × Unit Price**
   * **Total Amount = 220 units × $27.00 per unit = $5,940.00**
4. **Apply Necessary Adjustments or Line Charges:** Je nach den Organisationsrichtlinien zum Umgang mit genehmigten Abweichungen kann die Beispielzuordnung zusätzliche Positionszuschläge oder Anpassungen berücksichtigen.
5. **Process the Invoice:** Die Beispielzuordnung verarbeitet die Rechnung mit den genehmigten Werten für Menge und Stückpreis und schließt die Transaktion mit dem Gesamtbetrag von $5,940.00 ab.
