# Fall 14: Kopfzuschlag – Zuschlag je Einheit außerhalb der Toleranz (genehmigt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag auf Kopfebene je Einheit liegt außerhalb der Toleranz, wurde jedoch genehmigt.

## Aktion:

Die Beispielzuordnung übernimmt den genehmigten Zuschlag je Einheit in die Transaktion.

## Beispiel:

* **Bestellung:**
  * Kopfzuschlag je Einheit: 2,50 USD
  * Menge: 2.000 Einheiten
  * Kopfzuschlag insgesamt: 5.000,00 USD
* **Eingangsrechnung:**
  * Kopfzuschlag je Einheit: 3,00 USD — 20 % über dem vereinbarten Zuschlag, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde genehmigt.
  * Menge: 2.000 Einheiten
  * Kopfzuschlag insgesamt: 6.000,00 USD
* **Toleranzgrenzen:**
  * Toleranz für den Kopfzuschlag je Einheit: ±5 %

Der Zuschlag auf Kopfebene je Einheit (3,00 USD) überschreitet die zulässige Toleranz von 5 %, wurde jedoch genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Genehmigten Kopfzuschlag je Einheit übernehmen:** Die Beispielzuordnung akzeptiert den berechneten Zuschlag von 3,00 USD, da er trotz Überschreitung der Toleranzgrenze genehmigt wurde.
2. **Kopfzuschlag verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung anhand des genehmigten Zuschlags je Einheit und der Menge:
   * **Kopfzuschlag insgesamt = Menge × Genehmigter Kopfzuschlag je Einheit**
   * **Kopfzuschlag insgesamt = 2.000 Einheiten × 3,00 USD = 6.000,00 USD**
3. **Rechnung abschließen:** Die Beispielzuordnung verarbeitet die Transaktion mit den genehmigten Zuschlägen und dem Gesamtbetrag von 6.000,00 USD.
