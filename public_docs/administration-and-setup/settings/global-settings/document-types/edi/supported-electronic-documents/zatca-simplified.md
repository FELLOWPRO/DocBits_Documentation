---
description: Unterstützung des elektronischen Dokuments ZATCA SIMPLIFIED in DocBits
---

# 🇸🇦 ZATCA SIMPLIFIED

{% hint style="info" %}
ZATCA ist die saudi-arabische Steuerbehörde (Zakat, Tax and Customs Authority). DocBits liest ZATCA-UBL-2.1-XML-Dateien, zeigt sie in der Vorschau an und ordnet ihre Felder zu. Es signiert Rechnungen nicht, führt keine Freigabe (Clearance) bei ZATCA durch und meldet sie nicht an ZATCA; diese Schritte bleiben beim System des Ausstellers. Zu den vier ZATCA-Bezeichnungen und zur Konfigurationsprüfung siehe die Länderanleitung: [Saudi-Arabien](saudi-arabia.md).
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Saudi-Arabien |
| **Dokumenttypen** | Vereinfachte Steuerrechnung |
| **Format** | UBL 2.1 XML |
| **Standard** | ZATCA Simplified Tax Invoice |

Die ZATCA Simplified Tax Invoice (vereinfachte Steuerrechnung) wird für B2C-Transaktionen in Saudi-Arabien verwendet, bei denen der Gesamtbetrag (einschließlich MwSt.) 1.000 SAR nicht übersteigt. Im Gegensatz zu Standard-Steuerrechnungen ist keine Identifizierung des Käufers erforderlich, es muss jedoch ein QR-Code mit den TLV-kodierten Verkäuferdaten, dem MwSt.-Betrag und dem Zeitstempel enthalten sein. Vereinfachte Rechnungen werden nach der Ausstellung innerhalb von 24 Stunden an die ZATCA gemeldet; Standardrechnungen werden vor der Weitergabe freigegeben (siehe [ZATCA TAX INVOICE](zatca-tax-invoice.md)).

## Unterstützungsstatus

| Komponente | Status |
| --- | --- |
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="Vorschau einer ZATCA-Simplified-Rechnung in DocBits"><figcaption><p>Standard-Vorschau von DocBits für eine saudi-arabische ZATCA-Simplified-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [Anleitung Saudi-Arabien](saudi-arabia.md)
* [Unterstützte elektronische Dokumente](./)
