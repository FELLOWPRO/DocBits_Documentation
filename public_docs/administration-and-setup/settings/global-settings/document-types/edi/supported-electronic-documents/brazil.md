---
description: "Für Brasilien gibt es Einträge für NF-e, NFC-e, CT-e, NFS-e und SPED NFS-e. NFS-e umfasst die Versionen 1.00 und 2.00 bis 2.04, SPED die Versionen 1.00.02 und 1.01."
---

# Brasilien

Diese Seite listet die E-Dokument-Formate auf, die DocBits für Brasilien konfiguriert hat, die genauen Formatbezeichnungen, nach denen Sie in den Einstellungen suchen, und welche Konfigurationskomponenten es jeweils gibt. Wie Sie ein Format prüfen und testen, steht in der [Übersicht](README.md#ein-format-in-ihrer-organisation-prüfen).

[Alle Länder und Umfang der Unterstützung](README.md)

## Erklärvideo zum Land

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_brazil/v2/de.mp4" %}

[Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_brazil/v2/de.vtt)

## Varianten und Versionsgrenzen

Für Brasilien gibt es Einträge für NF-e, NFC-e, CT-e, NFS-e und SPED NFS-e. NFS-e umfasst die Versionen 1.00 und 2.00 bis 2.04, SPED die Versionen 1.00.02 und 1.01.

**Syntax:** XML

Dies sind unterschiedliche Dokumentfamilien: NF-e (Waren und zwischenstaatlicher Handel), NFC-e, CT-e und NFS-e (Dienstleistungsrechnungen). Eine konfigurierte NFS-e-Version bestätigt nicht jedes kommunale Schema oder jedes nationale Format für Dienstleistungsrechnungen.

Die Tabellen geben eine Konfigurationsprüfung vom Oktober 2026 wieder. Sie nennen verfügbare Regeln und Konfigurationskomponenten, bestätigen jedoch nicht jede Datei, jede gesetzliche Anforderung oder die Einführung in Produktion. Siehe [So lesen Sie die Komponentenmatrix](README.md#die-komponentenmatrix-auf-länderseiten-lesen).

## Geprüfte Regel- und Komponentenmatrix

| Genaue Formatbezeichnung | Dokumenttyp | Verfügbare Komponenten (C / T / P / E) |
| --- | --- | --- |
| `BRAZIL CT-E`               | `INVOICE`         | C / T / P / E        |
| `BRAZIL NF-E`               | `INVOICE`         | C / T / P / E        |
| `BRAZIL NF-E (Import)`      | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFC-E`              | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E`              | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 1.00`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.00`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.01`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.02`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.03`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.04`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL SPED NFS-E 1.00.02` | `INVOICE`         | C / T / P / E        |
| `BRAZIL SPED NFS-E 1.01`    | `INVOICE`         | C / T / P / E        |

C = Klassifizierung, T = Transformation, P = Preview, E = Extraction Paths. Ein Strich bedeutet, dass für dieses Format und diesen Dokumenttyp keine eigene Komponente gemeldet wurde. Details: [Komponentenmatrix lesen](README.md#die-komponentenmatrix-auf-länderseiten-lesen).

## Die Zuordnung in DocBits finden

<figure><img src="../../../../../../.gitbook/assets/edocs-support-brazil-de.png" alt="E-Doc-Liste in den Einstellungen mit BRAZIL NFS-E und den zugehörigen Konfigurationskomponenten"><figcaption><p>Das repräsentative Format in der E-Doc-Liste mit seinen Konfigurationskomponenten. Weitere Versionen sind in der Matrix aufgeführt.</p></figcaption></figure>

## Vor der Einführung testen

Testen Sie eine repräsentative Quelldatei, bevor Sie sich auf ein Format verlassen, wie unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prüfen) und [Abnahmeprüfungen](../credit-note-recognized-as-invoice.md) beschrieben.

## Weiterführende Formatreferenz

- [🇧🇷 BRAZIL NF-E](brazil-nfe.md)
- [🇧🇷 BRAZIL NFC-E](brazil-nfce.md)
- [🇧🇷 BRAZIL CT-E](brazil-cte.md)
- [🇧🇷 BRAZIL NFS-E](brazil-nfse.md)
