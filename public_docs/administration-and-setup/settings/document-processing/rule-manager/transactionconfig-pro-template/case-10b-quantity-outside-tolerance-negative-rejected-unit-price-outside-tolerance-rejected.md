# Fall 10b: Menge unterhalb der Toleranz abgelehnt, Stückpreisabweichung abgelehnt

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Sowohl die Menge als auch der Stückpreis liegen außerhalb der Toleranz. Keiner der Werte wurde genehmigt.

## Aktion:

Die Beispielzuordnung lehnt die Rechnungsdaten ab, passt die Werte an die Bestellung an und ordnet die Differenz, sofern die Exportzuordnung das vorsieht, einer Belastungsanzeige oder Gutschrift zu.

## Beispiel:

* **Bestellung:**
  * Menge: 150 Einheiten
  * Stückpreis: 30,00 USD je Einheit
  * Gesamtbetrag: 4.500,00 USD
* **Eingangsrechnung:**
  * Menge: 140 Einheiten — 6,67 % unter der Bestellmenge, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde abgelehnt.
  * Stückpreis: 33,00 USD je Einheit — 10 % über dem vereinbarten Stückpreis, außerhalb der eingestellten Toleranz von ±2 %. Die Abweichung wurde abgelehnt.
  * Gesamtbetrag: 4.620,00 USD
* **Toleranzgrenzen:**
  * Mengentoleranz: ±5 %
  * Stückpreistoleranz: ±2 %

Sowohl die Menge (140 Einheiten) als auch der Stückpreis (33,00 USD) liegen außerhalb der zulässigen Toleranzgrenzen. Keiner der Werte wurde genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Rechnungsdaten ablehnen:** Die Beispielzuordnung akzeptiert weder die berechnete Menge noch den Stückpreis, da beide von den Toleranzgrenzen abweichen.
2. **Menge anpassen:** Die Beispielzuordnung setzt die Menge auf die ursprünglich bestellte Menge.
   * Angepasste Menge = 150 Einheiten (laut Bestellung)
3. **Stückpreis anpassen:** Die Beispielzuordnung setzt den Stückpreis auf den ursprünglichen Wert aus der Bestellung.
   * Angepasster Stückpreis = 30,00 USD je Einheit (laut Bestellung)
4. **Gesamtbetrag neu berechnen:** Die Beispielzuordnung berechnet den Gesamtbetrag anhand der angepassten Menge und des angepassten Stückpreis neu:
   * **Korrigierter Gesamtbetrag = Angepasste Menge × Angepasster Stückpreis**
   * **Korrigierter Gesamtbetrag = 150 Einheiten × 30,00 USD je Einheit = 4.500,00 USD**
5. **Differenz zuordnen:** Da der ursprüngliche Rechnungsbetrag höher als der korrigierte Gesamtbetrag war, kann der zu viel berechnete Betrag einer Belastungsanzeige oder Gutschrift zugeordnet werden, wenn die Exportzuordnung das vorsieht.
   * **Zu viel berechneter Betrag = Ursprünglicher Rechnungsbetrag - Korrigierter Gesamtbetrag**
   * **Zu viel berechneter Betrag = 4.620,00 USD - 4.500,00 USD = 120,00 USD**
6. **Rechnung verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Gesamtbetrag von 4.500,00 USD und behandelt, sofern zugeordnet, den Mehrbetrag von 120,00 USD als Belastungsanzeige oder Gutschrift.
