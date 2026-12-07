---
description: MYINVOIS elektronische Dokumentenunterstützung in DocBits
---

# 🇲🇾 MYINVOIS

Verwenden Sie diese Seite, wenn malaysische Lieferanten MyInvois-Dokumente als UBL-2.1-XML senden. DocBits liest das XML und füllt daraus die Rechnungsfelder.

{% hint style="info" %}
DocBits liest den XML-Pfad dieses Formats. Die nationale Plattform akzeptiert auch JSON, das bedeutet jedoch nicht, dass in dieser DocBits-Zuordnung ein JSON-Import verfügbar ist. Das Lesen einer Datei übermittelt nichts an die LHDN, und eine erfolgreich gelesene Datei ist kein Nachweis dafür, dass die LHDN sie angenommen hat.
{% endhint %}

| Eigenschaft          | Wert                                                              |
| -------------------- | ----------------------------------------------------------------- |
| **Land / Region**    | Malaysia                                                          |
| **Dokumenttypen**    | Rechnung, Gutschrift, Belastungsanzeige, Selbstfakturierte Rechnung |
| **Format**           | UBL 2.1 XML                                                |
| **Standard**         | MyInvois (LHDN - Lembaga Hasil Dalam Negeri)                      |

MyInvois ist das malaysische E-Rechnungssystem der Steuerbehörde Inland Revenue Board (LHDN). Rechnungen müssen zur Validierung im MyInvois-Portal eingereicht werden und erhalten dort eine eindeutige Kennung. Das System verwendet UBL 2.1; die aktuellen Einführungstermine für Ihre Unternehmensgröße finden Sie in den Ankündigungen der LHDN.

## So verarbeitet DocBits das Format

DocBits hat einen eigenen Formateintrag für diesen Standard (genaue Bezeichnung: `MYINVOIS`). Rechnungen und Gutschriften haben jeweils einen eigenen Regeleintrag mit Klassifizierung, Transformation, Vorschau und Extraction Paths. Die [Anleitung Malaysia](malaysia.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="MyInvois-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine malaysische MyInvois-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Malaysia](malaysia.md)
