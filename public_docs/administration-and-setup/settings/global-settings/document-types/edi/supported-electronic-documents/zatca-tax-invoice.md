---
description: Unterstützung für das elektronische Dokument ZATCA TAX INVOICE in DocBits
---

# 🇸🇦 ZATCA TAX INVOICE

{% hint style="info" %}
ZATCA ist die saudi-arabische Steuerbehörde (Zakat, Tax and Customs Authority). DocBits liest ZATCA-UBL-2.1-XML-Dateien, zeigt sie in der Vorschau an und ordnet ihre Felder zu. Es signiert Rechnungen nicht, führt keine Freigabe (Clearance) bei ZATCA durch und meldet sie nicht an ZATCA; diese Schritte bleiben beim System des Ausstellers. Zu den vier ZATCA-Bezeichnungen und zur Konfigurationsprüfung siehe die Länderanleitung: [Saudi-Arabien](saudi-arabia.md).
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Saudi-Arabien |
| **Dokumenttypen** | Standard-Steuerrechnung |
| **Format** | UBL 2.1 XML |
| **Standard** | ZATCA Standard Tax Invoice |

Die ZATCA Tax Invoice ist die standardmäßige B2B-Steuerrechnung (Business-to-Business) im saudi-arabischen E-Rechnungssystem. Sie erfordert die vollständige Identifikation von Käufer und Verkäufer (einschließlich der USt-Registrierungsnummern) sowie detaillierte Rechnungspositionen mit Umsatzsteuerberechnung. Der Aussteller muss sie über die ZATCA-Plattform freigeben (Clearance), bevor er sie an den Käufer weitergibt.

Vereinfachte Rechnungen an Verbraucher (Business-to-Consumer) verwenden stattdessen [ZATCA SIMPLIFIED](zatca-simplified.md).

## Unterstützungsstatus

| Komponente | Status |
| --- | --- |
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

## Verwandte Themen

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [Anleitung Saudi-Arabien](saudi-arabia.md)
* [Unterstützte elektronische Dokumente](./)
