# Fall 10b: Menge unterhalb der Toleranz abgelehnt, Stückpreisabweichung abgelehnt

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Sowohl die Quantity als auch der Unit Price liegen außerhalb der Toleranz; keiner der Werte wurde genehmigt.

## Aktion:

Die Beispielzuordnung lehnt die Rechnungsdaten ab, passt die Werte an die Bestellung an und ordnet die Differenz, sofern die Exportzuordnung das vorsieht, einer Belastungsanzeige oder Gutschrift zu.

## Beispiel:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Sowohl die Quantity (140 Einheiten) als auch der Unit Price ($33.00) liegen außerhalb der zulässigen Toleranzgrenzen; keiner der Werte wurde genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Reject the Invoice Data:** Die Beispielzuordnung akzeptiert weder die berechnete Menge noch den Stückpreis, da beide von den Toleranzgrenzen abweichen.
2. **Adjust the Quantity:** Die Beispielzuordnung setzt die Menge auf den ursprünglichen Bestellwert.
   * Adjusted Quantity = 150 units (from PO)
3. **Adjust the Unit Price:** Die Beispielzuordnung setzt den Stückpreis auf den ursprünglichen Wert aus der Bestellung.
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **Recalculate the Total Amount:** Die Beispielzuordnung berechnet den Total Amount anhand der angepassten Quantity und des angepassten Unit Price neu:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **Map the Difference:** Da der ursprüngliche Rechnungsbetrag höher als der korrigierte Gesamtbetrag war, kann der zu viel berechnete Betrag einer Belastungsanzeige oder Gutschrift zugeordnet werden, wenn die Exportzuordnung das vorsieht.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $4,620.00 - $4,500.00 = $120.00**
6. **Process the Invoice:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Gesamtbetrag von $4,500.00 und behandelt, sofern zugeordnet, den Mehrbetrag von $120.00 als Belastungsanzeige oder Gutschrift.
