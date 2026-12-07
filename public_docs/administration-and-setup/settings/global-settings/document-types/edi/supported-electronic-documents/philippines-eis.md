---
description: Unterstützung für das elektronische Dokument PHILIPPINES EIS in DocBits
---

# 🇵🇭 PHILIPPINES EIS

Verwenden Sie diese Seite, wenn Sie Dokumente aus dem philippinischen elektronischen Rechnungssystem (EIS) erhalten. DocBits liest die XML-Nutzlast und verwendet sie für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Der Eintrag hat keine Versionsnummer. Prüfen Sie das Schema der Nutzlast und den Dokumenttyp, bevor Sie sich auf diesen generischen EIS-Eintrag verlassen. Das Lesen einer Datei übermittelt nichts an das BIR, und eine erfolgreich gelesene Datei ist kein Nachweis dafür, dass das BIR sie angenommen hat.
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Philippinen |
| **Dokumenttypen** | Rechnung, Offizieller Beleg (Official Receipt) |
| **Format** | XML |
| **Standard** | EIS (Electronic Invoicing System - BIR) |

Philippines EIS ist das elektronische Rechnungssystem (Electronic Invoicing System) der Steuerbehörde Bureau of Internal Revenue (BIR). Es digitalisiert die Rechnungs- und Quittungsstellung für philippinische Unternehmen und verlangt die elektronische Übermittlung von Verkaufsdaten an das System der BIR zur Überwachung der Steuerkonformität.

## So verarbeitet DocBits das Format

DocBits hat einen eigenen Formateintrag für diesen Standard (genaue Bezeichnung: `PHILIPPINES EIS`). Für Rechnungen stehen Klassifizierung, Transformation, Vorschau und Extraction Paths zur Verfügung. Die [Anleitung Philippinen](philippines.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren. Testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.
* Für diesen Eintrag ist nur der XML-Pfad dokumentiert. JSON-Nutzlasten sind nicht als unterstützt beschrieben.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/philippines-eis-preview.png" alt="Philippines EIS Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine Philippines-EIS-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Philippinen](philippines.md)
