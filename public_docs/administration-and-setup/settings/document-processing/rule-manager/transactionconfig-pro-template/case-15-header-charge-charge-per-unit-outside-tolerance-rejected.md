# Fall 15: Kopfzuschlag – Zuschlag je Einheit außerhalb der Toleranz (abgelehnt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag auf Kopfebene je Einheit liegt außerhalb der Toleranz und wurde nicht genehmigt.

## Aktion:

Die Beispielzuordnung passt den Kopfzuschlag an die Bestellung an, verarbeitet die Transaktion entsprechend und ordnet die Differenz, sofern die Exportzuordnung dies vorsieht, einer Belastungsanzeige oder Gutschrift zu.

## Beispiel:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $4.00
  * Quantity: 1,500 units
  * Total Header Charge Amount: $6,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $5.00 — 25% above the PO value, outside the configured ±5% tolerance; rejected.
  * Quantity: 1,500 units
  * Total Header Charge Amount: $7,500.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

Der Zuschlag auf Kopfebene je Einheit ($5.00) überschreitet die zulässige Toleranz von 5% und wurde nicht genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Reject the Invoiced Header Charge Per Unit:** Die Beispielzuordnung akzeptiert den Zuschlag von $5.00 nicht, da die Abweichung die Toleranzgrenze überschreitet.
2. **Adjust the Header Charge Per Unit:** Die Beispielzuordnung setzt den Zuschlag auf den ursprünglichen Bestellwert oder den genehmigten Wert:
   * Adjusted Header Charge Per Unit = $4.00 (from PO)
3. **Recalculate the Total Header Charge Amount:** Die Beispielzuordnung berechnet den gesamten Zuschlagsbetrag anhand des angepassten Zuschlags je Einheit neu:
   * **Corrected Total Header Charge Amount = Quantity × Adjusted Header Charge Per Unit**
   * **Corrected Total Header Charge Amount = 1,500 units × $4.00 = $6,000.00**
4. **Map the Difference:** Da der ursprüngliche Rechnungsbetrag höher als der korrigierte Gesamtbetrag war, kann der zu viel berechnete Betrag einer Belastungsanzeige oder Gutschrift zugeordnet werden, wenn die Exportzuordnung dies vorsieht:
   * **Overcharged Amount = Original Invoice Total - Corrected Total Header Charge Amount**
   * **Overcharged Amount = $7,500.00 - $6,000.00 = $1,500.00**
5. **Process the Invoice:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Zuschlagsgesamtbetrag von $6,000.00 und behandelt, sofern zugeordnet, den zu viel berechneten Betrag von $1,500.00 als Belastungsanzeige oder Gutschrift.
