---
description: MEXICO CFDI 4.0 elektronische Dokumentenunterstützung in DocBits
---

# 🇲🇽 MEXICO CFDI 4.0

Verwenden Sie diese Seite für mexikanische CFDI-Dateien der Version 4.0, der aktuellen Version des Standards. Ältere Dateien verwenden [CFDI 3.3](mexico-cfdi-3-3.md).

{% hint style="info" %}
Prüfen Sie den Namespace, die Version und das Attribut `TipoDeComprobante` der Datei, um zu erkennen, welchen Dokumenttyp und welche Version Sie vorliegen haben. Eine Gutschrift wird nicht allein an einem negativen Betrag erkannt. Das Lesen einer Datei übermittelt nichts an das SAT, und eine erfolgreich gelesene Datei ist kein Nachweis dafür, dass das SAT sie angenommen hat.
{% endhint %}

| Eigenschaft          | Wert                                               |
| -------------------- | -------------------------------------------------- |
| **Land / Region**    | Mexiko                                             |
| **Dokumenttypen**    | Rechnung, Gutschrift, Zahlungsbeleg                |
| **Format**           | XML                                                |
| **Standard**         | CFDI 4.0 (Comprobante Fiscal Digital por Internet) |

CFDI 4.0 ist die aktuelle Version des mexikanischen Standards für digitale Steuerbelege. Im Vergleich zu [CFDI 3.3](mexico-cfdi-3-3.md) verlangt sie den Namen und das Steuerregime (régimen fiscal) des Empfängers, ergänzt das Exportfeld und enthält das aktualisierte digitale Siegel sowie die SAT-Zertifikatskette.

## So verarbeitet DocBits das Format

DocBits hat einen eigenen Formateintrag für diesen Standard (genaue Bezeichnung: `MEXICO CFDI 4.0`). Für Rechnungen stehen Klassifizierung, Transformation, Vorschau und Extraction Paths zur Verfügung. Die [Anleitung Mexiko](mexico.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren. Testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-4-0-preview.png" alt="Mexico-CFDI-4.0-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine mexikanische CFDI-4.0-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Mexiko](mexico.md)
