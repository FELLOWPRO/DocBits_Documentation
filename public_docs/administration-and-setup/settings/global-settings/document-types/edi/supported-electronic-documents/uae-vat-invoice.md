---
description: Unterstützung für das elektronische Dokument UAE VAT INVOICE in DocBits
---

# 🇦🇪 UAE VAT INVOICE

Verwenden Sie diese Seite, wenn Lieferanten aus den Vereinigten Arabischen Emiraten strukturierte Mehrwertsteuerrechnungen senden. DocBits liest das XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Eine Zuordnung für Mehrwertsteuerrechnungen bedeutet nicht, dass jede Peppol- oder PINT-Veröffentlichung der VAE unterstützt wird. Bestätigen Sie den Dateninhalt mit Ihrem Lieferanten; Zustellintegrationen sind separat.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Vereinigte Arabische Emirate |
| **Dokumenttypen** | Steuerrechnung, Vereinfachte Steuerrechnung |
| **Format** | XML |
| **Standard** | FTA VAT Invoice (Federal Tax Authority) |

UAE VAT Invoice ist das Rechnungsformat, das sich an den Anforderungen der Federal Tax Authority (FTA) orientiert. DocBits verarbeitet strukturierte Umsatzsteuerrechnungen, die den FTA-Umsatzsteuervorschriften entsprechen, einschließlich der Identifikation über die TRN (Tax Registration Number) und der Umsatzsteuerberechnung (zum Beispiel zum Regelsatz von 5 %).

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `UAE VAT INVOICE`). Für Rechnungen sind Klassifizierung, Transformation, Vorschau und Extraktionspfade vorhanden. Die [Anleitung Vereinigte Arabische Emirate](united-arab-emirates.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren; testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.
* Für diesen Eintrag ist nur der XML-Weg dokumentiert. JSON-Dateninhalte werden nicht als unterstützt beschrieben.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="UAE VAT Invoice Vorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine UAE VAT Invoice</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Vereinigte Arabische Emirate](united-arab-emirates.md)
