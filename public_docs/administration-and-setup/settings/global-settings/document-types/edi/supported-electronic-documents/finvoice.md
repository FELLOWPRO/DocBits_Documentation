---
description: Finvoice (1.3, 2.0, 2.01 und 3.0) – Unterstützung für das elektronische Dokument in DocBits
---

# 🇫🇮 FINVOICE

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Prüfen Sie die Version der Quelle, bevor Sie eine Zuordnung wählen. Die Bezeichnung TEAPPSXML nennt keine Version. Länderübersicht: [Finnland](finland.md).
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Finnland |
| **Dokumenttypen** | Rechnung, Gutschrift (siehe Versionen) |
| **Format** | XML (SOAP-Umschlag bis Version 2.01) |
| **Standard** | Finvoice 1.3, 2.0, 2.01, 3.0 |

Finvoice ist der finnische E-Rechnungsstandard, der von Finance Finland gepflegt wird. Er definiert ein strukturiertes XML-Format für die Rechnungsstellung zwischen finnischen Banken und ihren Firmenkunden. DocBits unterstützt vier Versionen. Sie teilen sich eine Vorschau und dieselben Komponenten und sind deshalb auf dieser Seite beschrieben.

## Versionen

| Version | Was sie ist | Dokumenttypen | Format |
| --- | --- | --- | --- |
| Finvoice 1.3 | Eine frühere Version. Sie verwendet einen SOAP-Nachrichtenumschlag. | Rechnung | XML (SOAP-Umschlag) |
| Finvoice 2.0 | Verbesserte Unterstützung für Zahlungsbedingungen, Lieferangaben und die EU-Umsatzsteuermeldung. Sie behält das SOAP-basierte Transportmodell der finnischen Banknetzwerke bei. | Rechnung, Gutschrift | XML (SOAP-Umschlag) |
| Finvoice 2.01 | Eine Wartungsversion, die Schemafehler in 2.0 korrigierte und Anlagenverweise sowie vom Käufer initiierte Rechnungsszenarien ergänzte. | Rechnung, Gutschrift | XML (SOAP-Umschlag) |
| Finvoice 3.0 | Führt die Angleichung an die europäische Norm EN 16931 ein und bleibt zugleich abwärtskompatibel zur finnischen Bankeninfrastruktur. Sie unterstützt Rechnungen im Inland und grenzüberschreitend. | Rechnung, Gutschrift | XML |

Prüfen Sie die in Ihrer Datei angegebene Version, bevor Sie eine Zuordnung wählen.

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

<figure><img src="../../../../../../.gitbook/assets/finland-finvoice-preview.png" alt="Vorschau einer Finvoice-Rechnung in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine finnische Finvoice-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Finnland](finland.md)
* [Unterstützte elektronische Dokumente](./)
