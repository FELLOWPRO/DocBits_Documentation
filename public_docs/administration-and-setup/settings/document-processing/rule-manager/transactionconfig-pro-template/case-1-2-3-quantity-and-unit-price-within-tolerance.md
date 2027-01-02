# Fall 1, 2, 3: Menge und Stückpreis innerhalb der Toleranz

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Sowohl die Rechnungsmenge als auch der Stückpreis liegen im Vergleich zur Bestellung innerhalb der zulässigen Toleranz.

## Aktion:

Die Beispielzuordnung akzeptiert die Rechnungswerte und berechnet den Gesamtbetrag anhand der angegebenen Menge und des Stückpreises.

## Beispiel:

**Bestellung:**

Menge: 100 Einheiten

Stückpreis: 10,00 USD je Einheit

Gesamtbetrag: 1.000,00 USD

**Eingangsrechnung:**

Menge: 101 Einheiten — 1 % über der Bestellmenge, innerhalb der eingestellten Toleranz von ±2 %.

Stückpreis: 10,05 USD je Einheit — 0,5 % über dem vereinbarten Stückpreis, innerhalb der eingestellten Toleranz von ±1 %.

Gesamtbetrag: 1.015,05 USD

**Toleranzgrenzen:**

Mengentoleranz: ±2 %

Stückpreistoleranz: ±1 %


Die Menge (101 Einheiten) und der Stückpreis (10,05 USD) liegen im Vergleich zur Bestellung innerhalb der zulässigen Toleranz. Die Beispielzuordnung führt folgende Schritte aus:


1. **Rechnungswerte übernehmen:** Menge und Stückpreis der Rechnung werden als gültig akzeptiert, da sie innerhalb der festgelegten Toleranzgrenzen liegen.

2. **Gesamtbetrag berechnen:** Der Gesamtbetrag wird anhand der akzeptierten Werte berechnet:

* Gesamtbetrag = Menge × Stückpreis

* Gesamtbetrag = 101 Einheiten × 10,05 USD je Einheit = 1.015,05 USD

3. **Rechnung verarbeiten:** Die Rechnung wird mit dem Gesamtbetrag von 1.015,05 USD verarbeitet. Die Finanzdaten werden entsprechend aktualisiert.
