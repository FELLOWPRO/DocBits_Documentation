---
description: Unterstützung für das elektronische Dokument SI-UBL 2.0 in DocBits
---

# 🇳🇱 SI-UBL 2.0

Verwenden Sie diese Seite, wenn niederländische Lieferanten SI-UBL-2.0-Rechnungen senden. DocBits liest das UBL-XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Eine UBL-Datei ist nicht automatisch SI-UBL 2.0. DocBits erkennt den niederländischen Standard an seiner Customization-Kennung. Prüfen Sie daher diese Kennung in der Datei und die passende nationale Zuordnung.
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Niederlande |
| **Dokumenttypen** | Rechnung, Gutschrift |
| **Format** | UBL 2.1 XML |
| **Standard** | SI-UBL 2.0 (Standaard Invoice - UBL) |

SI-UBL 2.0 ist der niederländische E-Rechnungsstandard auf Basis von OASIS UBL 2.1. Er wird von NLCIUS (Netherlands Core Invoice Usage Specification) gepflegt und ist an EN 16931 angelehnt. SI-UBL wird im niederländischen B2G- und B2B-Geschäftsverkehr breit eingesetzt, insbesondere über das Peppol-Netzwerk.

## So verarbeitet DocBits das Format

DocBits hat einen eigenen Formateintrag für diesen Standard (genaue Bezeichnung: `SI-UBL 2.0`). Für Rechnungen stehen Klassifizierung, Transformation, Vorschau und Extraction Paths zur Verfügung. Die [Anleitung Niederlande](netherlands.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren. Testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="SI-UBL 2.0 Rechnungsvorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine niederländische SI-UBL-2.0-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Niederlande](netherlands.md)
