# Fall 15: Kopfzuschlag – Zuschlag je Einheit außerhalb der Toleranz (abgelehnt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Der Zuschlag auf Kopfebene je Einheit liegt außerhalb der Toleranz und wurde nicht genehmigt.

## Aktion:

Die Beispielzuordnung passt den Kopfzuschlag an die Bestellung an, verarbeitet die Transaktion entsprechend und ordnet die Differenz, sofern die Exportzuordnung dies vorsieht, einer Belastungsanzeige oder Gutschrift zu.

## Beispiel:

* **Bestellung:**
  * Kopfzuschlag je Einheit: 4,00 USD
  * Menge: 1.500 Einheiten
  * Kopfzuschlag insgesamt: 6.000,00 USD
* **Eingangsrechnung:**
  * Kopfzuschlag je Einheit: 5,00 USD — 25 % über dem vereinbarten Zuschlag, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde abgelehnt.
  * Menge: 1.500 Einheiten
  * Kopfzuschlag insgesamt: 7.500,00 USD
* **Toleranzgrenzen:**
  * Toleranz für den Kopfzuschlag je Einheit: ±5 %

Der Zuschlag auf Kopfebene je Einheit (5,00 USD) überschreitet die zulässige Toleranz von 5 % und wurde nicht genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Berechneten Kopfzuschlag je Einheit ablehnen:** Die Beispielzuordnung akzeptiert den Zuschlag von 5,00 USD nicht, da die Abweichung die Toleranzgrenze überschreitet.
2. **Kopfzuschlag je Einheit anpassen:** Die Beispielzuordnung setzt den Zuschlag auf den ursprünglichen Bestellwert oder den genehmigten Wert:
   * Angepasster Kopfzuschlag je Einheit = 4,00 USD (laut Bestellung)
3. **Gesamten Kopfzuschlag neu berechnen:** Die Beispielzuordnung berechnet den gesamten Zuschlagsbetrag anhand des angepassten Zuschlags je Einheit neu:
   * **Korrigierter Kopfzuschlag insgesamt = Menge × Angepasster Kopfzuschlag je Einheit**
   * **Korrigierter Kopfzuschlag insgesamt = 1.500 Einheiten × 4,00 USD = 6.000,00 USD**
4. **Differenz zuordnen:** Da der ursprüngliche Rechnungsbetrag höher als der korrigierte Gesamtbetrag war, kann der zu viel berechnete Betrag einer Belastungsanzeige oder Gutschrift zugeordnet werden, wenn die Exportzuordnung dies vorsieht:
   * **Zu viel berechneter Betrag = Ursprünglicher Rechnungsbetrag - Korrigierter Kopfzuschlag insgesamt**
   * **Zu viel berechneter Betrag = 7.500,00 USD - 6.000,00 USD = 1.500,00 USD**
5. **Rechnung verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Zuschlagsgesamtbetrag von 6.000,00 USD und behandelt, sofern zugeordnet, den zu viel berechneten Betrag von 1.500,00 USD als Belastungsanzeige oder Gutschrift.
