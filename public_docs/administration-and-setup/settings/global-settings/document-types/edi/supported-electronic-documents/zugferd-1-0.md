---
description: Unterstützung für das elektronische Dokument ZUGFERD 1.0 in DocBits
---

# 🇩🇪 ZUGFERD 1.0

{% hint style="info" %}
Prüfen Sie die Länderanleitung auf Versionsgrenzen, die tatsächlich verwendete Konfiguration und das Erklärvideo zum Land: [Deutschland](germany.md). Syntax, Veröffentlichungsversion und Profil sind unterschiedliche Auswahlmerkmale; ein Katalogeintrag allein belegt nicht, dass jede Datei oder jedes Profil verarbeitet wird.
{% endhint %}

| Eigenschaft | Wert |
| --- | --- |
| **Land / Region** | Deutschland |
| **Dokumenttypen** | Rechnung, Gutschrift |
| **Format** | CII (PDF/A-3 eingebettet) |
| **Standard** | ZUGFeRD 1.0 |
| **Profile** | Basic, Comfort, Extended |
| **Basiert auf** | ZUGFeRD-1.0-Spezifikation |

ZUGFeRD 1.0 war der ursprüngliche deutsche Hybrid-Rechnungsstandard und wurde 2014 veröffentlicht. Er bettet eine CII-XML-Datei (ZUGFeRD-invoice.xml) in ein PDF/A-3-Dokument ein. Diese Version entstand vor der europäischen Norm EN 16931 und verwendet ein eigenes Profilsystem. DocBits verwendet für alle drei Profile eine einzige ZUGFeRD-1.0-Konfiguration.

## Profile

| Profil | Was es ergänzt |
| --- | --- |
| Basic | Wesentliche Rechnungsdaten: Rechnungsnummer, Datum, Verkäufer und Käufer, Positionen und Steuersummen. |
| Comfort | Erweitert Basic um zusätzliche Felder wie Zahlungsbedingungen, Lieferinformationen und detaillierte Steueraufschlüsselungen. |
| Extended | Das umfassendste Profil; ergänzt Basic und Comfort um branchenspezifische Erweiterungen. |

Je vollständiger das Profil, desto mehr Felder kann DocBits automatisch füllen. Felder, die ein Profil nicht enthält, bleiben leer und müssen manuell oder per Regeln ergänzt werden.

## Konfiguration

DocBits stellt für ZUGFeRD 1.0 Einträge für Vorschau, Feldextraktion und Transformation unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** bereit. Wie Sie sie prüfen oder ändern, steht unter [ZUGFeRD-Konfiguration](../zugferd/configuration.md). Diese Einträge bestätigen die verfügbare Konfiguration, nicht die erfolgreiche Verarbeitung jeder Datei. Testen Sie vor dem produktiven Einsatz repräsentative Rechnungen und Gutschriften, die erforderlichen Felder und den ERP-Export.

## Verwandte Seiten

* [ZUGFeRD-1.0-Feldzuordnung](../zugferd/README.md)
* [ZUGFeRD-Konfiguration](../zugferd/configuration.md)
* [Unterstützte elektronische Dokumente](./)
