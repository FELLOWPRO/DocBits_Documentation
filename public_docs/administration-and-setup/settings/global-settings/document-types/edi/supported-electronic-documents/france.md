---
description: "Für Factur-X gibt es generische und veröffentlichungsspezifische Einträge, darunter 1.0.05, 1.08 und 1.09. VRBL FR CIUS 1.0 ist separat."
---

# Frankreich

Diese Anleitung zeigt, welche E-Rechnungsformate DocBits für Frankreich konfiguriert hat, welche Versionen und Syntaxen die Einträge abdecken und wo Sie sie in den Einstellungen finden. Sie nennt, was Sie prüfen sollten, bevor Sie eine eingehende E-Rechnung aus Frankreich testen.

[Alle Länder und Umfang der Unterstützung](README.md)

## Varianten und Versionsgrenzen

Für Factur-X gibt es generische und veröffentlichungsspezifische Einträge, darunter 1.0.05, 1.08 und 1.09. VRBL FR CIUS 1.0 ist separat.

**Syntax:** CII / PDF + XML

Die XML-Kennung 1p0 und Factur-X XMP Version 1.0 identifizieren keine Veröffentlichungsversion. Behalten Sie die generische Bezeichnung bei, wenn die Veröffentlichung unbekannt ist.

## Formate und Komponenten

Jedes Format in der Tabelle hat alle vier Komponenten (Erkennung, Transformation, Preview und Extraction Paths) konfiguriert. Der Dokumenttyp ist der Typ, unter dem die Konfiguration gesucht wird. Eine Transformation kann eine Gutschrift dennoch über eine Rechnungszuordnung klassifizieren. Testen Sie daher eine Gutschrift und prüfen Sie den gespeicherten Dokumenttyp.

| Format | Dokumenttyp |
| --- | --- |
| `FACTURX` | Rechnung |
| `FACTURX 1.0.05 - ZUGFERD 2.1` | Rechnung |
| `FACTURX 1.0.05 BASIC` | Rechnung |
| `FACTURX 1.0.05 EN16931` | Rechnung |
| `FACTURX 1.0.05 EXTENDED` | Rechnung |
| `FACTURX 1.08 - ZUGFERD 2.4` | Rechnung |
| `FACTURX 1.09 - ZUGFERD 2.5` | Rechnung |
| `VRBL FR CIUS 1.0` | Rechnung |

<details>

<summary>Weitere Konfigurationsbezeichnungen</summary>

Für diese Bezeichnungen gibt es Konfigurationseinträge, aber keine eigenständige Erkennungsregel. Eine generische Familien- oder Identitätsverfeinerung kann einen kompatiblen Pfad auswählen. Ihr Vorhandensein allein belegt nicht, dass diese Veröffentlichung oder dieses Profil automatisch erkannt wird.

- `FACTURX 1.0.05 BASIC WL`
- `FACTURX 1.0.05 MINIMUM`
- `FACTURX 1.0.06 BASIC`
- `FACTURX 1.0.06 BASIC WL`
- `FACTURX 1.0.06 EN16931`
- `FACTURX 1.0.06 EXTENDED`
- `FACTURX 1.0.06 MINIMUM`
- `FACTURX 1.0.07 BASIC`
- `FACTURX 1.0.07 BASIC WL`
- `FACTURX 1.0.07 EN16931`
- `FACTURX 1.0.07 EXTENDED`
- `FACTURX 1.0.07 MINIMUM`
- `FACTURX 1.0.07.2 - ZUGFERD 2.3.2`
- `FACTURX 1.0.07.2 BASIC`
- `FACTURX 1.0.07.2 BASIC WL`
- `FACTURX 1.0.07.2 EN16931`
- `FACTURX 1.0.07.2 EXTENDED`
- `FACTURX 1.0.07.2 MINIMUM`
- `FACTURX 1.08 BASIC`
- `FACTURX 1.08 BASIC WL`
- `FACTURX 1.08 EN16931`
- `FACTURX 1.08 EXTENDED`
- `FACTURX 1.08 MINIMUM`
- `FACTURX 1.09 BASIC`
- `FACTURX 1.09 BASIC WL`
- `FACTURX 1.09 EN16931`
- `FACTURX 1.09 EXTENDED`
- `FACTURX 1.09 MINIMUM`

</details>

Die Regeln zu Factur-X- und ZUGFeRD-Versionsnummern finden Sie unter [Factur-X / ZUGFeRD: keine Veröffentlichungsversion erfinden](README.md#factur-x--zugferd-keine-veröffentlichungsversion-erfinden).

## Video-Rundgang

Dieses kurze Video führt durch die Formatauswahl und die Konfiguration für Frankreich.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_france/v2/de.mp4" %}

## Ein Format in Ihrer Organisation prüfen

Bewahren Sie das ursprüngliche XML (oder das PDF mit eingebettetem XML) auf und lesen Sie daraus die angegebene Version oder das Profil. Öffnen Sie anschließend **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** und suchen Sie nach der genauen Formatbezeichnung aus der obigen Tabelle. Das allgemeine Vorgehen einschließlich Test und sicherer Aktivierung steht unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prüfen). Was die Komponenten bedeuten, erklärt [Die Unterstützungsmatrix richtig lesen](README.md#die-unterstützungsmatrix-richtig-lesen).

## Weiterführende Formatreferenz

* [🇫🇷 FACTURX](facturx.md)
* [🇫🇷 FACTURX 1.09 - ZUGFERD 2.5](facturx-1-09-zugferd-2-5.md)
