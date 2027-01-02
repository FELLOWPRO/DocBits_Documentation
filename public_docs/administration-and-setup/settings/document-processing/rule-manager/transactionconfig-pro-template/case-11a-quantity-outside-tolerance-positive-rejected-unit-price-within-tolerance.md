# Fall 11a: Menge oberhalb der Toleranz abgelehnt, Stückpreis innerhalb der Toleranz

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Die Rechnungsmenge überschreitet den zulässigen Bereich (positive Abweichung) und wird abgelehnt. Der Stückpreis liegt innerhalb der Toleranz.

## Aktion:

Die Beispielzuordnung setzt die Menge auf den genehmigten Wert, behält den Stückpreis bei und verarbeitet die Transaktion. Die Mehrmenge wird abgelehnt und nicht berechnet.

## Beispiel:

* **Bestellung:**
  * Menge: 100 Einheiten
  * Stückpreis: 8,00 USD je Einheit
  * Gesamtbetrag: 800,00 USD
* **Eingangsrechnung:**
  * Menge: 110 Einheiten — 10 % über der Bestellmenge, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde abgelehnt.
  * Stückpreis: 8,00 USD je Einheit (innerhalb der Toleranz)
  * Gesamtbetrag: 880,00 USD
* **Toleranzgrenzen:**
  * Mengentoleranz: ±5 %
  * Stückpreistoleranz: ±2 %

Die Menge (110 Einheiten) überschreitet die zulässige Toleranzgrenze (positive Abweichung von 10 %) und wurde nicht genehmigt. Der Stückpreis (8,00 USD) liegt innerhalb der Toleranz. Die Beispielzuordnung führt folgende Schritte aus:

1. **Mehrmenge ablehnen:** Die Beispielzuordnung lehnt die Menge ab, die über die genehmigte Toleranzgrenze hinausgeht.
2. **Menge anpassen:** Die Beispielzuordnung setzt die Menge auf den genehmigten Wert aus der Bestellung.
   * Genehmigte Menge = 100 Einheiten (laut Bestellung)
3. **Stückpreis beibehalten:** Der Stückpreis von 8,00 USD je Einheit liegt innerhalb der Toleranz und bleibt unverändert.
4. **Gesamtbetrag neu berechnen:** Die Beispielzuordnung berechnet den Gesamtbetrag anhand der genehmigten Menge und des akzeptierten Stückpreises:
   * **Gesamtbetrag = Genehmigte Menge × Stückpreis**
   * **Gesamtbetrag = 100 Einheiten × 8,00 USD je Einheit = 800,00 USD**
5. **Rechnung verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem angepassten Gesamtbetrag von 800,00 USD. Berücksichtigt werden nur die genehmigte Menge und der genehmigte Stückpreis. Die Mehrmenge von 10 Einheiten wird abgelehnt und nicht berechnet.
