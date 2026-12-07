---
description: Unterstützung für das elektronische Dokument THAILAND E-TAX INVOICE in DocBits
---

# 🇹🇭 THAILAND E-TAX INVOICE

Verwenden Sie diese Seite, wenn thailändische Lieferanten e-Tax-Rechnungen senden. DocBits liest das strukturierte XML, das auch in eine PDF/A-3-Datei eingebettet sein kann, und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
DocBits liest die XML-Daten. Die Prüfung der digitalen Signatur und die Übermittlung an das Revenue Department gehören nicht zum Einlesen der Datei und müssen separat geprüft werden. Bewahren Sie das ursprüngliche XML oder das PDF mit seinem eingebetteten XML auf.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Thailand |
| **Dokumenttypen** | Steuerrechnung, Quittung |
| **Format** | XML (in PDF/A-3 eingebettet) |
| **Standard** | e-Tax Invoice & e-Receipt (Revenue Department) |

Thailand e-Tax Invoice ist der Standard für elektronische Steuerrechnungen und Quittungen, der vom Revenue Department reguliert wird. Er verwendet ein Hybridformat ähnlich ZUGFeRD, bei dem strukturierte XML-Daten in ein PDF/A-3-Dokument eingebettet werden. Das System erfordert eine digitale Signatur mit einem Zertifikat einer thailändischen Zertifizierungsstelle (CA).

## So verarbeitet DocBits das Format

DocBits hat für diesen Standard einen eigenen Formateintrag (genaue Bezeichnung: `THAILAND E-TAX INVOICE`). Für Rechnungen sind Klassifizierung, Transformation, Vorschau und Extraktionspfade vorhanden. Die [Anleitung Thailand](thailand.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren; testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="Thailand e-Tax Invoice Vorschau in DocBits"><figcaption><p>Standard-Vorschau in DocBits für eine Thailand e-Tax Invoice</p></figcaption></figure>

## Verwandte Themen

* [Unterstützte elektronische Dokumente](./)
* [Anleitung Thailand](thailand.md)
