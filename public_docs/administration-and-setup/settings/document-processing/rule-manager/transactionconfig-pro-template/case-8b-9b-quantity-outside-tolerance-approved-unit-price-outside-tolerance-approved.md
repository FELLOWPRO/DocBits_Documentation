# Fall 8b, 9b: Menge außerhalb der Toleranz (genehmigt), Stückpreis außerhalb der Toleranz (genehmigt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Sowohl die Menge als auch der Stückpreis liegen außerhalb der Toleranz, wurden jedoch genehmigt.

## Aktion:

Die Beispielzuordnung verarbeitet die Transaktion anhand der Rechnungswerte für Menge und Stückpreis und berücksichtigt gegebenenfalls erforderliche Anpassungen oder Positionszuschläge.

## Beispiel:

* **Bestellung:**
  * Menge: 200 Einheiten
  * Stückpreis: 25,00 USD je Einheit
  * Gesamtbetrag: 5.000,00 USD
* **Eingangsrechnung:**
  * Menge: 220 Einheiten — 10 % über der Bestellmenge, außerhalb der eingestellten Toleranz von ±5 %. Die Abweichung wurde genehmigt.
  * Stückpreis: 27,00 USD je Einheit — 8 % über dem vereinbarten Stückpreis, außerhalb der eingestellten Toleranz von ±2 %. Die Abweichung wurde genehmigt.
  * Gesamtbetrag: 5.940,00 USD
* **Toleranzgrenzen:**
  * Mengentoleranz: ±5 %
  * Stückpreistoleranz: ±2 %

Sowohl die Menge (220 Einheiten) als auch der Stückpreis (27,00 USD) liegen außerhalb der zulässigen Toleranzgrenzen, wurden jedoch genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Genehmigte Menge übernehmen:** Die Beispielzuordnung akzeptiert die berechnete Menge von 220 Einheiten, da sie trotz Überschreitung des Toleranzbereichs genehmigt wurde.
2. **Genehmigten Stückpreis übernehmen:** Die Beispielzuordnung akzeptiert den berechneten Stückpreis von 27,00 USD je Einheit, da er trotz Überschreitung des Toleranzbereichs genehmigt wurde.
3. **Gesamtbetrag berechnen:** Die Beispielzuordnung berechnet den Gesamtbetrag anhand der genehmigten Rechnungswerte:
   * **Gesamtbetrag = Menge × Stückpreis**
   * **Gesamtbetrag = 220 Einheiten × 27,00 USD je Einheit = 5.940,00 USD**
4. **Beträge anpassen oder Positionszuschläge erfassen:** Je nach den Organisationsrichtlinien zum Umgang mit genehmigten Abweichungen kann die Beispielzuordnung zusätzliche Positionszuschläge oder Anpassungen berücksichtigen.
5. **Rechnung verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit den genehmigten Werten für Menge und Stückpreis und schließt die Transaktion mit dem Gesamtbetrag von 5.940,00 USD ab.
