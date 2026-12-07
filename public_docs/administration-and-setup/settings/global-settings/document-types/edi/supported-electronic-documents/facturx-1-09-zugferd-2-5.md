---
description: FACTURX 1.09 - ZUGFERD 2.5 elektronische Dokumentenunterstützung in DocBits
---

# 🇫🇷 FACTURX 1.09 - ZUGFERD 2.5

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Die XML-Kennung 1p0 und die Factur-X-XMP-Version 1.0 bezeichnen keine Veröffentlichungsversion. Behalten Sie die generische Bezeichnung bei, wenn die Version unbekannt ist. Länderübersicht: [Frankreich](france.md).
{% endhint %}

| Eigenschaft | Wert |
|-------------|------|
| **Land / Region** | Frankreich / Deutschland |
| **Dokumenttypen** | Rechnung, Gutschrift (tatsächlich verwendete Zuordnung prüfen) |
| **Format** | CII (PDF/A-3 eingebettet) |
| **Standard** | Factur-X 1.09 / ZUGFeRD 2.5 |
| **Basiert auf** | EN 16931 |

ZUGFeRD 2.5 und Factur-X 1.09 sind gleichwertige Veröffentlichungen. Das hybride Format bettet CII-D22B-XML in PDF/A-3 ein; UBL ist nicht seine XML-Syntax. Siehe die [Veröffentlichungsreferenz von FeRD](https://www.ferd-net.de/publikationen-produkte/publikationen/detailseite/zugferd-25-english).

Der Standard definiert die Profile MINIMUM, BASIC WL, BASIC, EN16931 und EXTENDED. Ein Profilname im Katalog belegt weder die automatische Erkennung noch eine vollständige Feldabdeckung. MINIMUM und BASIC WL können Positionsinformationen auslassen, die Ihre Integration benötigt.

Es gibt eine spätere [Version Factur-X 1.09.2 / ZUGFeRD 2.5.2](https://fnfe-mpe.org/factur-x/factur-x_en/), die gesondert erkannt werden muss; eine Familienkennung wie `1p0` allein genügt dafür nicht.

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp aus und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

DocBits hat für Rechnungen eine Konfiguration für `FACTURX 1.09 - ZUGFERD 2.5`:

| Komponente | Konfiguration |
| ---------- | ------------- |
| Vorschau | `PREVIEW` (XSLT) |
| Feldextraktion | `EXTRACTION_PATHS` (JSON) |
| Transformation | `TRANSFORMATION` (XSLT) |

Diese Einträge bestätigen vorhandene Konfiguration, nicht die erfolgreiche Verarbeitung jeder Datei oder jedes Profils. Prüfen Sie die tatsächlich verwendete Quelle Default oder Custom und die aktive Version in Ihrer Organisation. Die Abwärtskompatibilität eines Standards garantiert keine unveränderten Extraktions- oder Transformationsergebnisse. Testen Sie repräsentative Rechnungen und Gutschriften, benötigte Felder und den ERP-Export separat; rechtliche Validierung und Anforderungen des Übertragungsnetzes benötigen eine eigene Abnahme.

## Verwandte Themen

- [ZUGFeRD 2.5](zugferd-2-5.md)
- [ZUGFeRD-Konfiguration](../zugferd/configuration.md)
- [ZUGFeRD-Feldzuordnung](../zugferd/README.md)
- [Unterstützte elektronische Dokumente](./)
