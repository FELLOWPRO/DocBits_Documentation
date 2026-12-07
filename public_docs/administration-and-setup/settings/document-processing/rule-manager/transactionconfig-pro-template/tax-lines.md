# Steuerzeilen

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Behandelt Abweichungen zwischen den Steuerbeträgen der Rechnung und der Bestellung.

## Aktion:

Die Beispielzuordnung passt die Steuerzeilen an die genehmigten Steuersätze und -beträge an. Prüfen Sie das Ergebnis anhand Ihrer geltenden steuerlichen Anforderungen.

## Beispiel:

* **Purchase Order (PO):**
  * Subtotal Amount: $10,000.00
  * Tax Rate: 8%
  * Expected Tax Amount: $800.00
  * Total Amount with Tax: $10,800.00
* **Invoice Received:**
  * Subtotal Amount: $10,000.00
  * Tax Rate: 10% (discrepancy)
  * Invoiced Tax Amount: $1,000.00
  * Total Amount with Tax: $11,000.00

Der Steuersatz der Rechnung (10%) weicht vom erwarteten Steuersatz (8%) ab und wurde nicht genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Reject the Invoiced Tax Rate:** Die Beispielzuordnung akzeptiert den Steuersatz von 10% nicht, da er nicht dem genehmigten Satz aus der Bestellung entspricht.
2. **Adjust the Tax Rate:** Die Beispielzuordnung setzt den Steuersatz auf den genehmigten Wert aus der Bestellung.
   * Adjusted Tax Rate = 8% (from PO)
3. **Recalculate the Tax Amount:** Die Beispielzuordnung berechnet den Steuerbetrag anhand des angepassten Steuersatzes neu:
   * **Corrected Tax Amount = Subtotal Amount × Adjusted Tax Rate**
   * **Corrected Tax Amount = $10,000.00 × 8% = $800.00**
4. **Recalculate the Total Amount:** Die Beispielzuordnung berechnet den Gesamtbetrag einschließlich Steuer neu:
   * **Corrected Total Amount with Tax = Subtotal Amount + Corrected Tax Amount**
   * **Corrected Total Amount with Tax = $10,000.00 + $800.00 = $10,800.00**
5. **Map the Difference:** Wenn die Exportzuordnung dies vorsieht, kann die zu viel berechnete Steuer einer Gutschrift oder Belastungsanzeige zugeordnet werden:
   * **Overcharged Tax = Original Invoice Tax Amount - Corrected Tax Amount**
   * **Overcharged Tax = $1,000.00 - $800.00 = $200.00**
6. **Process the Invoice:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Steuerbetrag von $800.00 und dem Gesamtbetrag von $10,800.00 und behandelt, sofern zugeordnet, die Steuerdifferenz von $200.00 als Gutschrift oder Belastungsanzeige.
