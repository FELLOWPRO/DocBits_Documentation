---
description: Unterstützung des elektronischen Dokuments BRAZIL CT-E in DocBits
---

# 🇧🇷 BRAZIL CT-E

<!-- edocs-country-scope -->

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Brasilien hat mehrere Dokumentfamilien mit unterschiedlichen Schemata: NF-e (Waren, Modell 55), NFC-e (Einzelhandel, Modell 65), CT-e (Transport, Modell 57) und NFS-e (Dienstleistungen). Wählen Sie die Seite, die zum Modellcode oder Namespace Ihrer Datei passt. Länderübersicht: [Brasilien](brazil.md).
{% endhint %}

| Eigenschaft          | Wert                                                       |
| -------------------- | ---------------------------------------------------------- |
| **Land / Region**    | Brasilien                                                  |
| **Dokumenttypen**    | Transportrechnung (Conhecimento de Transporte Eletrônico)  |
| **Format**           | XML                                                        |
| **Standard**         | CT-e 3.0 (elektronischer Fracht-/Transportfrachtbrief)     |
| **Locale**           | `pt_BR`                                                    |

CT-e (Conhecimento de Transporte Eletrônico, `<mod>57</mod>`) ist das brasilianische elektronische Transportdokument, das von Logistik- und Frachtunternehmen ausgestellt wird. Es dokumentiert den Transportdienst, den Frachtwert, die Herkunfts- und Zielgemeinden (`cMunIni` / `cMunFim`) und den Frachtpreis (`vTPrest`). Im Gegensatz zur NF-e verwendet CT-e `cteProc` als Wurzelelement und verweist auf verknüpfte NF-e-Dokumente.

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

| Komponente       | Status         |
| ---------------- | -------------- |
| Vorschau         | ✅ Unterstützt |
| Feldextraktion   | ✅ Unterstützt |
| Transformation   | ✅ Unterstützt |

Dies sind die Schritte, die DocBits für dieses Format bietet. Sie bestätigen weder eine digitale Signatur noch die Annahme durch eine Steuerbehörde oder ein Netzwerk. Testen Sie vor dem Produktivbetrieb repräsentative Dateien Ihrer eigenen Geschäftspartner.

## Standardvorschau

<figure><img src="../../../../../../.gitbook/assets/brazil-cte-preview.png" alt="Vorschau von Brazil CT-e in DocBits"><figcaption><p>Standardvorschau von DocBits für ein BRAZIL-CT-E-Dokument</p></figcaption></figure>

## Feldzuordnung

Die Tabellen zeigen, wo DocBits jeden Wert in der XML-Datei liest (Spalte XPath). Die meisten Leser benötigen nur die erste und die letzte Spalte: das DocBits-Feld und seinen Hinweis.

### Kopffelder

| DocBits-Feld    | Quell-XPath                                            | Hinweise                         |
| --------------- | ------------------------------------------------------ | -------------------------------- |
| `invoice_id`    | `//*[local-name()='ide']/*[local-name()='nCT']`        | CT-e-Nummer                      |
| `invoice_date`  | `//*[local-name()='ide']/*[local-name()='dhEmi']`      | ISO 8601 mit BRT-Offset          |
| `currency`      | Fest: `BRL`                                            | Immer Brasilianischer Real       |
| `total_amount`  | `//*[local-name()='vPrest']/*[local-name()='vTPrest']` | Gesamtwert des Transportdienstes |
| `net_amount`    | `//*[local-name()='vPrest']/*[local-name()='vRec']`    | Zu empfangender Betrag           |
| `tax_amount`    | `//*[local-name()='ICMS']//*[local-name()='vICMS']`    | ICMS auf den Transportdienst     |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']`     | Name des Frachtführers (transportadora) |
| `supplier_id`   | `//*[local-name()='emit']/*[local-name()='CNPJ']`      | CNPJ des Frachtführers           |
| `buyer_name`    | `//*[local-name()='dest']/*[local-name()='xNome']`     | Name des Empfängers (destinatário) |
| `buyer_id`      | `//*[local-name()='dest']/*[local-name()='CNPJ']`      | CNPJ des Empfängers              |

> CT-e enthält keine Positionstabelle – der Transportdienst ist eine einzelne Gebühr auf Dokumentebene.

## Klassifizierungsregel

DocBits erkennt BRAZIL-CT-E-Dokumente anhand von:

```
http://www.portalfiscal.inf.br/cte
```

im XML-Namensraum (Wurzelelement `<cteProc>`).

## Verwandte Seiten

* [BRAZIL NF-E](brazil-nfe.md)
* [BRAZIL NFC-E](brazil-nfce.md)
* [BRAZIL NFS-E](brazil-nfse.md)
* [Unterstützte elektronische Dokumente](./)
