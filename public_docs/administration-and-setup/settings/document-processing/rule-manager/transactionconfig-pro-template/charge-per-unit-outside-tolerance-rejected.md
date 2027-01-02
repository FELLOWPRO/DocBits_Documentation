# Fall 15: Positionszuschlag – Zuschlag je Einheit außerhalb der Toleranz (abgelehnt)

{% hint style="info" %}
Dies ist ein anschauliches Beispiel für eine konfigurierte Zuordnung, kein Standardverhalten. Die tatsächlichen Ergebnisse hängen von Ihren aktiven Regeln, der Exportzuordnung und den Genehmigungsentscheidungen ab. Siehe die [Übersicht](README.md).
{% endhint %}

## Szenario

Der Zuschlag je Einheit einer Zuschlagszeile liegt außerhalb der Toleranz, und die Abweichung wurde nicht genehmigt. Dieser Fall betrifft einen Positionszuschlag, keinen Kopfzuschlag.

## Beispielhafte Aktion

Eine Zuordnung, die nach der Ablehnung den Bestellzuschlag verwendet, würde den Zuschlag je Einheit der Rechnung durch den Bestellwert ersetzen. Eine eventuelle separate Anpassung oder Belastungsanzeige bzw. Gutschrift hängt von der Exportzuordnung und den Genehmigungsentscheidungen ab.

## Beispiel

* **Bestellung (PO):**
  * Positionszuschlag je Einheit: 4,00 USD
  * Menge: 1.500 Einheiten
  * Positionszuschlag gesamt: 6.000,00 USD
* **Eingegangene Rechnung:**
  * Positionszuschlag je Einheit: 5,00 USD — 25 % über dem vereinbarten Zuschlag, außerhalb der konfigurierten Toleranz von ±5 %. Die Abweichung wurde abgelehnt.
  * Menge: 1.500 Einheiten
  * Positionszuschlag gesamt: 7.500,00 USD
* **Konfigurierte Toleranz:** Zuschlag je Einheit ±5 %.

Für diese beispielhafte Zuordnung gilt:

1. Der berechnete Zuschlag je Einheit von 5,00 USD wird abgelehnt, da die Abweichung von 25 % die Toleranz von ±5 % überschreitet und nicht genehmigt wurde.
2. Es wird der Bestellzuschlag je Einheit von 4,00 USD verwendet.
3. Der gesamte Positionszuschlag wird neu berechnet: **1.500 Einheiten × 4,00 USD = 6.000,00 USD**.
4. Der zu viel berechnete Zuschlag wird ermittelt: **7.500,00 USD - 6.000,00 USD = 1.500,00 USD**.
5. Die Differenz wird gemäß der konfigurierten Behandlung verarbeitet. Eine Gutschrift über 1.500,00 USD ist ein mögliches zugeordnetes Ergebnis, keine garantierte Systemaktion. Betrag, Vorzeichen, Dokumenttyp und Ausstellung hängen von den aktiven Regeln, der Exportzuordnung und den Genehmigungen ab.

Prüfen Sie die Zuordnung der Zuschlagszeile und die resultierenden Buchhaltungsbelege, bevor Sie dieses Szenario produktiv einsetzen.
