---
description: Unterstützung für das elektronische Dokument TEAPPSXML in DocBits
---

# 🇫🇮 TEAPPSXML

Verwenden Sie diese Seite, wenn finnische Lieferanten Rechnungen als TEAPPSXML senden. DocBits liest das XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Der TEAPPSXML-Eintrag nennt keine Veröffentlichungsversion. Prüfen Sie die Version der Quelldatei, bevor Sie sich auf die Zuordnung verlassen.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Finnland |
| **Dokumenttypen** | Rechnung, Gutschrift |
| **Format** | XML |
| **Standard** | TEAPPSXML |

TEAPPSXML ist ein finnisches XML-Rechnungsformat. Es wird neben den Finvoice-Versionen 1.3, 2.0, 2.01 und 3.0 geführt, die eigene Einträge haben; siehe die Anleitung Finnland.

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `TEAPPSXML`). Für Rechnungen sind Klassifizierung, Transformation, Vorschau und Extraktionspfade vorhanden. Die [Anleitung Finnland](finland.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren; testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="TEAPPSXML Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine finnische TEAPPSXML-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Finnland](finland.md)
