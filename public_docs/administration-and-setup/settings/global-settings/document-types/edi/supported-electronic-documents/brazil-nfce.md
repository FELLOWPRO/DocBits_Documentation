---
description: Unterstützung für das elektronische Dokument BRAZIL NFC-E in DocBits
---

# 🇧🇷 BRAZIL NFC-E

<!-- edocs-country-scope -->

{% hint style="info" %}
**Bevor Sie sich auf dieses Format verlassen.** Brasilien hat mehrere Dokumentfamilien mit unterschiedlichen Schemata: NF-e (Waren, Modell 55), NFC-e (Einzelhandel, Modell 65), CT-e (Transport, Modell 57) und NFS-e (Dienstleistungen). Wählen Sie die Seite, die zum Modellcode oder Namespace Ihrer Datei passt. Länderübersicht: [Brasilien](brazil.md).
{% endhint %}

| Eigenschaft | Wert |
|-------------|------|
| **Land / Region** | Brasilien |
| **Dokumenttypen** | Verbraucherrechnung (Nota Fiscal de Consumidor Eletrônica) |
| **Format** | XML |
| **Standard** | NFC-e 4.0 (Einzelhandels-/Point-of-Sale-Verbraucherrechnung) |
| **Locale** | `pt_BR` |

NFC-e (Nota Fiscal de Consumidor Eletrônica, `<mod>65</mod>`) ist die brasilianische elektronische Rechnung für Einzelhandelsverkäufe an Endverbraucher. Sie teilt das NF-e XML-Schema, verwendet jedoch den Modellcode 65. NFC-e Dokumente enthalten in der Regel eine CPF (individuelle Steuernummer) für den Käufer anstelle einer CNPJ.

## Wo Sie es finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie den Dokumenttyp und öffnen Sie **E-Doc**. Dort sehen Sie die drei Schritte, die DocBits für dieses Format ausführt (Transformation, Extraction Paths, Preview). Siehe [Elektronische Dokumente und EDI-Konfiguration](../README.md).

## Was DocBits bietet

| Komponente | Status |
|------------|--------|
| Vorschau | ✅ Unterstützt |
| Feldextraktion | ✅ Unterstützt |
| Transformation | ✅ Unterstützt |

Dies sind die Schritte, die DocBits für dieses Format bietet. Sie bestätigen weder eine digitale Signatur noch die Annahme durch eine Steuerbehörde oder ein Netzwerk. Testen Sie vor dem Produktivbetrieb repräsentative Dateien Ihrer eigenen Geschäftspartner.

## Standard-Vorschau

<figure><img src="../../../../../../.gitbook/assets/brazil-nfe-preview.png" alt="Beispielvorschau einer brasilianischen NF-e in DocBits"><figcaption><p>Beispielvorschau einer brasilianischen NF-e. NFC-e verwendet dasselbe XML-Schema wie NF-e, daher stellt DocBits sie mit einem Layout derselben Art dar.</p></figcaption></figure>

## Feldzuordnung

Die Tabellen zeigen, wo DocBits jeden Wert in der XML-Datei liest (Spalte XPath). Die meisten Leser benötigen nur die erste und die letzte Spalte: das DocBits-Feld und seinen Hinweis.

### Kopfzeilenfelder

| DocBits-Feld | Quell-XPath | Hinweise |
|---|---|---|
| `invoice_id` | `//*[local-name()='ide']/*[local-name()='nNF']` | Nota-Fiscal-Nummer |
| `invoice_date` | `//*[local-name()='ide']/*[local-name()='dhEmi']` | ISO 8601 mit BRT-Offset |
| `currency` | Fest: `BRL` | Immer Brasilianischer Real |
| `total_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vNF']` | Gesamtwert der NFC-e |
| `net_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vProd']` | Zwischensumme der Produkte |
| `tax_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vICMS']` | ICMS-Steuergesamtbetrag |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']` | Name des Einzelhändlers |
| `supplier_id` | `//*[local-name()='emit']/*[local-name()='CNPJ']` oder `CPF` | CNPJ oder CPF |
| `buyer_name` | `//*[local-name()='dest']/*[local-name()='xNome']` | Name des Verbrauchers |
| `buyer_id` | `//*[local-name()='dest']/*[local-name()='CPF']` oder `CNPJ` | CPF (Einzelperson) oder CNPJ |

### Positionstabelle (`INVOICE_TABLE`)

Zeilenpfad: `//*[local-name()='det']`

| Spalte | Relativer XPath | Hinweise |
|---|---|---|
| `POSITION` | `@nItem` | Positionsfolgenummer |
| `ITEM_CODE` | `*[local-name()='prod']/*[local-name()='cProd']` | Produktcode |
| `DESCRIPTION` | `*[local-name()='prod']/*[local-name()='xProd']` | Produktbeschreibung |
| `NCM_CODE` | `*[local-name()='prod']/*[local-name()='NCM']` | NCM-Zollklassifizierung |
| `CFOP_CODE` | `*[local-name()='prod']/*[local-name()='CFOP']` | Fiskalischer Vorgangscode |
| `UNIT` | `*[local-name()='prod']/*[local-name()='uCom']` | Maßeinheit |
| `QUANTITY` | `*[local-name()='prod']/*[local-name()='qCom']` | Handelsmenge |
| `UNIT_PRICE` | `*[local-name()='prod']/*[local-name()='vUnCom']` | Einzelpreis |
| `TOTAL_AMOUNT` | `*[local-name()='prod']/*[local-name()='vProd']` | Zeilensumme |
| `ICMS_AMOUNT` | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='vICMS']` | ICMS-Steuer pro Position |
| `VAT_RATE` | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='pICMS']` | ICMS-Satz (%) |

## Klassifizierungsregel
DocBits erkennt BRAZIL NFC-E über `<mod>65</mod>` innerhalb des Namensraums `http://www.portalfiscal.inf.br/nfe`.

## Verwandte Dokumente
- [BRAZIL NF-E](brazil-nfe.md)
- [BRAZIL CT-E](brazil-cte.md)
- [BRAZIL NFS-E](brazil-nfse.md)
- [Unterstützte elektronische Dokumente](./)
