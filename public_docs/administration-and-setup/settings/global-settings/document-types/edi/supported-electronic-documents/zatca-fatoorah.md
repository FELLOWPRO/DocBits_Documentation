---
description: Unterstützung des elektronischen Dokuments ZATCA FATOORAH in DocBits
---

# 🇸🇦 ZATCA FATOORAH

{% hint style="info" %}
ZATCA ist die saudi-arabische Steuerbehörde (Zakat, Tax and Customs Authority). DocBits liest ZATCA-UBL-2.1-XML-Dateien, zeigt sie in der Vorschau an und ordnet ihre Felder zu. Es signiert Rechnungen nicht, führt keine Freigabe (Clearance) bei ZATCA durch und meldet sie nicht an ZATCA; diese Schritte bleiben beim System des Ausstellers. Zu den vier ZATCA-Bezeichnungen und zur Konfigurationsprüfung siehe die Länderanleitung: [Saudi-Arabien](saudi-arabia.md).
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Saudi-Arabien |
| **Dokumenttypen** | Rechnung (Fatoorah) |
| **Format** | UBL 2.1 XML |
| **Standard** | ZATCA FATOORAH (Zakat, Tax and Customs Authority) |

„Fatoorah“ ist der Name der E-Rechnungsplattform und des E-Rechnungsprogramms der ZATCA in Saudi-Arabien, kein eigener Rechnungstyp. Phase 1 (Erzeugung von E-Rechnungen) wurde im Dezember 2022 verpflichtend; Phase 2 (Integration) erfordert die Echtzeit-Meldung an die ZATCA-Plattform.

## Wann Sie diesen Eintrag verwenden

Verwenden Sie `ZATCA FATOORAH` für UBL-2.1-Rechnungen saudi-arabischer Lieferanten, die DocBits unter dieser Bezeichnung erkennt. Welche Art von Rechnung eine Datei ist, hängt von der Variante ab: Verwenden Sie [ZATCA TAX INVOICE](zatca-tax-invoice.md) für Standardrechnungen (Business-to-Business), [ZATCA SIMPLIFIED](zatca-simplified.md) für vereinfachte Rechnungen (Business-to-Consumer) und [ZATCA REPORTING](zatca-reporting.md) für die Variante der gemeldeten Rechnung. Wenn Sie unsicher sind, welche Bezeichnung für Ihre Dateien gilt, testen Sie eine repräsentative Datei und prüfen Sie das Ergebnis unter Einstellungen → Dokumentenverarbeitung → Dokumenttypen → E-Doc.

## Unterstützungsstatus

| Komponente | Status |
| --- | --- |
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

## Verwandte Themen

* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Anleitung Saudi-Arabien](saudi-arabia.md)
* [Unterstützte elektronische Dokumente](./)
