# Fall 8a, 9a: Menge außerhalb der Toleranz (genehmigt), Stückpreis innerhalb der Toleranz

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Die Rechnungsmenge liegt außerhalb der zulässigen Toleranz, wurde jedoch genehmigt. Der Stückpreis liegt innerhalb der Toleranz.

## Aktion:

Die Beispielzuordnung akzeptiert die genehmigte Menge und den Stückpreis aus der Rechnung und verarbeitet die Transaktion entsprechend.

## Beispiel:

* **Bestellung:**
  * Menge: 150 Einheiten
  * Stückpreis: 12,00 USD je Einheit
  * Gesamtbetrag: 1.800,00 USD
* **Eingangsrechnung:**
  * Menge: 160 Einheiten — 6,67 % über der Bestellmenge, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde genehmigt.
  * Stückpreis: 12,00 USD je Einheit (innerhalb der Toleranz)
  * Gesamtbetrag: 1.920,00 USD
* **Toleranzgrenzen:**
  * Mengentoleranz: ±5 %
  * Stückpreistoleranz: ±2 %

Die Menge (160 Einheiten) überschreitet die zulässige Toleranzgrenze, wurde jedoch genehmigt. Der Stückpreis (12,00 USD) liegt innerhalb des zulässigen Bereichs. Die Beispielzuordnung führt folgende Schritte aus:

1. **Genehmigte Menge übernehmen:** Die Beispielzuordnung berücksichtigt, dass die Menge trotz Überschreitung des normalen Toleranzbereichs genehmigt wurde.
2. **Stückpreis übernehmen:** Der Stückpreis von 12,00 USD je Einheit liegt innerhalb der zulässigen Toleranz und wird daher aus der Rechnung übernommen.
3. **Transaktion verarbeiten:** Die Beispielzuordnung berechnet den Gesamtbetrag anhand der genehmigten Menge und des Stückpreises:
   * **Gesamtbetrag = Menge × Stückpreis**
   * **Gesamtbetrag = 160 Einheiten × 12,00 USD je Einheit = 1.920,00 USD**
4. **Rechnung abschließen:** Die Beispielzuordnung verarbeitet die Rechnung mit dem Gesamtbetrag von 1.920,00 USD, der die genehmigte Menge und den akzeptierten Stückpreis widerspiegelt.
