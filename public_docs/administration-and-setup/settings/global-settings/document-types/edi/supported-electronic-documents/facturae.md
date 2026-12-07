---
description: FACTURAE elektronische Dokumentenunterstützung in DocBits
---

# 🇪🇸 FACTURAE

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Prüfen Sie den Namespace und die Schemaversion. Das Extrahieren einer signierten XML-Datei prüft weder deren Signatur noch deren Annahme durch FACe. Länderübersicht: [Spanien](spain.md).
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Spanien |
| **Dokumenttypen** | Rechnung, Gutschrift, Berichtigungsrechnung |
| **Format** | XML |
| **Standard** | Facturae |

Facturae ist der spanische Standard für elektronische Rechnungen, der für Transaktionen zwischen Unternehmen und Behörden über das Portal FACe (Punto General de Entrada de Facturas Electrónicas) vorgeschrieben ist. DocBits unterstützt die Versionen 3.2, 3.2.1 und 3.2.2. Alle drei teilen sich eine Vorschau und dieselben Komponenten und sind deshalb auf dieser Seite beschrieben.

## Versionen

| Version | Was sie ist | Dokumenttypen |
| --- | --- | --- |
| Facturae 3.2 | Eine weit verbreitete Version des Standards. Sie definiert die XML-Struktur für Rechnungen, einschließlich der Identifikation von Verkäufer und Käufer, Rechnungspositionen, IVA-Steuerangaben und Anforderungen an die digitale Signatur. | Rechnung, Gutschrift, Korrekturrechnung |
| Facturae 3.2.1 | Ein Wartungsupdate mit Korrekturen am XML-Schema, verbesserten Validierungsregeln und zusätzlichen Steuerkategorien, die die spanischen Steuervorschriften verlangen. | Rechnung, Gutschrift, Korrekturrechnung |
| Facturae 3.2.2 | Aktualisierte Steuerbehandlung für die Kompatibilität mit SII (Suministro Inmediato de Información) und bessere Unterstützung für Korrekturrechnungen. | Rechnung, Gutschrift, Korrekturrechnung |

Prüfen Sie den Namespace und die Schemaversion Ihrer Datei, um zu erkennen, welche Version sie verwendet.

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp aus und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

| Komponente | Status |
| ---------- | ------ |
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

Dies sind die Schritte, die DocBits für dieses Format bereitstellt. Sie bestätigen weder eine digitale Signatur noch die Annahme durch eine Steuerbehörde oder ein Netzwerk. Testen Sie vor dem Produktivstart repräsentative Dateien Ihrer eigenen Handelspartner.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/spain-facturae-preview.png" alt="Vorschau einer Facturae-Rechnung in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine spanische Facturae-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Spanien](spain.md)
* [Unterstützte elektronische Dokumente](./)
