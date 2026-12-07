---
description: Unterstützung des elektronischen Dokuments ZATCA REPORTING in DocBits
---

# 🇸🇦 ZATCA REPORTING

{% hint style="info" %}
ZATCA ist die saudi-arabische Steuerbehörde (Zakat, Tax and Customs Authority). DocBits liest ZATCA-UBL-2.1-XML-Dateien, zeigt sie in der Vorschau an und ordnet ihre Felder zu. Es signiert Rechnungen nicht, führt keine Freigabe (Clearance) bei ZATCA durch und meldet sie nicht an ZATCA; diese Schritte bleiben beim System des Ausstellers. Zu den vier ZATCA-Bezeichnungen und zur Konfigurationsprüfung siehe die Länderanleitung: [Saudi-Arabien](saudi-arabia.md).
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Saudi-Arabien |
| **Dokumenttypen** | Gemeldete Rechnung |
| **Format** | UBL 2.1 XML |
| **Standard** | ZATCA Reporting (Phase 2 Integration) |

ZATCA Reporting ist die Bezeichnung für Rechnungen, die im Prozess der Phase 2 (Integration) behandelt werden, in dem Rechnungen an die ZATCA-Plattform übermittelt werden. „Gemeldete Rechnung“ beschreibt den Verarbeitungsstatus einer Rechnung, nicht einen eigenen Rechnungstyp.

## Was sich von den anderen Varianten unterscheidet

* Vereinfachte Rechnungen (Business-to-Consumer, siehe [ZATCA SIMPLIFIED](zatca-simplified.md)) werden nach der Ausstellung innerhalb von 24 Stunden an die ZATCA gemeldet.
* Standardrechnungen (Business-to-Business, siehe [ZATCA TAX INVOICE](zatca-tax-invoice.md)) werden über die ZATCA-Plattform freigegeben (Clearance), bevor sie an den Käufer weitergegeben werden.

DocBits liest das XML einer gemeldeten Rechnung und extrahiert ihre Felder. Ob eine Rechnung tatsächlich freigegeben oder gemeldet wurde, prüft DocBits nicht.

## Unterstützungsstatus

| Komponente | Status |
| --- | --- |
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="Vorschau einer ZATCA-Reporting-Rechnung in DocBits"><figcaption><p>Standard-Vorschau von DocBits für eine saudi-arabische ZATCA-Reporting-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Anleitung Saudi-Arabien](saudi-arabia.md)
* [Unterstützte elektronische Dokumente](./)
