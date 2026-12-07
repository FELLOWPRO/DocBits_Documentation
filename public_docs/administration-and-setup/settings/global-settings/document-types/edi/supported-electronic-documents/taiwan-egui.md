---
description: Unterstützung für das elektronische Dokument TAIWAN EGUI in DocBits
---

# 🇹🇼 TAIWAN EGUI

Verwenden Sie diese Seite, wenn Sie taiwanische Government Uniform Invoices (eGUI) als XML erhalten. DocBits liest das XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Der Eintrag deckt eGUI als eine Familie ohne Versionsnummer ab. Prüfen Sie das tatsächliche XML-Schema Ihrer Datei und testen Sie repräsentative elektronische Rechnungen.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Taiwan |
| **Dokumenttypen** | Rechnung (Uniform Invoice), Gutschrift |
| **Format** | XML |
| **Standard** | eGUI (Electronic Government Uniform Invoice) |

Taiwan eGUI ist das elektronische Government-Uniform-Invoice-System des Finanzministeriums. Es ist ein verpflichtender E-Rechnungsstandard für alle Geschäftsvorgänge in Taiwan. Die Rechnungen werden auf der staatlichen Plattform gespeichert und anhand eines eindeutigen Rechnungsnummernformats identifiziert.

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `TAIWAN EGUI`). Für Rechnungen sind Klassifizierung, Transformation, Vorschau und Extraktionspfade vorhanden. Die [Anleitung Taiwan](taiwan.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren; testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="Taiwan eGUI Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine Taiwan-eGUI-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Taiwan](taiwan.md)
