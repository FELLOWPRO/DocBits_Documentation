---
description: "Für Peru CPE gibt es generische Einträge sowie Einträge für UBL 2.0 und UBL 2.1. Factura Electronica ist eine weitere Bezeichnung."
---

# Peru

Diese Seite listet die E-Dokument-Formate auf, die DocBits für Peru konfiguriert hat, die genauen Formatbezeichnungen, nach denen Sie in den Einstellungen suchen, und welche Konfigurationskomponenten es jeweils gibt. Wie Sie ein Format prüfen und testen, steht in der [Übersicht](README.md#ein-format-in-ihrer-organisation-prüfen).

[Alle Länder und Umfang der Unterstützung](README.md)

## Erklärvideo zum Land

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_peru/v2/de.mp4" %}

[Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_peru/v2/de.vtt)

## Varianten und Versionsgrenzen

Für Peru CPE gibt es generische Einträge sowie Einträge für UBL 2.0 und UBL 2.1. Factura Electronica ist eine weitere Bezeichnung.

**Syntax:** UBL XML

Wählen Sie die tatsächliche UBL-Version und Dokumentstruktur aus. Die Verarbeitung einer Datei belegt keine Annahme durch SUNAT.

Die Tabellen geben eine Konfigurationsprüfung vom Oktober 2026 wieder. Sie nennen verfügbare Regeln und Konfigurationskomponenten, bestätigen jedoch nicht jede Datei, jede gesetzliche Anforderung oder die Einführung in Produktion. Siehe [So lesen Sie die Komponentenmatrix](README.md#die-komponentenmatrix-auf-länderseiten-lesen).

## Geprüfte Regel- und Komponentenmatrix

| Genaue Formatbezeichnung | Dokumenttyp | Verfügbare Komponenten (C / T / P / E) |
| --- | --- | --- |
| `PERU CPE`                 | `INVOICE`         | C / T / P / E        |
| `PERU CPE UBL 2.0`         | `INVOICE`         | C / T / P / E        |
| `PERU CPE UBL 2.1`         | `INVOICE`         | C / T / P / E        |
| `PERU FACTURA ELECTRONICA` | `INVOICE`         | C / T / P / E        |

C = Klassifizierung, T = Transformation, P = Preview, E = Extraction Paths. Ein Strich bedeutet, dass für dieses Format und diesen Dokumenttyp keine eigene Komponente gemeldet wurde. Details: [Komponentenmatrix lesen](README.md#die-komponentenmatrix-auf-länderseiten-lesen).

## Die Zuordnung in DocBits finden

<figure><img src="../../../../../../.gitbook/assets/edocs-support-peru-de.png" alt="E-Doc-Liste in den Einstellungen mit PERU CPE UBL 2.1 und den zugehörigen Konfigurationskomponenten"><figcaption><p>Das repräsentative Format in der E-Doc-Liste mit seinen Konfigurationskomponenten. Weitere Versionen sind in der Matrix aufgeführt.</p></figcaption></figure>

## Vor der Einführung testen

Testen Sie eine repräsentative Quelldatei, bevor Sie sich auf ein Format verlassen, wie unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prüfen) und [Abnahmeprüfungen](../credit-note-recognized-as-invoice.md) beschrieben.

## Weiterführende Formatreferenz

* [🇵🇪 PERU CPE](peru-cpe.md)
