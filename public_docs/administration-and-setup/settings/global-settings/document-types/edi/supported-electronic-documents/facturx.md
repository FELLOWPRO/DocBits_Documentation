---
description: FACTURX elektronische Dokumentenunterstützung in DocBits
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Die XML-Kennung 1p0 und die Factur-X-XMP-Version 1.0 bezeichnen keine Veröffentlichungsversion. Behalten Sie die generische Bezeichnung bei, wenn die Version unbekannt ist. Länderübersicht: [Frankreich](france.md).
{% endhint %}

| Eigenschaft | Wert |
| ----------- | ---- |
| **Land / Region** | Frankreich / Deutschland |
| **Dokumenttypen** | Rechnung, Gutschrift |
| **Format** | CII (PDF/A-3 eingebettet) |
| **Standard** | Factur-X |
| **Basiert auf** | EN 16931 |

Factur-X ist das französische hybride E-Rechnungsformat, das dem deutschen ZUGFeRD entspricht: eine PDF/A-3-Datei, in die die Rechnungsdaten als CII-XML eingebettet sind. Eine harmonisierte CII-Guideline-ID kann eine Familie und ein Profil bezeichnen, während dieselbe Kennung 1p0 über mehrere Versionen hinweg gleich bleibt. Die Factur-X-XMP-Version 1.0 ist eine Schemakennung und keine Veröffentlichung wie 1.08 oder 1.09. ZUGFeRD-XMP kann seine Version angeben. Fehlen verlässliche Metadaten, behalten Sie das generische Familienergebnis bei und klären Sie die Originaldatei mit dem Absender.

## Versionen

| Version | Was sie ist |
| --- | --- |
| Factur-X (generisch) | Verwenden Sie diesen Eintrag, wenn sich die Version nicht aus der Datei erkennen lässt. |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | Gleichwertige Versionen, veröffentlicht 2020. Die erste gemeinsam veröffentlichte Version, die die Interoperabilität zwischen dem französischen und dem deutschen E-Rechnungs-Umfeld herstellt. Profile: Minimum, Basic WL, Basic, EN 16931, Extended. |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | Gleichwertige Versionen, veröffentlicht im November 2024. Korrekturen und Aktualisierungen der Geschäftsregeln, verbesserte Schematron-Validierung und Angleichung an die Spezifikation CII D22B. |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | Gleichwertige Versionen. Hat eine eigene Seite mit der Profilliste und Hinweisen zum Testen. |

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

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="Vorschau einer Factur-X-Rechnung in DocBits"><figcaption><p>Standard-DocBits-Vorschau für eine französische Factur-X-Rechnung</p></figcaption></figure>

## Verwandte Themen

* [Frankreich](france.md)
* [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
* [ZUGFeRD-Konfiguration](../zugferd/)
* [Unterstützte elektronische Dokumente](./)
