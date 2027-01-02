# Fall 7: Menge innerhalb der Toleranz, Stückpreis außerhalb der Toleranz (positiv abgelehnt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Die Menge liegt innerhalb der Toleranz, der Stückpreis überschreitet jedoch den zulässigen Bereich (positive Toleranz) und ist nicht genehmigt.

## Aktion:

Die Beispielzuordnung lehnt den Rechnungsstückpreis ab, passt ihn an die Bestellung an und ordnet den zu viel berechneten Betrag, sofern die Exportzuordnung dies vorsieht, einer Belastungsanzeige oder Gutschrift zu.

## Beispiel:

* **Bestellung:**
  * Menge: 200 Einheiten
  * Stückpreis: 15,00 USD je Einheit
  * Gesamtbetrag: 3.000,00 USD
* **Eingangsrechnung:**
  * Menge: 198 Einheiten — 1 % unter der Bestellmenge, innerhalb der eingestellten Toleranz von ±2 %.
  * Stückpreis: 17,00 USD je Einheit — 13,33 % über dem vereinbarten Stückpreis, außerhalb der eingestellten Toleranz von ±1 %. Die Abweichung wurde abgelehnt.
  * Gesamtbetrag: 3.366,00 USD
* **Toleranzgrenzen:**
  * Mengentoleranz: ±2 %
  * Stückpreistoleranz: ±1 %

Da die Menge (198 Einheiten) innerhalb des zulässigen Toleranzbereichs liegt, der Stückpreis (17,00 USD) jedoch die zulässige Toleranz überschreitet und nicht genehmigt ist, führt die Beispielzuordnung Folgendes aus:

1. **Stückpreis der Rechnung ablehnen:** Die Beispielzuordnung akzeptiert den berechneten Stückpreis von 17,00 USD nicht.
2. **Stückpreis anpassen:** Die Beispielzuordnung passt den Stückpreis an den ursprünglichen Stückpreis der Bestellung an.
   * Angepasster Stückpreis = 15,00 USD (laut Bestellung)
3. **Korrigierten Gesamtbetrag berechnen:** Mit dem angepassten Stückpreis berechnet die Beispielzuordnung den Gesamtbetrag neu.
   * **Korrigierter Gesamtbetrag = Menge × Angepasster Stückpreis**
   * **Korrigierter Gesamtbetrag = 198 Einheiten × 15,00 USD je Einheit = 2.970,00 USD**
4. **Differenz zuordnen:** Wenn die Exportzuordnung dies vorsieht, kann der zu viel berechnete Betrag einer Belastungsanzeige oder Gutschrift zugeordnet werden.
   * **Zu viel berechneter Betrag = Ursprünglicher Rechnungsbetrag - Korrigierter Gesamtbetrag**
   * **Zu viel berechneter Betrag = 3.366,00 USD - 2.970,00 USD = 396,00 USD**
5. **Rechnung verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Gesamtbetrag von 2.970,00 USD und behandelt, sofern zugeordnet, den zu viel berechneten Betrag von 396,00 USD als Belastungsanzeige oder Gutschrift.
