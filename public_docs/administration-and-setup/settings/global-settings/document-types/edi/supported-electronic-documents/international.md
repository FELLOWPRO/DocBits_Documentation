---
description: "Internationale Einträge umfassen Peppol BIS 3.0, UBL 2.1, reines CII, EDI, INVOIC02, cXML, OCI, BOD und SPS Commerce RSX 7.7.4."
---

# International

Diese Seite listet die E-Dokument-Formate auf, die DocBits für den Bereich International konfiguriert hat, die genauen Formatbezeichnungen, nach denen Sie in den Einstellungen suchen, und welche Konfigurationskomponenten es jeweils gibt. Wie Sie ein Format prüfen und testen, steht in der [Übersicht](README.md#ein-format-in-ihrer-organisation-prüfen).

[Alle Länder und Umfang der Unterstützung](README.md)

## Erklärvideo zum Land

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_international/v2/de.mp4" %}

[Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_international/v2/de.vtt)

## Varianten und Versionsgrenzen

Internationale Einträge umfassen Peppol BIS 3.0, UBL 2.1, reines CII, EDI, INVOIC02, cXML, OCI, BOD und SPS Commerce RSX 7.7.4.

**Syntax:** UBL / CII / EDI / cXML

Zuordnungen für Rechnungen, Bestellungen, Antworten und Versandanzeigen sind voneinander getrennt. Die Dateiverarbeitung selbst stellt weder einen Peppol-Zugangspunkt noch eine Verbindung zu Handelspartnern bereit.

Die Tabellen geben eine Konfigurationsprüfung vom Oktober 2026 wieder. Sie nennen verfügbare Regeln und Konfigurationskomponenten, bestätigen jedoch nicht jede Datei, jede gesetzliche Anforderung oder die Einführung in Produktion. Siehe [So lesen Sie die Komponentenmatrix](README.md#die-komponentenmatrix-auf-länderseiten-lesen).

## Die Formatfamilien im Überblick

* **Peppol BIS 3.0 und die übrigen Peppol-Einträge:** Dokumente der Peppol-Geschäftsspezifikationen (Rechnung, Bestellung, Bestellantwort, Lieferavis) auf Basis von UBL-XML.
* **UBL 2.1 und reines CII:** zwei XML-Syntaxen für elektronische Rechnungen und Gutschriften. Die reinen CII-Einträge sind je Version (D16B bis D24B) sowie für EU- und Nicht-EU-Varianten aufgeführt.
* **EDI und INVOIC02:** klassische Nachrichten im EDI-Stil für Bestellung, Auftragsbestätigung und Rechnung.
* **cXML und OCI:** Formate für Bestellung und Auftragsbestätigung, die in der Beschaffung und in Punch-out-Katalogen verwendet werden.
* **BOD:** Business Object Documents (Bestellung). Der Eintrag `BOD` hat nur die Klassifizierung; `PURCHASE ORDER BOD` hat alle Komponenten.
* **SPS Commerce RSX 7.7.4:** ein XML-Format für Handelspartner; die Dokumenttypen stehen in der Matrix.

## Geprüfte Regel- und Komponentenmatrix

| Genaue Formatbezeichnung | Dokumenttyp | Verfügbare Komponenten (C / T / P / E) |
| --- | --- | --- |
| `BOD`                             | `PURCHASE_ORDER`                | C / — / — / —        |
| `CXML ORDER CONFIRMATION`         | `ORDER_CONFIRMATION`            | C / T / P / E        |
| `CXML PURCHASE ORDER`             | `PURCHASE_ORDER`                | C / T / P / E        |
| `EDI`                             | `PURCHASE_ORDER`                | C / T / P / E        |
| `EDI`                             | `ORDER_CONFIRMATION`            | C / T / P / E        |
| `EDI`                             | `INVOICE`                       | C / T / P / E        |
| `INVOIC02`                        | `INVOICE`                       | C / T / P / E        |
| `OCI CATALOG ORDER`               | `PURCHASE_ORDER`                | C / T / P / E        |
| `PEPPOL BIS 3.0`                  | `INVOICE`                       | C / T / P / E        |
| `PEPPOL DESPATCH ADVICE 3.0`      | `DELIVERY_NOTE`                 | C / T / P / E        |
| `PEPPOL ORDER 3.0`                | `PURCHASE_ORDER`                | C / T / P / E        |
| `PEPPOL ORDER RESPONSE 3.0`       | `ORDER_CONFIRMATION`            | C / T / P / E        |
| `PURCHASE ORDER BOD`              | `PURCHASE_ORDER`                | C / T / P / E        |
| `PURE CII D16B EU`                | `INVOICE`                       | C / T / P / E        |
| `PURE CII D16B EU CREDITNOTE`     | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D16B NON-EU`            | `INVOICE`                       | C / T / P / E        |
| `PURE CII D16B NON-EU CREDITNOTE` | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D22B EU`                | `INVOICE`                       | C / T / P / E        |
| `PURE CII D22B EU CREDITNOTE`     | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D22B NON-EU`            | `INVOICE`                       | C / T / P / E        |
| `PURE CII D22B NON-EU CREDITNOTE` | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D23B EU`                | `INVOICE`                       | C / T / P / E        |
| `PURE CII D23B EU CREDITNOTE`     | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D23B NON-EU`            | `INVOICE`                       | C / T / P / E        |
| `PURE CII D23B NON-EU CREDITNOTE` | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D24B EU`                | `INVOICE`                       | C / T / P / E        |
| `PURE CII D24B EU CREDITNOTE`     | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D24B NON-EU`            | `INVOICE`                       | C / T / P / E        |
| `PURE CII D24B NON-EU CREDITNOTE` | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII V1 EU`                  | `INVOICE`                       | C / T / P / E        |
| `PURE CII V1 EU CREDITNOTE`       | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII V1 NON-EU`              | `INVOICE`                       | C / T / P / E        |
| `PURE CII V1 NON-EU CREDITNOTE`   | `CREDIT_NOTE`                   | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `PURCHASE_ORDER_ACKNOWLEDGMENT` | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `ADVANCE_SHIP_NOTICE`           | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `PURCHASE_ORDER`                | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `INVOICE`                       | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `PURCHASE_ORDER_CHANGE`         | C / T / P / E        |
| `UBL 2.1`                         | `INVOICE`                       | C / T / P / E        |
| `UBL 2.1 CREDITNOTE`              | `CREDIT_NOTE`                   | C / T / P / E        |
| `UBL 2.1 DESPATCH ADVICE`         | `DELIVERY_NOTE`                 | C / T / P / E        |
| `UBL 2.1 ORDER`                   | `PURCHASE_ORDER`                | C / T / P / E        |
| `UBL 2.1 ORDER RESPONSE`          | `ORDER_CONFIRMATION`            | C / T / P / E        |

C = Klassifizierung, T = Transformation, P = Preview, E = Extraction Paths. Ein Strich bedeutet, dass für dieses Format und diesen Dokumenttyp keine eigene Komponente gemeldet wurde. Details: [Komponentenmatrix lesen](README.md#die-komponentenmatrix-auf-länderseiten-lesen).

## Die Zuordnung in DocBits finden

<figure><img src="../../../../../../.gitbook/assets/edocs-support-international-de.png" alt="E-Doc-Liste in den Einstellungen mit UBL 2.1 und den zugehörigen Konfigurationskomponenten"><figcaption><p>Das repräsentative Format in der E-Doc-Liste mit seinen Konfigurationskomponenten. Weitere Versionen sind in der Matrix aufgeführt.</p></figcaption></figure>

## Vor der Einführung testen

Testen Sie eine repräsentative Quelldatei, bevor Sie sich auf ein Format verlassen, wie unter [Ein Format in Ihrer Organisation prüfen](README.md#ein-format-in-ihrer-organisation-prüfen) und [Abnahmeprüfungen](../credit-note-recognized-as-invoice.md) beschrieben.

## Weiterführende Formatreferenz

- [INVOIC02](invoic02.md)
- [🇪🇺 PEPPOL BIS 3.0](peppol-bis-3-0.md)
- [SPS COMMERCE RSX 7.7.4](sps-commerce-rsx-7-7-4.md)
- [UBL 2.1](ubl-2-1.md)
