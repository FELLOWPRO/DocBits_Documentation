# Fall 7: Menge innerhalb der Toleranz, Stückpreis außerhalb der Toleranz (positiv abgelehnt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Die Menge liegt innerhalb der Toleranz, der Stückpreis überschreitet jedoch den zulässigen Bereich (positive Toleranz) und ist nicht genehmigt.

## Aktion:

Die Beispielzuordnung lehnt den Rechnungsstückpreis ab, passt ihn an die Bestellung an und ordnet den zu viel berechneten Betrag, sofern die Exportzuordnung dies vorsieht, einer Belastungsanzeige oder Gutschrift zu.

## Beispiel:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $15.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 198 units — 1% below the PO value, within the configured ±2% tolerance.
  * Unit Price: $17.00 per unit — 13.33% above the PO value, outside the configured ±1% tolerance; rejected.
  * Total Amount: $3,366.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±2%
  * Unit Price Tolerance: ±1%

Da die Menge (198 Einheiten) innerhalb des zulässigen Toleranzbereichs liegt, der Stückpreis ($17.00) jedoch die zulässige Toleranz überschreitet und nicht genehmigt ist, führt die Beispielzuordnung Folgendes aus:

1. **Reject the Invoice Unit Price:** Die Beispielzuordnung akzeptiert den berechneten Stückpreis von $17.00 nicht.
2. **Adjust the Unit Price:** Die Beispielzuordnung passt den Stückpreis an den ursprünglichen Stückpreis der Bestellung an.
   * Adjusted Unit Price = $15.00 (from PO)
3. **Calculate the Corrected Total Amount:** Mit dem angepassten Stückpreis berechnet die Beispielzuordnung den Gesamtbetrag neu.
   * **Corrected Total Amount = Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 198 units × $15.00 per unit = $2,970.00**
4. **Map the Difference:** Wenn die Exportzuordnung dies vorsieht, kann der zu viel berechnete Betrag einer Belastungsanzeige oder Gutschrift zugeordnet werden.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $3,366.00 - $2,970.00 = $396.00**
5. **Process the Invoice:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Gesamtbetrag von $2,970.00 und behandelt, sofern zugeordnet, den zu viel berechneten Betrag von $396.00 als Belastungsanzeige oder Gutschrift.
