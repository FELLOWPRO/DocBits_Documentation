# Fall 6: Menge innerhalb der Toleranz, Stückpreis unterhalb der Toleranz (abgelehnt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario

Die Menge liegt innerhalb der Toleranz, der Rechnungsstückpreis liegt jedoch unterhalb des zulässigen Bereichs, und die Preisabweichung wurde nicht genehmigt.

## Beispielhafte Aktion

Eine Zuordnung, die nach der Ablehnung den Bestellpreis verwendet, würde die Menge beibehalten und den Rechnungsstückpreis durch den Bestellstückpreis ersetzen. Ob die entstehende Differenz eine Anpassung, eine Belastungsanzeige, eine Gutschrift oder gar kein separates Dokument ergibt, hängt von der aktiven Zuordnung und den Genehmigungsentscheidungen ab. Zusätzliche Kopfzuschläge fallen nur an, wenn sie ausdrücklich konfiguriert sind.

## Beispiel

* **Bestellung (PO):**
  * Menge: 100 Einheiten
  * Stückpreis: $10.00 je Einheit
  * Gesamtbetrag: $1,000.00
* **Eingegangene Rechnung:**
  * Menge: 100 Einheiten — tatsächliche Mengenabweichung 0%, innerhalb der konfigurierten Toleranz von ±2%.
  * Stückpreis: $9.00 — tatsächliche Preisabweichung -10%, außerhalb der konfigurierten Toleranz von ±1%; abgelehnt.
  * Gesamtbetrag: $900.00
* **Konfigurierte Toleranzgrenzen:**
  * Menge: ±2%
  * Stückpreis: ±1%

Für diese beispielhafte Zuordnung gilt:

1. Der Rechnungsstückpreis von $9.00 wird abgelehnt, da die Preisabweichung außerhalb der Toleranz liegt und nicht genehmigt wurde.
2. Es wird der Bestellstückpreis von $10.00 verwendet.
3. Der Beispielgesamtbetrag wird neu berechnet: **100 Einheiten × $10.00 = $1,000.00**.
4. Die vorzeichenbehaftete Abweichung wird als Rechnungsgesamtbetrag minus neu berechnetem Gesamtbetrag ermittelt: **$900.00 - $1,000.00 = -$100.00**.
5. Anschließend greifen die konfigurierte Exportzuordnung und das Genehmigungsergebnis. Der Wert -$100.00 ist eine vorzeichenbehaftete Abweichung und keine unbedingte Anweisung, eine Gutschrift auszustellen. Betrag, Vorzeichen und Dokumenttyp einer Anpassung legt die Zuordnung fest.

Verstehen Sie dieses Beispiel nicht so, dass eine Gutschrift eine zu niedrige Berechnung automatisch rückgängig macht. Prüfen Sie die vorgesehene buchhalterische Behandlung in der aktiven Exportzuordnung, bevor Sie die Regel einsetzen.
