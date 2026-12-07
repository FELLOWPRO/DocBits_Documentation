---
description: Unterstützung für das elektronische Dokument BRAZIL NFS-E in DocBits
---

# 🇧🇷 BRAZIL NFS-E

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Dies sind unterschiedliche Dokumentfamilien. Eine konfigurierte NFS-e-Version bestätigt nicht jedes kommunale Schema oder jedes nationale Format für Dienstleistungsrechnungen. Länderübersicht: [Brasilien](brazil.md).
{% endhint %}

| Eigenschaft          | Wert                                                                              |
| -------------------- | --------------------------------------------------------------------------------- |
| **Land / Region**    | Brasilien                                                                         |
| **Dokumenttypen**    | Dienstleistungsrechnung (Nota Fiscal de Serviços Eletrônica)                      |
| **Format**           | XML                                                                               |
| **Standard**         | NFS-e 2.04 (ABRASF-Nationalstandard für kommunale Dienstleistungsrechnungen)      |
| **Locale**           | `pt_BR`                                                                           |

NFS-e (Nota Fiscal de Serviços Eletrônica) ist die brasilianische elektronische Rechnung für Dienstleistungen, die auf kommunaler Ebene ausgestellt wird. DocBits unterstützt das Standardschema der ABRASF (Associação Brasileira das Secretarias de Finanças das Capitais). NFS-e-Dokumente verwenden eine andere XML-Struktur als NF-e: Die Hauptsteuer ist ISS (Imposto Sobre Serviços) statt ICMS, und Lieferant bzw. Käufer heißen `PrestadorServico` / `TomadorServico`. Das Element `Discriminacao` enthält die Freitextbeschreibung der Dienstleistung.

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp aus und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

| Komponente      | Status         |
| --------------- | -------------- |
| Vorschau        | ✅ Unterstützt |
| Feldextraktion  | ✅ Unterstützt |
| Transformation  | ✅ Unterstützt |

Dies sind die Schritte, die DocBits für dieses Format bereitstellt. Sie bestätigen weder eine digitale Signatur noch die Annahme durch eine Steuerbehörde oder ein Netzwerk. Testen Sie vor dem Produktivstart repräsentative Dateien Ihrer eigenen Handelspartner.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/brazil-nfse-preview.png" alt="Brazil NFS-e Vorschau in DocBits"><figcaption><p>Standard-DocBits-Vorschau für ein BRAZIL NFS-E Dokument</p></figcaption></figure>

## Feldzuordnung

Die Tabellen zeigen, wo DocBits jeden Wert in der XML-Datei liest (Spalte XPath). Die meisten Leser benötigen nur die erste und die letzte Spalte: das DocBits-Feld und den zugehörigen Hinweis.

### Kopfzeilenfelder

| DocBits-Feld    | Quell-XPath                                                           | Hinweise                              |
| --------------- | --------------------------------------------------------------------- | ------------------------------------- |
| `invoice_id`    | `//*[local-name()='Numero']`                                          | NFS-e-Nummer                          |
| `invoice_date`  | `//*[local-name()='DataEmissao']`                                     | ISO 8601 Ausstellungsdatum            |
| `currency`      | Fest: `BRL`                                                           | Immer Brasilianischer Real            |
| `total_amount`  | `//*[local-name()='ValorServicos']`                                   | Brutto-Dienstleistungswert            |
| `net_amount`    | `//*[local-name()='ValorLiquidoNfse']`                                | Nettowert nach Abzügen                |
| `tax_amount`    | `//*[local-name()='ValorIss']`                                        | ISS (kommunale Dienstleistungssteuer) |
| `supplier_name` | `//*[local-name()='PrestadorServico']//*[local-name()='RazaoSocial']` | Name des Dienstleisters               |
| `supplier_id`   | `//*[local-name()='PrestadorServico']//*[local-name()='Cnpj']`        | CNPJ des Dienstleisters               |
| `buyer_name`    | `//*[local-name()='TomadorServico']//*[local-name()='RazaoSocial']`   | Name des Dienstleistungsnehmers       |
| `buyer_id`      | `//*[local-name()='TomadorServico']//*[local-name()='Cnpj']`          | CNPJ des Dienstleistungsnehmers       |

> NFS-e beschreibt eine einzelne Dienstleistung im Element `Discriminacao` und nicht einzelne Positionen. Es wird keine `INVOICE_TABLE` extrahiert.

## Klassifizierungsregel

DocBits erkennt BRAZIL NFS-E Dokumente anhand des Namensraums:

```
http://www.abrasf.org.br/nfse.xsd
```

## Verwandte Dokumente

* [BRAZIL NF-E](brazil-nfe.md)
* [BRAZIL NFC-E](brazil-nfce.md)
* [BRAZIL CT-E](brazil-cte.md)
* [Unterstützte elektronische Dokumente](./)
