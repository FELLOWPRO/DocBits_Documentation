---
description: PEPPOL BIS 3.0 elektronische Dokumentenunterstützung in DocBits
---

# 🇪🇺 PEPPOL BIS 3.0

Verwenden Sie diese Seite, wenn Lieferanten Rechnungen als Peppol BIS Billing 3.0 senden, dem gängigen europäischen E-Rechnungsprofil. DocBits liest das UBL-XML und verwendet es für die Vorschau und die Rechnungsfelder.

{% hint style="info" %}
Das Lesen einer Peppol-Datei in DocBits verbindet Sie nicht mit dem Peppol-Netzwerk. Der Empfang von Dateien über einen Zugangspunkt ist eine separate Anbindung. Für Deutschland siehe auch [XRechnung](../xrechnung/). Peppol-Rechnungen, -Bestellungen, -Bestellantworten und -Lieferavise haben jeweils eigene Einträge.
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Europäische Union / International |
| **Dokumenttypen** | Rechnung, Gutschrift |
| **Format** | UBL 2.1 XML |
| **Standard** | Peppol BIS Billing 3.0 |

Peppol BIS Billing 3.0 ist das europäische E-Rechnungsprofil, das im gesamten Peppol-Netzwerk verwendet wird. Es basiert auf OASIS UBL 2.1 und setzt die europäische Norm EN 16931 für elektronische Rechnungen um. Peppol ermöglicht den grenzüberschreitenden Rechnungsaustausch zwischen Unternehmen sowie mit Behörden über zertifizierte Zugangspunkte.

Es gibt die folgenden Peppol-Einträge:

| Genaue Formatbezeichnung | Dokumenttyp |
| --- | --- |
| `PEPPOL BIS 3.0` | Rechnung |
| `PEPPOL ORDER 3.0` | Bestellung |
| `PEPPOL ORDER RESPONSE 3.0` | Bestellantwort (Auftragsbestätigung) |
| `PEPPOL DESPATCH ADVICE 3.0` | Lieferavis (Lieferschein) |

## So verarbeitet DocBits das Format

DocBits hat einen eigenen Formateintrag für diesen Standard (genaue Bezeichnung: `PEPPOL BIS 3.0`). Für Rechnungen stehen Klassifizierung, Transformation, Vorschau und Extraction Paths zur Verfügung. Die [Anleitung International](international.md) listet die genauen Konfigurationskomponenten auf. Sie können die Zuordnung unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc** prüfen oder überschreiben; die Einstellungen Ihrer Organisation haben Vorrang vor den Standardwerten.

## Grenzen

* Gutschriften: Die Regelliste enthält für dieses Format keinen eigenen Gutschrifteintrag. Eine Transformation kann eine Gutschrift über die Rechnungszuordnung klassifizieren. Testen Sie daher eine repräsentative Gutschrift, bevor Sie sich darauf verlassen.
* Peppol BIS 3.0 ist eines von mehreren UBL-basierten Profilen. Vergleichen Sie die Customization- und Profilkennungen in Ihrer Datei mit [OIOUBL 2.1](oioubl-2-1.md), [SI-UBL 2.0](si-ubl-2-0.md) und dem generischen Eintrag [UBL 2.1](ubl-2-1.md).

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="Peppol-BIS-3.0-Rechnungsvorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine Peppol-BIS-3.0-Rechnung</p></figcaption></figure>

## Verwandte Seiten

* [Unterstützte elektronische Dokumente](./)
* [Anleitung International](international.md)
* [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)
