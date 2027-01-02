# Fall 14: Positionszuschlag – Zuschlag je Einheit außerhalb der Toleranz (genehmigt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag je Einheit liegt außerhalb der Toleranz, wurde jedoch genehmigt.

## Aktion:

Die Beispielzuordnung akzeptiert den Zuschlag je Einheit, berücksichtigt die genehmigten Zuschläge und verarbeitet die Transaktion entsprechend.

## Beispiel:

* **Bestellung:**
  * Zuschlag je Einheit: 4,50 USD
  * Menge: 1.000 Einheiten
  * Gesamtzuschlag: 4.500,00 USD
* **Eingangsrechnung:**
  * Zuschlag je Einheit: 5,00 USD — 11,11 % über dem vereinbarten Zuschlag, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde genehmigt.
  * Menge: 1.000 Einheiten
  * Gesamtzuschlag: 5.000,00 USD
* **Toleranzgrenzen:**
  * Toleranz für den Zuschlag je Einheit: ±5 %

Der Zuschlag je Einheit (5,00 USD) liegt außerhalb der zulässigen Toleranz von 5 %, wurde jedoch genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Genehmigten Zuschlag je Einheit übernehmen:** Die Beispielzuordnung akzeptiert den berechneten Zuschlag von 5,00 USD, da er trotz Überschreitung der Toleranzgrenze genehmigt wurde.
2. **Transaktion verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung anhand des genehmigten Zuschlags je Einheit und der Menge:
   * **Gesamtzuschlag = Menge × Genehmigter Zuschlag je Einheit**
   * **Gesamtzuschlag = 1.000 Einheiten × 5,00 USD = 5.000,00 USD**
3. **Rechnung abschließen:** Die Beispielzuordnung verarbeitet die Transaktion mit den genehmigten Zuschlägen und dem Gesamtbetrag von 5.000,00 USD.
