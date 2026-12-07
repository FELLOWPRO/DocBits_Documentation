---
description: "EHF Invoice 3.0 ist neben EHF Order, Order Response und Despatch Advice aufgeführt."
---

# Norwegen

Diese Anleitung zeigt, welche E-Rechnungsformate DocBits für Norwegen konfiguriert hat, welche Versionen und Syntaxen die Einträge abdecken und wo Sie sie in den Einstellungen finden. Sie nennt, was Sie prüfen sollten, bevor Sie eine eingehende E-Rechnung aus Norwegen testen.

[Alle Länder und Umfang der Unterstützung](README.md)

## Varianten und Versionsgrenzen

EHF Invoice 3.0 ist neben EHF Order, Order Response und Despatch Advice aufgeführt.

**Syntax:** UBL XML

Wählen Sie die Zuordnung für den tatsächlichen Geschäftsdokumenttyp. Eine Bestellung oder Versandanzeige ist keine Rechnung.

## Formate und Komponenten

Jedes Format in der Tabelle hat alle vier Komponenten (Erkennung, Transformation, Preview und Extraction Paths) konfiguriert. Der Dokumenttyp ist der Typ, unter dem die Konfiguration gesucht wird. Eine Transformation kann eine Gutschrift dennoch über eine Rechnungszuordnung klassifizieren. Testen Sie daher eine Gutschrift und prüfen Sie den gespeicherten Dokumenttyp.

| Format | Dokumenttyp |
| --- | --- |
| `EHF DESPATCH ADVICE` | Lieferschein |
| `EHF INVOICE 3.0` | Rechnung |
| `EHF ORDER` | Bestellung |
| `EHF ORDER RESPONSE` | Auftragsbestätigung |

## Video-Rundgang

Dieses kurze Video führt durch die Formatauswahl und die Konfiguration für Norwegen.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_norway/v2/de.mp4" %}

## Ein Format in Ihrer Organisation prüfen

Bewahren Sie das ursprüngliche XML (oder das PDF mit eingebettetem XML) auf und lesen Sie daraus die angegebene Version oder das Profil. Öffnen Sie anschließend **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Rechnung → E-Doc** und suchen Sie nach der genauen Formatbezeichnung aus der obigen Tabelle. Das allgemeine Vorgehen einschließlich Test und sicherer Aktivierung steht unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prüfen). Was die Komponenten bedeuten, erklärt [Die Unterstützungsmatrix richtig lesen](README.md#die-unterstützungsmatrix-richtig-lesen).

## Weiterführende Formatreferenz

- [🇳🇴 EHF INVOICE 3.0](ehf-invoice-3-0.md)
