---
description: "Der Katalog enthält Fapiao, E-Fapiao, General VAT Invoice und Special VAT Invoice."
---

# China

Diese Seite listet die E-Dokument-Formate auf, die DocBits für China konfiguriert hat, die genauen Formatbezeichnungen, nach denen Sie in den Einstellungen suchen, und welche Konfigurationskomponenten es jeweils gibt. Wie Sie ein Format prüfen und testen, steht in der [Übersicht](README.md#ein-format-in-ihrer-organisation-prüfen).

[Alle Länder und Umfang der Unterstützung](README.md)

## Erklärvideo zum Land

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_china/v2/de.mp4" %}

[Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_china/v2/de.vtt)

## Varianten und Versionsgrenzen

Der Katalog enthält Fapiao, E-Fapiao, General VAT Invoice und Special VAT Invoice.

**Syntax:** XML

Der dokumentierte Adapter verwendet den XML-Namespace urn:china:tax:fapiao:1.0. Setzen Sie nicht voraus, dass jede native OFD-Datei, jedes PDF oder jeder Export einer Steuerplattform diesem Datenvertrag entspricht.

Die Tabellen geben eine Konfigurationsprüfung vom Oktober 2026 wieder. Sie nennen verfügbare Regeln und Konfigurationskomponenten, bestätigen jedoch nicht jede Datei, jede gesetzliche Anforderung oder die Einführung in Produktion. Siehe [So lesen Sie die Komponentenmatrix](README.md#die-komponentenmatrix-auf-länderseiten-lesen).

## Geprüfte Regel- und Komponentenmatrix

| Genaue Formatbezeichnung | Dokumenttyp | Verfügbare Komponenten (C / T / P / E) |
| --- | --- | --- |
| `CHINA E-FAPIAO`            | `INVOICE`         | C / T / P / E        |
| `CHINA FAPIAO`              | `INVOICE`         | C / T / P / E        |
| `CHINA GENERAL VAT INVOICE` | `INVOICE`         | C / T / P / E        |
| `CHINA SPECIAL VAT INVOICE` | `INVOICE`         | C / T / P / E        |

C = Klassifizierung, T = Transformation, P = Preview, E = Extraction Paths. Ein Strich bedeutet, dass für dieses Format und diesen Dokumenttyp keine eigene Komponente gemeldet wurde. Details: [Komponentenmatrix lesen](README.md#die-komponentenmatrix-auf-länderseiten-lesen).

## Die Zuordnung in DocBits finden

<figure><img src="../../../../../../.gitbook/assets/edocs-support-china-de.png" alt="E-Doc-Liste in den Einstellungen mit CHINA GENERAL VAT INVOICE und den zugehörigen Konfigurationskomponenten"><figcaption><p>Das repräsentative Format in der E-Doc-Liste mit seinen Konfigurationskomponenten. Weitere Versionen sind in der Matrix aufgeführt.</p></figcaption></figure>

## Vor der Einführung testen

Testen Sie eine repräsentative Quelldatei, bevor Sie sich auf ein Format verlassen, wie unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prüfen) und [Abnahmeprüfungen](../credit-note-recognized-as-invoice.md) beschrieben.

## Weiterführende Formatreferenz

- [🇨🇳 China Fapiao](china-fapiao.md)
