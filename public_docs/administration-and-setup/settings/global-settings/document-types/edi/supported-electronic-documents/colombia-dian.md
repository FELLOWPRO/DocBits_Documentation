---
description: "Supporto per documenti elettronici colombiani DIAN in DocBits (Factura Electrónica, Documento Soporte)"
---

# 🇨🇴 Colombia DIAN

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** La voce di classificazione delle note di credito non ha un insieme di componenti di estrazione dedicato nello stato esaminato. Confermate la mappatura effettivamente utilizzata anziché dedurre il supporto dalla voce per le fatture. Panoramica del paese: [Colombia](colombia.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Colombia |
| **Tipi di documento** | Fattura (Factura Electrónica), Nota di credito (Nota de Crédito), Documento Soporte |
| **Formato** | XML (UBL 2.1) |
| **Standard** | DIAN 2.1 (Dirección de Impuestos y Aduanas Nacionales) |
| **Lingua/Paese** | `es_CO` |

Lo standard colombiano di fatturazione elettronica è regolamentato dalla **DIAN** (Dirección de Impuestos y Aduanas Nacionales). Si basa su UBL 2.1 con estensioni specifiche della DIAN (`sts:DianExtensions`). DocBits rileva i documenti Colombia DIAN tramite il namespace DIAN e li instrada in base alla `CustomizationID`:

| CustomizationID | Tipo di documento |
| --- | --- |
| 10 | Factura Electrónica de Venta (FACTURA ELECTRONICA) |
| 20 | Nota de Crédito (Nota di credito) |
| 91 | Nota de Crédito por devolución |
| 92 | Nota de Débito |
| DS | Documento Soporte (DOCUMENTO SOPORTE) |

L'identificatore DIAN (**NIT** — Número de Identificación Tributaria) utilizza `schemeID="31"` nell'elemento UBL `CompanyID`.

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

<figure><img src="../../../../../../.gitbook/assets/colombia-dian-preview.png" alt="Anteprima della Factura Electrónica Colombia DIAN in DocBits"><figcaption><p>Anteprima predefinita DocBits per una COLOMBIA FACTURA ELECTRONICA (CustomizationID 10)</p></figcaption></figure>

## Mappatura dei campi

Le tabelle mostrano dove DocBits legge ogni valore nel file XML (colonna XPath). Per la maggior parte dei lettori bastano la prima e l’ultima colonna: il campo DocBits e la relativa nota.

### Campi di testata

| Campo DocBits | Elemento XML sorgente | Note |
| --- | --- | --- |
| `invoice_id` | `cbc:ID` | Numero fattura con prefisso (es. `SETP990000001`) |
| `invoice_date` | `cbc:IssueDate` | Data di emissione (ISO 8601) |
| `due_date` | `cbc:DueDate` | Data di scadenza del pagamento |
| `currency` | `cbc:DocumentCurrencyCode` | Sempre `COP` (Peso colombiano) |
| `total_amount` | `cac:LegalMonetaryTotal/cbc:PayableAmount` | Importo totale IVA inclusa |
| `net_amount` | `cac:LegalMonetaryTotal/cbc:TaxExclusiveAmount` | Importo netto IVA esclusa |
| `tax_amount` | `cac:TaxTotal/cbc:TaxAmount` | Importo IVA totale (aliquota standard 19%) |
| `supplier_name` | `cac:AccountingSupplierParty//cbc:RegistrationName` | Ragione sociale del fornitore |
| `supplier_id` | `cac:AccountingSupplierParty//cbc:CompanyID` | NIT del fornitore (schemeID=31) |
| `buyer_name` | `cac:AccountingCustomerParty//cbc:RegistrationName` | Ragione sociale dell'acquirente |
| `buyer_id` | `cac:AccountingCustomerParty//cbc:CompanyID` | NIT dell'acquirente (schemeID=31) |

### Tabella delle righe articolo (`INVOICE_TABLE`)

Percorso riga: `cac:InvoiceLine` (o `cac:CreditNoteLine`)

| Colonna | Elemento XML sorgente | Note |
| --- | --- | --- |
| `POSITION` | `cbc:ID` | Numero di riga |
| `DESCRIPTION` | `cac:Item/cbc:Description` | Descrizione del prodotto o servizio |
| `QUANTITY` | `cbc:InvoicedQuantity` | Quantità con attributo codice unità |
| `UNIT_PRICE` | `cac:Price/cbc:PriceAmount` | Prezzo unitario IVA esclusa |
| `NET_AMOUNT` | `cbc:LineExtensionAmount` | Totale riga IVA esclusa |

## Regole di classificazione

DocBits rileva i documenti Colombia DIAN tramite la stringa del namespace DIAN:

| Tipo di documento elettronico | Schema |
| --- | --- |
| COLOMBIA FACTURA ELECTRONICA | `http://www.dian.gov.co/contratos/facturaelectronica/v1/Structures` + `DianExtensions` |
| COLOMBIA DOCUMENTO SOPORTE | `http://www.dian.gov.co/contratos/facturaelectronica/v1/Structures` + `CustomizationID=DS` |

L'elemento radice è `<Invoice>` (UBL 2.1) per le fatture e `<CreditNote>` per le note di credito. Tutti i documenti includono un blocco `<sts:DianExtensions>` con i dati di autorizzazione DIAN (`InvoiceAuthorization`, UUID `CUFE`/`CUDE`, codice QR).

## Correlati

* [Formati eDocs, versioni e guide per paese](README.md)
* [Documenti elettronici supportati](./)
