---
description: "Für ebInterface 4.3, 5.0, 6.0 und 6.1 gibt es separate Einträge."
---

# Österreich

Verwenden Sie diese Anleitung, um zu sehen, welche E-Rechnungsformate DocBits für Österreich konfiguriert hat, welche Versionen und Syntaxen die Einträge abdecken und wo Sie sie in den Einstellungen finden. Sie sagt Ihnen, was Sie prüfen sollten, bevor Sie eine eingehende E-Rechnung aus Österreich testen.

[Alle Länder und Umfang der Unterstützung](README.md)

## Varianten und Versionsgrenzen

Für ebInterface 4.3, 5.0, 6.0 und 6.1 gibt es separate Einträge.

**Syntax:** XML

Ordnen Sie den XML-Namespace der konfigurierten Version zu. Ein abweichender Namespace kann eine andere Zuordnung erfordern.

## Formate und Komponenten

Jedes Format in der Tabelle hat alle vier Komponenten (Erkennung, Transformation, Preview und Extraction Paths) konfiguriert. Der Dokumenttyp ist der Typ, unter dem die Konfiguration gesucht wird. Eine Transformation kann eine Gutschrift dennoch über eine Rechnungszuordnung klassifizieren, testen Sie daher eine Gutschrift und prüfen Sie den gespeicherten Dokumenttyp.

| Format | Dokumenttyp |
| --- | --- |
| `EBINTERFACE 4.3` | Rechnung |
| `EBINTERFACE 5.0` | Rechnung |
| `EBINTERFACE 6.0` | Rechnung |
| `EBINTERFACE 6.1` | Rechnung |

## Videoanleitung

Dieses kurze Video führt durch die Formatauswahl und die Konfiguration für Österreich.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_austria/v2/de.mp4" %}

## Ein Format in Ihrer Organisation prüfen

Bewahren Sie das ursprüngliche XML (oder das PDF mit seinem eingebetteten XML) auf und lesen Sie die angegebene Version oder das Profil daraus ab. Öffnen Sie dann **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** und suchen Sie nach der genauen Formatbezeichnung aus der obigen Tabelle. Das allgemeine Vorgehen einschließlich Test und sicherer Aktivierung steht unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prufen). Was die Komponenten bedeuten, erklärt der Abschnitt [Die Unterstützungsmatrix richtig lesen](README.md#die-unterstutzungsmatrix-richtig-lesen).

## Weiterführende Formatreferenz

* [🇦🇹 AUSTRIA EBINTERFACE](austria-ebinterface.md)
