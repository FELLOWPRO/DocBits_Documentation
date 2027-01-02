# Fall 10a: Menge unterhalb der Toleranz abgelehnt, Stückpreis innerhalb der Toleranz

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Die Menge unterschreitet den zulässigen Bereich (negative Toleranz) und wurde nicht genehmigt. Der Stückpreis liegt dagegen innerhalb der Toleranz.

## Aktion:

Die Beispielzuordnung passt die Menge an den genehmigten Wert an und behält den Stückpreis bei. Anschließend wird die Transaktion entsprechend verarbeitet.

## Beispiel:

* **Bestellung:**
  * Menge: 150 Einheiten
  * Stückpreis: 20,00 USD je Einheit
  * Gesamtbetrag: 3.000,00 USD
* **Eingangsrechnung:**
  * Menge: 140 Einheiten — 6,67 % unter der Bestellmenge, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde abgelehnt.
  * Stückpreis: 20,00 USD je Einheit (innerhalb der Toleranz)
  * Gesamtbetrag: 2.800,00 USD
* **Toleranzgrenzen:**
  * Mengentoleranz: ±5 %
  * Stückpreistoleranz: ±2 %

Die Menge (140 Einheiten) unterschreitet die zulässige Toleranzgrenze (6,67 % unter der Bestellmenge) und wurde nicht genehmigt. Der Stückpreis (20,00 USD) liegt innerhalb der Toleranz. Die Beispielzuordnung führt folgende Schritte aus:

1. **Mindermenge ablehnen:** Die Beispielzuordnung akzeptiert die niedrigere Menge nicht, da sie außerhalb des genehmigten Toleranzbereichs liegt.
2. **Menge anpassen:** Die Beispielzuordnung setzt die Menge auf den genehmigten Wert aus der Bestellung.
   * Genehmigte Menge = 150 Einheiten (laut Bestellung)
3. **Stückpreis beibehalten:** Der Stückpreis von 20,00 USD je Einheit liegt innerhalb der Toleranz und bleibt unverändert.
4. **Gesamtbetrag neu berechnen:** Die Beispielzuordnung berechnet den Gesamtbetrag anhand der genehmigten Menge und des akzeptierten Stückpreises:
   * **Gesamtbetrag = Genehmigte Menge × Stückpreis**
   * **Gesamtbetrag = 150 Einheiten × 20,00 USD je Einheit = 3.000,00 USD**
5. **Rechnung verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem angepassten Gesamtbetrag von 3.000,00 USD, der die genehmigte Menge und den genehmigten Stückpreis widerspiegelt. Der Lieferant soll die vollständige genehmigte Menge berechnen.
