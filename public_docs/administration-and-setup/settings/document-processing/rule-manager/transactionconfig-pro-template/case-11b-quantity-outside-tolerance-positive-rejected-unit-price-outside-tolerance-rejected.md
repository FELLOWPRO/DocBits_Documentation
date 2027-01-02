# Fall 11b: Menge oberhalb der Toleranz abgelehnt, Stückpreisabweichung abgelehnt

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Die Menge überschreitet den zulässigen Bereich (positive Abweichung) und wird abgelehnt. Auch der Stückpreis liegt außerhalb der Toleranz und wird abgelehnt.

## Aktion:

Die Beispielzuordnung passt Menge und Stückpreis an die genehmigten Bestellwerte an, lehnt darüber hinausgehende Werte ab und verarbeitet die Transaktion.

## Beispiel:

* **Bestellung:**
  * Menge: 200 Einheiten
  * Stückpreis: 50,00 USD je Einheit
  * Gesamtbetrag: 10.000,00 USD
* **Eingangsrechnung:**
  * Menge: 220 Einheiten — 10 % über der Bestellmenge, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde abgelehnt.
  * Stückpreis: 55,00 USD je Einheit — 10 % über dem vereinbarten Stückpreis, außerhalb der eingestellten Toleranz von ±2 %. Die Abweichung wurde abgelehnt.
  * Gesamtbetrag: 12.100,00 USD
* **Toleranzgrenzen:**
  * Mengentoleranz: ±5 %
  * Stückpreistoleranz: ±2 %

Sowohl die Menge (220 Einheiten) als auch der Stückpreis (55,00 USD) überschreiten die zulässigen Toleranzgrenzen. Keiner der Werte wurde genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Mehrmenge ablehnen:** Die Beispielzuordnung akzeptiert die berechnete Menge von 220 Einheiten nicht und passt sie an die ursprüngliche Bestellung an.
   * Angepasste Menge = 200 Einheiten (laut Bestellung)
2. **Stückpreis der Rechnung ablehnen:** Die Beispielzuordnung akzeptiert den berechneten Stückpreis von 55,00 USD nicht und passt ihn an die ursprüngliche Bestellung an.
   * Angepasster Stückpreis = 50,00 USD je Einheit (laut Bestellung)
3. **Gesamtbetrag neu berechnen:** Die Beispielzuordnung berechnet den Gesamtbetrag anhand der angepassten Menge und des angepassten Stückpreises:
   * **Korrigierter Gesamtbetrag = Angepasste Menge × Angepasster Stückpreis**
   * **Korrigierter Gesamtbetrag = 200 Einheiten × 50,00 USD je Einheit = 10.000,00 USD**
4. **Rechnung verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Gesamtbetrag von 10.000,00 USD. Die Mehrmenge und der höhere Stückpreis werden abgelehnt.
