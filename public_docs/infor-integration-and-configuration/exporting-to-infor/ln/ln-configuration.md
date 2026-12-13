# Configurazione LN

Scegliere l’interfaccia concordata per l’ambiente LN. I mapping API e BOD sono diversi.

| Percorso | Selezione DocBits | File |
| --- | --- | --- |
| API fatture LN | **Infor IDM + LN** | Credenziali ION, mapping IDM e mapping LN per `ExternalInvoiceRegistration`. |
| ION/BOD | **Infor ION** o **Infor IDM + ION BOD** | Credenziali ION e mapping BOD; mapping IDM se incluso. |

Il percorso API LN non richiede la catena di trasformazioni BOD seguente.

## Preparazione

Confermare ambiente, società finanziaria/logistica, organizzazione/sotto-organizzazione, fornitore esistente e campi richiesti. Ottenere [endpoint](../creating-an-ion-api-endpoint.md), [credenziali ION](../creating-an-ion-api-file.md) e mapping approvati. Non inserire il file `.ionapi` in Git, esempi o schermate condivise.

## Flusso ION/BOD

1. Importare e approvare il pacchetto in **ION Desk → Connect → Mappings**.
2. Creare o scegliere il connection point DocBits **IMS via API Gateway**. Usare la Logical ID dell’ambiente e, per **ION API Client Id**, il valore `ci` del file autorizzato.
3. Configurare i documenti in uscita in **Documents**. Il flusso `Sync.CaptureDocument` richiede tale documento all’origine.
4. Creare un **Document Flow** con DocBits, trasformazioni e connection point LN della società corretta.
5. Verificare ingressi, uscite e subscription. Un disegno documentato segue `Sync.CaptureDocument → Load.SupplierInvoice → Process.SupplierInvoice`; nomi e passaggi effettivi dipendono dal pacchetto approvato.
6. Se ritorna `Acknowledge.SupplierInvoice`, configurare e testare destinatario DocBits e correlazione. Non presumere un canale di ritorno.
7. Verificare le destinazioni con l’amministrazione Infor e attivare il flusso di test.

## DocBits e mapping API

In **Impostazioni → Elaborazione documenti → Esportazione**, creare o modificare la configurazione, scegliere documento/sotto-organizzazione e **Infor** con il tipo concordato. Caricare i file della tabella e verificare ambiente e società prima di salvare.

L’[esempio LN](example-export-ln/README.md) descrive intestazioni, imposte, ricevimenti e costi. Questo estratto è incompleto, non una configurazione da caricare:

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

Verificare le imposte nei dati effettivamente inviati; vedere [codici fiscali LN](export-tax-codes-to-ln.md). Completare la [checklist](../integration-checklist.md) prima della produzione. Questa configurazione delle fatture non crea fornitori dal portale.

**Come verifico la configurazione LN?** · [Infor ed esportazione](../../../practice/50-cases.md#set-7)
