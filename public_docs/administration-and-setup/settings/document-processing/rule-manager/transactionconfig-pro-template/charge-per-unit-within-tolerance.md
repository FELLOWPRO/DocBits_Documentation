# Fälle 12, 13: Positionszuschlag – Zuschlag je Einheit innerhalb der Toleranz

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag je Einheit auf der Rechnung liegt im Vergleich zur Bestellung innerhalb der zulässigen Toleranz.

## Aktion:

Die Beispielzuordnung übernimmt den Zuschlag je Einheit aus der Rechnung und verarbeitet die Transaktion ohne Anpassungen.

## Beispiel:

* **Bestellung:**
  * Zuschlag je Einheit: 5,00 USD
  * Menge: 500 Einheiten
  * Gesamtzuschlag: 2.500,00 USD
* **Eingangsrechnung:**
  * Zuschlag je Einheit: 5,10 USD — 2 % über dem vereinbarten Zuschlag, innerhalb der eingestellten Toleranz von ±3 %.
  * Menge: 500 Einheiten
  * Gesamtzuschlag: 2.550,00 USD
* **Toleranzgrenzen:**
  * Toleranz für den Zuschlag je Einheit: ±3 %

Da der Zuschlag je Einheit (5,10 USD) im Vergleich zur Bestellung innerhalb der zulässigen Toleranz von 3 % liegt, führt die Beispielzuordnung folgende Schritte aus:

1. **Zuschlag je Einheit übernehmen:** Die Beispielzuordnung akzeptiert den berechneten Zuschlag je Einheit von 5,10 USD, da er innerhalb der festgelegten Toleranzgrenze liegt.
2. **Transaktion verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem Gesamtzuschlag, der sich aus Zuschlag je Einheit und Menge der Rechnung ergibt:
   * **Gesamtzuschlag = Menge × Zuschlag je Einheit**
   * **Gesamtzuschlag = 500 Einheiten × 5,10 USD = 2.550,00 USD**
3. **Rechnung abschließen:** Die Beispielzuordnung verarbeitet die Transaktion ohne Anpassungen und übernimmt die Rechnung unverändert.
