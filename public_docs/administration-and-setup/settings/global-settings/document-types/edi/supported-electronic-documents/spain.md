---
description: "Für Facturae gibt es generische Einträge sowie Einträge für 3.2, 3.2.1 und 3.2.2."
---

# Spanien

Diese Anleitung zeigt, welche E-Rechnungsformate DocBits für Spanien konfiguriert hat, welche Versionen und Syntaxen die Einträge abdecken und wo Sie sie in den Einstellungen finden. Sie sagt Ihnen, was Sie prüfen sollten, bevor Sie eine eingehende spanische E-Rechnung testen.

[Alle Länder und Umfang der Unterstützung](./)

## Varianten und Versionsgrenzen

Für Facturae gibt es generische Einträge sowie Einträge für 3.2, 3.2.1 und 3.2.2.

**Syntax:** XML

Prüfen Sie den Namespace und die Schemaversion. Die Extraktion einer signierten XML-Datei bestätigt für sich allein weder ihre Signatur noch ihre Annahme durch FACe.

## Formate und Komponenten

Jedes Format in der Tabelle hat alle vier Komponenten (Erkennung, Transformation, Preview und Extraction Paths) konfiguriert. Der Dokumenttyp ist der Typ, unter dem die Konfiguration gesucht wird. Eine Transformation kann eine Gutschrift dennoch über eine Rechnungszuordnung klassifizieren; testen Sie daher eine Gutschrift und prüfen Sie den gespeicherten Dokumenttyp.

| Format | Dokumenttyp |
| --- | --- |
| `FACTURAE` | Rechnung |
| `FACTURAE 3.2` | Rechnung |
| `FACTURAE 3.2.1` | Rechnung |
| `FACTURAE 3.2.2` | Rechnung |

## Video-Rundgang

Dieses kurze Video führt durch die Formatauswahl und die Konfiguration für Spanien.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_spain/v2/de.mp4" %}

## Ein Format in Ihrer Organisation prüfen

Bewahren Sie das ursprüngliche XML (oder das PDF mit seinem eingebetteten XML) auf und lesen Sie daraus die angegebene Version oder das Profil. Öffnen Sie dann **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** und suchen Sie nach der genauen Formatbezeichnung aus der obigen Tabelle. Das allgemeine Vorgehen, einschließlich Test und sicherer Aktivierung, ist unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prufen) beschrieben. Was die Komponenten bedeuten, erklärt der Abschnitt [So lesen Sie die Unterstützungsmatrix richtig](README.md#die-unterstutzungsmatrix-richtig-lesen).

## Weiterführende Formatreferenz

* [🇪🇸 FACTURAE](facturae.md)
