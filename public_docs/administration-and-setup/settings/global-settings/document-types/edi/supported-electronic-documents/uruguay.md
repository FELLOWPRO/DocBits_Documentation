---
description: "Für Uruguay CFE gibt es generische Einträge sowie Einträge für 24 und 25. E-Factura und E-Nota Credito sind ebenfalls aufgeführt."
---

# Uruguay

Diese Seite listet die E-Dokument-Formate für Uruguay auf, die in DocBits konfiguriert sind, die genauen Formatbezeichnungen, nach denen Sie in den Einstellungen suchen, und welche Konfigurationskomponenten jeweils vorhanden sind. Wie Sie ein Format prüfen und testen, beschreibt die [Übersicht](README.md#ein-format-in-ihrer-organisation-prufen).

[Alle Länder und Umfang der Unterstützung](README.md)

## Erklärvideo zum Land

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/de.mp4" %}

[Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/de.vtt)

## Varianten und Versionsgrenzen

Für Uruguay CFE gibt es generische Einträge sowie Einträge für 24 und 25. E-Factura und E-Nota Credito sind ebenfalls aufgeführt.

**Syntax:** XML

Für Gutschrifteinträge sind im geprüften Status keine eigenen Extraktionspakete ausgewiesen. Bestätigen Sie die CFE-Version und die tatsächlich verwendete Rechnungs- oder Gutschriftzuordnung.

Die Tabellen geben eine Konfigurationsprüfung vom Oktober 2026 wieder. Sie listen verfügbare Regeln und Konfigurationskomponenten auf, bestätigen jedoch nicht jede Datei, jede gesetzliche Anforderung oder die Einführung in Produktion. Siehe [So lesen Sie die Komponentenmatrix](README.md#die-komponentenmatrix-auf-landerseiten-lesen).

## Geprüfte Regel- und Komponentenmatrix

| Genaue Formatbezeichnung | Dokumenttyp | Verfügbare Komponenten (C / T / P / E) |
| --- | --- | --- |
| `URUGUAY E-FACTURA` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY E-NOTA CREDITO` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY CFE` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 24` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 25` | `INVOICE` | C / T / P / E |
| `URUGUAY E-FACTURA` | `INVOICE` | C / T / P / E |

C = Klassifizierung, T = Transformation, P = Preview, E = Extraction Paths. Ein Strich bedeutet, dass für dieses Format und diesen Dokumenttyp keine eigene Komponente gemeldet wurde. Einzelheiten: [So lesen Sie die Komponentenmatrix](README.md#die-komponentenmatrix-auf-landerseiten-lesen).

## Die Zuordnung in DocBits finden

<figure><img src="../../../../../../.gitbook/assets/edocs-support-uruguay-de.png" alt="E-Doc-Liste in den Einstellungen mit URUGUAY CFE 25 und seinen Konfigurationskomponenten"><figcaption><p>Das repräsentative Format in der E-Doc-Liste mit seinen Konfigurationskomponenten. Weitere Versionen sind in der Matrix aufgeführt.</p></figcaption></figure>

## Vor der Einführung testen

Testen Sie eine repräsentative Quelldatei, bevor Sie sich auf ein Format verlassen, wie unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prufen) beschrieben.

## Weiterführende Formatreferenz

- [🇺🇾 URUGUAY CFE](uruguay-cfe.md)
- [🇺🇾 URUGUAY E-NOTA CREDITO](uruguay-e-nota-credito.md)
