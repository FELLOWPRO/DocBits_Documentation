# Steuerzeilen

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Behandelt Abweichungen zwischen den Steuerbeträgen der Rechnung und der Bestellung.

## Aktion:

Die Beispielzuordnung passt die Steuerzeilen an die genehmigten Steuersätze und -beträge an. Prüfen Sie das Ergebnis anhand Ihrer geltenden steuerlichen Anforderungen.

## Beispiel:

* **Bestellung:**
  * Zwischensumme: 10.000,00 USD
  * Steuersatz: 8 %
  * Erwarteter Steuerbetrag: 800,00 USD
  * Gesamtbetrag einschließlich Steuern: 10.800,00 USD
* **Eingangsrechnung:**
  * Zwischensumme: 10.000,00 USD
  * Steuersatz: 10 % (Abweichung)
  * Berechneter Steuerbetrag: 1.000,00 USD
  * Gesamtbetrag einschließlich Steuern: 11.000,00 USD

Der Steuersatz der Rechnung (10 %) weicht vom erwarteten Steuersatz (8 %) ab und wurde nicht genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Berechneten Steuersatz ablehnen:** Die Beispielzuordnung akzeptiert den Steuersatz von 10 % nicht, da er nicht dem genehmigten Satz aus der Bestellung entspricht.
2. **Steuersatz anpassen:** Die Beispielzuordnung setzt den Steuersatz auf den genehmigten Wert aus der Bestellung.
   * Angepasster Steuersatz = 8 % (laut Bestellung)
3. **Steuerbetrag neu berechnen:** Die Beispielzuordnung berechnet den Steuerbetrag anhand des angepassten Steuersatzes neu:
   * **Korrigierter Steuerbetrag = Zwischensumme × Angepasster Steuersatz**
   * **Korrigierter Steuerbetrag = 10.000,00 USD × 8 % = 800,00 USD**
4. **Gesamtbetrag neu berechnen:** Die Beispielzuordnung berechnet den Gesamtbetrag einschließlich Steuer neu:
   * **Korrigierter Gesamtbetrag einschließlich Steuern = Zwischensumme + Korrigierter Steuerbetrag**
   * **Korrigierter Gesamtbetrag einschließlich Steuern = 10.000,00 USD + 800,00 USD = 10.800,00 USD**
5. **Differenz zuordnen:** Wenn die Exportzuordnung dies vorsieht, kann die zu viel berechnete Steuer einer Gutschrift oder Belastungsanzeige zugeordnet werden:
   * **Zu viel berechnete Steuer = Ursprünglicher Steuerbetrag der Rechnung - Korrigierter Steuerbetrag**
   * **Zu viel berechnete Steuer = 1.000,00 USD - 800,00 USD = 200,00 USD**
6. **Rechnung verarbeiten:** Die Beispielzuordnung verarbeitet die Rechnung mit dem korrigierten Steuerbetrag von 800,00 USD und dem Gesamtbetrag von 10.800,00 USD und behandelt, sofern zugeordnet, die Steuerdifferenz von 200,00 USD als Gutschrift oder Belastungsanzeige.
