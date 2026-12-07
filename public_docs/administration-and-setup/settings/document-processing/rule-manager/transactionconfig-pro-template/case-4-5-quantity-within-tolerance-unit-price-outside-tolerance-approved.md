# Fall 4, 5: Menge innerhalb der Toleranz, Stückpreis außerhalb der Toleranz (genehmigt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Die Rechnungsmenge liegt innerhalb der Toleranz, der Stückpreis dagegen außerhalb des zulässigen Bereichs. Die zuständigen Stellen haben diese Stückpreisabweichung jedoch geprüft und genehmigt.

## Aktion:

Die Beispielzuordnung passt den Stückpreis an die Bestellung an und berücksichtigt die Differenz gegebenenfalls über Positionszuschläge.

## Beispiel:

**Purchase Order (PO):**

Quantity: 100 units

Unit Price: $10.00 per unit

Total Amount: $1,000.00

**Invoice Received:**

Quantity: 100 units (within tolerance)

Unit Price: $11.00 per unit (outside tolerance of ±5%)

Total Amount: $1,100.00

**Tolerance Levels:**

Quantity Tolerance: ±2%

Unit Price Tolerance: ±5% (expected range: $9.50 to $10.50)

**Approval:**

* The $11.00 unit price is outside the tolerance range but has been manually approved by the appropriate department.

Die Menge liegt innerhalb der Toleranz. Der Stückpreis liegt außerhalb der Toleranz, wurde jedoch genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Adjust the Unit Price**: Die Beispielzuordnung setzt den Stückpreis auf den Bestellwert zurück, da die Abweichung genehmigt wurde:

* **Adjusted Unit Price = $10.00 per unit**

* **Adjusted Total Amount = 100 units × $10.00 per unit = $1,000.00**

2. **Apply a Line Charge for the Difference**: Der genehmigte Stückpreis von $11.00 liegt über dem Bestellstückpreis von $10.00. Die Beispielzuordnung berücksichtigt diese Differenz daher als Positionszuschlag:

* **Line Charge Amount = (Approved Invoice Unit Price - PO Unit Price) × Quantity**

* **Line Charge Amount = ($11.00 - $10.00) × 100 units = $100.00**

3. **Process the Invoice**: Die Beispielzuordnung verarbeitet die Rechnung mit folgenden Beträgen:

* **Base Amount:** $1,000.00

* **Line Charge:** $100.00

* **Total Processed Amount:** $1,100.00
