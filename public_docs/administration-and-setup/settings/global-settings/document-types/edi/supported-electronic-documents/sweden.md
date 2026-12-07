---
description: "Svefaktura 1.0 ist der namentlich aufgeführte schwedische Eintrag."
---

# Schweden

Diese Anleitung zeigt, welche E-Rechnungsformate DocBits für Schweden konfiguriert hat, welche Versionen und Syntaxen die Einträge abdecken und wo Sie sie in den Einstellungen finden. Sie sagt Ihnen, was Sie prüfen sollten, bevor Sie eine eingehende schwedische E-Rechnung testen.

[Alle Länder und Umfang der Unterstützung](./)

## Varianten und Versionsgrenzen

Svefaktura 1.0 ist der namentlich aufgeführte schwedische Eintrag.

**Syntax:** XML

Unterscheiden Sie diese ältere Familie von Peppol BIS Billing 3.0. Prüfen Sie, welches Profil der Empfänger erwartet.

## Formate und Komponenten

Jedes Format in der Tabelle hat alle vier Komponenten (Erkennung, Transformation, Preview und Extraction Paths) konfiguriert. Der Dokumenttyp ist der Typ, unter dem die Konfiguration gesucht wird. Eine Transformation kann eine Gutschrift dennoch über eine Rechnungszuordnung klassifizieren; testen Sie daher eine Gutschrift und prüfen Sie den gespeicherten Dokumenttyp.

| Format | Dokumenttyp |
| --- | --- |
| `SVEFAKTURA 1.0` | Rechnung |

## Video-Rundgang

Dieses kurze Video führt durch die Formatauswahl und die Konfiguration für Schweden.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_sweden/v2/de.mp4" %}

## Ein Format in Ihrer Organisation prüfen

Bewahren Sie das ursprüngliche XML (oder das PDF mit seinem eingebetteten XML) auf und lesen Sie daraus die angegebene Version oder das Profil. Öffnen Sie dann **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** und suchen Sie nach der genauen Formatbezeichnung aus der obigen Tabelle. Das allgemeine Vorgehen, einschließlich Test und sicherer Aktivierung, ist unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prufen) beschrieben. Was die Komponenten bedeuten, erklärt der Abschnitt [So lesen Sie die Unterstützungsmatrix richtig](README.md#die-unterstutzungsmatrix-richtig-lesen).

## Weiterführende Formatreferenz

* [🇸🇪 SVEFAKTURA 1.0](svefaktura-1-0.md)
