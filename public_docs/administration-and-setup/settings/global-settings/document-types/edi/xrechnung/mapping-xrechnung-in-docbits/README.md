# Mappatura di XRechnung in DocBits

Questa pagina mostra quali elementi di XRechnung DocBits legge in quali campi DocBits nella configurazione standard. Usala per verificare perché su una fattura XRechnung un valore manca o è errato e per decidere se occorre modificare la mappatura. Per l’amministrazione di E-Doc (Transformation, Preview, Extraction Paths) vedi [Configurazione di XRechnung](../configuration.md).

**Dove si trova:** **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc**, quindi apri il formato XRECHNUNG della tua versione sotto **Germania**. Il passaggio **Extraction Paths** contiene questa mappatura: a sinistra c’è l’ID del campo DocBits, a destra il percorso nell’XML trasformato.

## Come funziona la mappatura

XRechnung esiste in due sintassi XML: **CII** (Cross Industry Invoice) e **UBL** (Universal Business Language). DocBits supporta entrambe per tutte le versioni elencate (vedi la [guida Germania](../../supported-electronic-documents/germany.md)). La Transformation standard trasforma l’XML in arrivo in una struttura letta dagli Extraction Paths. Dopo l’estrazione i valori passano attraverso la validazione e, da lì, all’esportazione verso il tuo ERP (ad esempio Infor ERP / SAP).

* **Tipi di documento:** fattura e nota di credito usano la stessa mappatura; più avanti trovi come DocBits le distingue.
* **ID dei campi:** i nomi dei campi nelle tabelle sono gli ID dei campi DocBits della configurazione standard. Se hai rinominato o aggiunto campi, controlla gli ID in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → Campi**.
* **Non elencato significa non compilato:** i campi DocBits che non compaiono nelle tabelle seguenti (ad esempio `due_date`, `charges`, `payment_method` o i campi personalizzati) non vengono compilati da XRechnung nella configurazione standard. Puoi aggiungerli in una bozza degli Extraction Paths.

## Come si distinguono fattura e nota di credito

DocBits non legge `invoice_type` con una semplice ricerca di percorso. La Transformation predefinita sostituisce il codice numerico UN/CEFACT 1001 nell’elemento sorgente `TypeCode` con un’etichetta leggibile:

| `TypeCode` sorgente | Significato UNCL 1001 | `invoice_type` in DocBits |
|---|---|---|
| `381` | Nota di credito | **Credit Note** |
| `261` | Nota di credito autofatturata | **Credit Note** |
| `380`, `383`, `384`, `386`, `389`, `325`, qualsiasi altro valore | Fattura / nota di debito / proforma / ecc. | **Invoice** |

La sostituzione avviene su:

- **Variante CII**: `<ram:ExchangedDocument><ram:TypeCode>`
- **Variante UBL**: `<cbc:InvoiceTypeCode>` (profilo fattura) oppure `<cbc:CreditNoteTypeCode>` (profilo nota di credito)

`invoice_sub_type` non viene impostato per XRechnung. Per il comportamento dei sottotipi vedi la [panoramica ZUGFeRD](../../zugferd/README.md).

## Mappatura CII: campi di intestazione

| Campo DocBits | Elemento XRechnung CII | Descrizione |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | Numero di identificazione del fornitore. |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | Nome del fornitore. |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Prima riga dell’indirizzo del fornitore. |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Codice fiscale / partita IVA del fornitore. |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | Numero di identificazione dell’azienda. |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | Nome dell’azienda. |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Prima riga dell’indirizzo dell’azienda. |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | CAP dell’azienda. |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Partita IVA dell’azienda. |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | Numero di identificazione della fattura. |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | Data di emissione della fattura. |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | Data effettiva di consegna. |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | IBAN del fornitore. |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | Descrizione delle condizioni di pagamento. |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Riferimento all’ordine di acquisto. |
| `currency` | `<ram:InvoiceCurrencyCode>` | Valuta utilizzata nella fattura. |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Importo netto al netto delle imposte. |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Importo dell’imposta. |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Aliquota IVA applicata. |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Importo netto al netto delle imposte. |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Importo dell’imposta. |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Aliquota IVA applicata. |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | Importo netto totale al netto delle imposte. |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | Importo totale delle imposte. |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | Importo totale della fattura. |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | Numero di identificazione dell’acquirente. |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | Nome dell’acquirente. |

## Mappatura CII: righe della fattura

I campi di riga compilano le colonne della tabella della fattura.

| Campo DocBits | Elemento XRechnung CII | Descrizione |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | Numero di posizione della riga nella fattura. |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Riferimento all’ordine di acquisto. |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | Numero articolo assegnato dal venditore. |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | Numero articolo globale assegnato dal fornitore. |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | Descrizione dell’articolo. |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | Quantità di articoli fatturati. |
| `UNIT` | `<ram:BilledQuantity>unitCode` | Unità di misura della quantità. |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | Prezzo unitario dell’articolo. |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Aliquota IVA applicata alla riga. |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | Importo totale della riga. |

## Mappatura UBL

Le varianti UBL di XRechnung sono supportate per anteprima, estrazione dei campi e transformation (vedi le pagine delle versioni nella [guida Germania](../../supported-electronic-documents/germany.md)). I loro elementi sono diversi da quelli CII sopra (ad esempio `cac:AccountingSupplierParty` invece di `ram:SellerTradeParty`). La mappatura UBL campo per campo fa parte degli Extraction Paths di ciascun formato UBL in E-Doc; aprila lì per vedere i percorsi esatti della tua versione.

## Regole effettivamente utilizzate e attivazione

Se una nota di credito elettronica compare come Fattura, segui la [guida alla diagnosi della classificazione](../../credit-note-recognized-as-invoice.md). Descrive la sorgente personalizzata o predefinita effettivamente utilizzata, i codici del tipo, gli Extraction Paths e l’attivazione in sicurezza. Le modifiche vengono salvate prima come bozza; prova la bozza con un documento rappresentativo e attivala con il segno di spunta.
