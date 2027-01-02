# Fälle 12, 13: Kopfzuschlag – Zuschlag je Einheit innerhalb der Toleranz

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag auf Kopfebene je Einheit liegt im Vergleich zur Bestellung innerhalb der zulässigen Toleranz.

## Aktion:

Die Beispielzuordnung übernimmt den Zuschlag auf Kopfebene aus der Rechnung ohne Anpassungen.

## Beispiel:

* **Bestellung:**
  * Kopfzuschlag je Einheit: 3,50 USD
  * Menge: 1.200 Einheiten
  * Kopfzuschlag insgesamt: 4.200,00 USD
* **Eingangsrechnung:**
  * Kopfzuschlag je Einheit: 3,55 USD — 1,43 % über dem vereinbarten Zuschlag, innerhalb der eingestellten Toleranz von ±2 %.
  * Menge: 1.200 Einheiten
  * Kopfzuschlag insgesamt: 4.260,00 USD
* **Toleranzgrenzen:**
  * Toleranz für den Kopfzuschlag je Einheit: ±2 %

Der Zuschlag auf Kopfebene je Einheit (3,55 USD) liegt im Vergleich zur Bestellung innerhalb der zulässigen Toleranz von 2 %. Die Beispielzuordnung führt folgende Schritte aus:

1. **Kopfzuschlag je Einheit übernehmen:** Die Beispielzuordnung akzeptiert den berechneten Zuschlag von 3,55 USD, da er innerhalb der festgelegten Toleranzgrenze liegt.
2. **Kopfzuschlag verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem gesamten Kopfzuschlag, der sich aus dem berechneten Zuschlag je Einheit und der Menge ergibt:
   * **Kopfzuschlag insgesamt = Menge × Kopfzuschlag je Einheit**
   * **Kopfzuschlag insgesamt = 1.200 Einheiten × 3,55 USD = 4.260,00 USD**
3. **Rechnung abschließen:** Die Beispielzuordnung verarbeitet die Transaktion ohne Anpassungen und übernimmt die Rechnung unverändert.
