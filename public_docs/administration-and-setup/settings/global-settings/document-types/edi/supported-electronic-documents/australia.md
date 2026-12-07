---
description: "PINT A-NZ hat Regeleinträge für Rechnungen und Gutschriften, die gemeinsam mit Neuseeland verwendet werden."
---

# Australien

Verwenden Sie diese Anleitung, um zu sehen, welche E-Rechnungsformate DocBits für Australien konfiguriert hat, welche Versionen und Syntaxen die Einträge abdecken und wo Sie sie in den Einstellungen finden. Sie sagt Ihnen, was Sie prüfen sollten, bevor Sie eine eingehende E-Rechnung aus Australien testen.

[Alle Länder und Umfang der Unterstützung](README.md)

## Varianten und Versionsgrenzen

PINT A-NZ hat Regeleinträge für Rechnungen und Gutschriften, die gemeinsam mit Neuseeland verwendet werden.

**Syntax:** UBL XML

Die aktive Familienbezeichnung enthält keine feste PINT-Veröffentlichungsnummer. Prüfen Sie die Anpassungs- und Profilkennungen. Die Netzwerkzustellung erfordert eine separate Integration.

## Formate und Komponenten

Jedes Format in der Tabelle hat alle vier Komponenten (Erkennung, Transformation, Preview und Extraction Paths) konfiguriert. Der Dokumenttyp ist der Typ, unter dem die Konfiguration gesucht wird. Eine Transformation kann eine Gutschrift dennoch über eine Rechnungszuordnung klassifizieren, testen Sie daher eine Gutschrift und prüfen Sie den gespeicherten Dokumenttyp.

| Format | Dokumenttyp |
| --- | --- |
| `PINT A-NZ` | Gutschrift |
| `PINT A-NZ` | Rechnung |

## Videoanleitung

Dieses kurze Video führt durch die Formatauswahl und die Konfiguration für Australien.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_australia/v2/de.mp4" %}

## Ein Format in Ihrer Organisation prüfen

Bewahren Sie das ursprüngliche XML (oder das PDF mit seinem eingebetteten XML) auf und lesen Sie die angegebene Version oder das Profil daraus ab. Öffnen Sie dann **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** und suchen Sie nach der genauen Formatbezeichnung aus der obigen Tabelle. Das allgemeine Vorgehen einschließlich Test und sicherer Aktivierung steht unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prufen). Was die Komponenten bedeuten, erklärt der Abschnitt [Die Unterstützungsmatrix richtig lesen](README.md#die-unterstutzungsmatrix-richtig-lesen).

## Weiterführende Formatreferenz

* [🇦🇺 AUNZ PINT](aunz-pint.md)
* [🇦🇺 AUNZ PINT SELF-BILLING](aunz-pint-self-billing.md)
* [🇦🇺 PINT A-NZ](pint-a-nz.md)
