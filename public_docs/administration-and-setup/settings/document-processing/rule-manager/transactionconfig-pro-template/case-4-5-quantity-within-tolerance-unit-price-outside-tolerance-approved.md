# Fall 4, 5: Menge innerhalb der Toleranz, Stückpreis außerhalb der Toleranz (genehmigt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario:

Die Rechnungsmenge liegt innerhalb der Toleranz, der Stückpreis dagegen außerhalb des zulässigen Bereichs. Die zuständigen Stellen haben diese Stückpreisabweichung jedoch geprüft und genehmigt.

## Aktion:

Die Beispielzuordnung passt den Stückpreis an die Bestellung an und berücksichtigt die Differenz gegebenenfalls über Positionszuschläge.

## Beispiel:

**Bestellung:**

Menge: 100 Einheiten

Stückpreis: 10,00 USD je Einheit

Gesamtbetrag: 1.000,00 USD

**Eingangsrechnung:**

Menge: 100 Einheiten (innerhalb der Toleranz)

Stückpreis: 11,00 USD je Einheit (außerhalb der Toleranz von ±5 %)

Gesamtbetrag: 1.100,00 USD

**Toleranzgrenzen:**

Mengentoleranz: ±2 %

Stückpreistoleranz: ±5 % (zulässiger Bereich: 9,50 USD bis 10,50 USD)

**Genehmigung:**

* Der Stückpreis von 11,00 USD liegt außerhalb der Toleranz. Die zuständige Abteilung hat ihn manuell genehmigt.

Die Menge liegt innerhalb der Toleranz. Der Stückpreis liegt außerhalb der Toleranz, wurde jedoch genehmigt. Die Beispielzuordnung führt folgende Schritte aus:

1. **Stückpreis anpassen**: Die Beispielzuordnung setzt den Stückpreis auf den vereinbarten Bestellpreis zurück, da die Abweichung genehmigt wurde:

* **Angepasster Stückpreis = 10,00 USD je Einheit**

* **Angepasster Gesamtbetrag = 100 Einheiten × 10,00 USD je Einheit = 1.000,00 USD**

2. **Differenz als Positionszuschlag erfassen**: Der genehmigte Stückpreis von 11,00 USD liegt über dem Bestellstückpreis von 10,00 USD. Die Beispielzuordnung berücksichtigt diese Differenz daher als Positionszuschlag:

* **Positionszuschlag = (Genehmigter Stückpreis der Rechnung - Stückpreis der Bestellung) × Menge**

* **Positionszuschlag = (11,00 USD - 10,00 USD) × 100 Einheiten = 100,00 USD**

3. **Rechnung verarbeiten**: Die Beispielzuordnung verarbeitet die Rechnung mit folgenden Beträgen:

* **Grundbetrag:** 1.000,00 USD

* **Positionszuschlag:** 100,00 USD

* **Verarbeiteter Gesamtbetrag:** 1.100,00 USD
