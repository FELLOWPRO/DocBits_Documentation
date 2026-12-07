---
description: "Supporto per i documenti elettronici China Fapiao (FAPIAO, E-FAPIAO, Fattura IVA generale, Fattura IVA speciale) in DocBits"
---

# 🇨🇳 China Fapiao

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** L’adattatore documentato usa lo spazio dei nomi XML urn:china:tax:fapiao:1.0. Non date per scontato che ogni file OFD nativo, PDF o esportazione della piattaforma fiscale rispetti quel contratto. Panoramica del paese: [Cina](china.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Cina |
| **Tipi di documento** | Fattura IVA generale (普通发票), fattura IVA speciale (专用发票), E-Fapiao |
| **Formato** | XML |
| **Standard** | Fapiao (发票), State Taxation Administration |
| **Locale** | `zh_CN` |

Il catalogo comprende Fapiao, E-Fapiao, General VAT Invoice e Special VAT Invoice.

| Valore fapiao_type | Tipo di documento |
| --- | --- |
| 普通发票 | General VAT Invoice (FAPIAO / GENERAL VAT INVOICE) |
| 专用发票 | Special VAT Invoice (SPECIAL VAT INVOICE) |
| 电子发票 | E-Fapiao (E-FAPIAO) |

## Dove trovarlo

Aprite **Impostazioni → Elaborazione Documenti → Tipi di documento**, selezionate il tipo di documento e aprite **E-Doc**. Qui vedete i tre passaggi che DocBits esegue per questo formato (Trasformazione, Percorsi di estrazione, Anteprima). Vedere [Documenti elettronici e configurazione EDI](../README.md).

## Cosa offre DocBits

| Componente           | Stato         |
| -------------------- | ------------- |
| Anteprima            | ✅ Supportato |
| Estrazione dei campi | ✅ Supportato |
| Trasformazione       | ✅ Supportato |

Questi sono i passaggi che DocBits offre per questo formato. Non certificano una firma digitale né l’accettazione da parte di un’autorità fiscale o di una rete. Prima della messa in produzione, provate file rappresentativi dei vostri partner commerciali.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/china-fapiao-preview.png" alt="Anteprima China Fapiao General VAT Invoice in DocBits"><figcaption><p>Anteprima predefinita DocBits per una China Fapiao General VAT Invoice (普通发票)</p></figcaption></figure>

## Mappatura dei campi

Le tabelle mostrano dove DocBits legge ogni valore nel file XML (colonna XPath). Per la maggior parte dei lettori bastano la prima e l’ultima colonna: il campo DocBits e la relativa nota.

### Campi di testata

| Campo DocBits | Elemento XML sorgente | Note |
| --- | --- | --- |
| `invoice_id` | `fapiao_head/fapiao_number` | Numero Fapiao — 8 cifre (发票号码) |
| `invoice_date` | `fapiao_head/issue_date` | Data di emissione (ISO 8601) |
| `currency` | Fisso: `CNY` | Sempre yuan renminbi cinese |
| `total_amount` | `total/total_with_tax` | Importo totale IVA inclusa (价税合计) |
| `net_amount` | `total/total_amount` | Importo netto IVA esclusa (金额) |
| `tax_amount` | `total/total_tax` | Importo IVA totale (税额) |
| `supplier_name` | `seller/name` | Nome dell'azienda venditrice (销售方名称) |
| `supplier_id` | `seller/taxpayer_id` | Codice fiscale del venditore — 18 caratteri (纳税人识别号) |
| `supplier_address` | `seller/address` | Indirizzo del venditore |
| `supplier_country` | Fisso: `CN` | Sempre Cina |
| `iban` | `seller/bank_account` | Numero di conto bancario del venditore |
| `buyer_name` | `buyer/name` | Nome dell'azienda acquirente (购买方名称) |
| `buyer_id` | `buyer/taxpayer_id` | Codice fiscale dell'acquirente (纳税人识别号) |
| `buyer_address` | `buyer/address` | Indirizzo dell'acquirente |
| `buyer_country` | Fisso: `CN` | Sempre Cina |

### Tabella delle righe articolo (`INVOICE_TABLE`)

Percorso della riga: `items/item`

| Colonna | Elemento XML sorgente | Note |
| --- | --- | --- |
| `POSITION` | `seq` | Numero di sequenza della riga |
| `DESCRIPTION` | `name` + `spec` | Descrizione e specifica dell'articolo (concatenate) |
| `QUANTITY` | `quantity` | Quantità |
| `UNIT` | `unit` | Unità di misura (es. 箱, 台, 项) |
| `UNIT_PRICE` | `unit_price` | Prezzo unitario IVA esclusa |
| `VAT_RATE` | `tax_rate` | Aliquota IVA in % (tipicamente 6%, 9% o 13%) |
| `VAT` | `tax_amount` | Importo IVA per riga |
| `NET_AMOUNT` | `amount` | Totale della riga IVA esclusa |

## Regole di classificazione

DocBits rileva i documenti China Fapiao confrontando il namespace XML e il `fapiao_type`:

| Tipo di documento elettronico | Modello |
| --- | --- |
| CHINA GENERAL VAT INVOICE | `urn:china:tax:fapiao:1.0` + `<fapiao_type>普通发票</fapiao_type>` |
| CHINA SPECIAL VAT INVOICE | `urn:china:tax:fapiao:1.0` + `<fapiao_type>专用发票</fapiao_type>` |
| CHINA E-FAPIAO | `urn:china:tax:fapiao:1.0` + `<fapiao_type>电子发票</fapiao_type>` |

L'elemento radice è `<fapiao>` con il namespace `urn:china:tax:fapiao:1.0`. La classificazione usa il principio **primo risultato vincente**, ordinato per lunghezza del modello (il più lungo prima).

## Correlati

* [Formati eDocs, versioni e guide per paese](README.md)
* [Documenti elettronici supportati](./)
