---
description: Unterstützung für das elektronische Dokument ZUGFERD 2.2 in DocBits
---

# 🇩🇪 ZUGFERD 2.2

{% hint style="info" %}
Prüfen Sie die Länderanleitung auf Versionsgrenzen, die tatsächlich verwendete Konfiguration und das Erklärvideo zum Land: [Deutschland](germany.md). Syntax, Veröffentlichungsversion und Profil sind unterschiedliche Auswahlmerkmale; ein Katalogeintrag allein belegt nicht, dass jede Datei oder jedes Profil verarbeitet wird.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Deutschland |
| **Dokumenttypen** | Rechnung, Gutschrift |
| **Format** | CII (PDF/A-3 eingebettet) |
| **Standard** | ZUGFeRD 2.2 |
| **Basiert auf** | EN 16931 |

ZUGFeRD 2.2, veröffentlicht 2022, orientiert sich am europäischen Standard EN 16931 und entspricht Factur-X 1.0.06. Es verwendet die CII-D16B-XML-Syntax und unterstützt fünf Konformitätsprofile: Minimum, Basic WL, Basic, EN 16931 (Comfort) und Extended.

## Konfiguration

DocBits stellt für ZUGFeRD 2.2 Einträge für Vorschau, Feldextraktion und Transformation unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** bereit. Wie Sie sie prüfen oder ändern, steht unter [ZUGFeRD-Konfiguration](../zugferd/configuration.md). Diese Einträge bestätigen die verfügbare Konfiguration, nicht die erfolgreiche Verarbeitung jeder Datei oder jedes Profils. Testen Sie vor dem produktiven Einsatz repräsentative Rechnungen und Gutschriften, die erforderlichen Felder und den ERP-Export.

## Verwandte Seiten

* [ZUGFeRD-2.2-Feldzuordnung](../zugferd/README.md)
* [ZUGFeRD-Konfiguration](../zugferd/configuration.md)
* [Unterstützte elektronische Dokumente](./)
