---
description: KSEF elektronische Dokumentenunterstützung in DocBits (generisch, FA2 und FA3)
---

# 🇵🇱 KSEF

Verwenden Sie diese Seite, wenn polnische Lieferanten Rechnungen als KSeF-XML senden. DocBits liest das XML und verwendet es für die Vorschau und die Rechnungsfelder. Diese Seite behandelt den generischen KSeF-Eintrag und die Schemaversionen FA(2) und FA(3).

{% hint style="info" %}
FA(2) und FA(3) verwenden unterschiedliche Strukturen. Prüfen Sie daher, welches Schema Ihre Datei verwendet, und testen Sie den passenden Eintrag. Das Lesen einer Datei übermittelt keine Rechnung an KSeF, und eine erfolgreich gelesene Datei ist kein Nachweis dafür, dass KSeF sie angenommen hat.
{% endhint %}

| Eigenschaft          | Wert                                     |
| -------------------- | ---------------------------------------- |
| **Land / Region**    | Polen                                    |
| **Dokumenttypen**    | Rechnung, Gutschrift, Korrekturrechnung  |
| **Format**           | XML                                      |
| **Standard**         | KSeF (Krajowy System e-Faktur)           |

KSeF ist das polnische nationale E-Rechnungssystem des Finanzministeriums, das von umsatzsteuerlich registrierten Unternehmen in Polen genutzt wird.

## Einträge und Versionen

| Genaue Formatbezeichnung | Schema | Dokumenttypen |
| --- | --- | --- |
| `KSEF` | Generischer Eintrag | Rechnung, Gutschrift, Korrekturrechnung |
| `KSEF FA2` | FA(2), die zweite Schemaversion. Definiert die XML-Struktur für strukturierte Rechnungen (faktury): Daten von Verkäufer und Käufer, Rechnungspositionen, Umsatzsteuersätze und Zahlungsbedingungen. | Rechnung, Korrekturrechnung |
| `KSEF FA3` | FA(3), die neueste Schemaversion. Ergänzt weitere Dokumenttypen, verbessert den Umgang mit Korrekturrechnungen und enthält aktualisierte Validierungsregeln, die auf die polnischen Umsatzsteuervorschriften abgestimmt sind. | Rechnung, Korrekturrechnung |

## So verarbeitet DocBits das Format

Jeder Eintrag in der Tabelle hat für Rechnungen eine eigene Regel mit Klassifizierung, Transformation, Vorschau und Extraction Paths. Die [Anleitung Polen](poland.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Testen Sie repräsentative Korrekturrechnungen für das Schema, das Sie erhalten (FA(2) oder FA(3)).

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="Vorschau einer KSeF-FA(3)-Rechnung in DocBits"><figcaption><p>Standard-DocBits-Vorschau einer polnischen KSeF-FA(3)-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Polen](poland.md)
