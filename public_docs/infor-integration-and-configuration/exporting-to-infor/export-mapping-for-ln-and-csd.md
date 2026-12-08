# Mapeamentos de exportação para Infor LN e CSD

Use este guia para rever o próprio mapeamento. Escolha primeiro API de faturas LN ou a via ION/BOD acordada. Os exemplos são excertos estruturais incompletos, não configurações prontas a carregar.

## Mapeamento da API de faturas LN

A API usa ExternalInvoiceRegistration. Cada campo deve estar na lista da secção e ter uma atribuição. SF_ fornece um valor fixo; HF_ lê o cabeçalho DocBits. ITF_, IRF_ e ICF_ mapeiam impostos, recebimentos e custos. TF_ refere os dados da linha preparada.

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency

InvoiceTaxFields=TaxCode,TaxCountry,TaxBaseAmount,TaxAmount
ITF_TaxCode=TF_tax_code
ITF_TaxCountry=TF_tax_country
ITF_TaxBaseAmount=TF_net_amount
ITF_TaxAmount=TF_tax_amount

InvoiceReceipt=invoice_table
InvoiceReceiptFields=Order,OrderPosition,Receipt,ReceiptLine,InvoicedQuantity
IRF_Order=TF_purchase_order
IRF_OrderPosition=TF_line_number
IRF_Receipt=TF_delivery_number
IRF_ReceiptLine=TF_delivery_line
IRF_InvoicedQuantity=TF_quantity

InvoiceCost=cost_lines
InvoiceCostFields=LedgerAccount,Amount,Dimension1
ICF_LedgerAccount=TF_ledger_account
ICF_Amount=TF_amount
ICF_Dimension1=TF_dimension_1
```

Verifique empresa financeira, fornecedor, código/país/base/valor fiscal, referências completas de pedido/recebimento, contas e dimensões. Confirme líquido/bruto e notas de crédito. Não copie empresas e escolhas de valores de outra implementação sem revisão.

Os arquivos antigos podem conter TaxSummaryFields/TSF_. A via descrita usa InvoiceTaxFields/ITF_: trate o ficheiro antigo como origem de migração e verifique o payload fiscal. Um campo visível ou uma entrada HF_ fora de HeaderFields não comprova o envio.

## CSD e LN através de ION/BOD

O mapeamento BOD DocBits e a transformação ION de destino são separados. O DocBits envia Sync.CaptureDocument; a transformação acordada gera a mensagem aceite pelo ERP. Confirme a via SupplierInvoice CSD com a administração Infor. Os aliases abaixo são exemplos CaptureDocument, não um esquema de campos CSD.

```properties
Static_Fields=LogicalID
SFP_LogicalID=SyncCaptureDocumentType\\ApplicationArea\\Sender\\LogicalID
SFV_LogicalID=<DOCBITS_LOGICAL_ID>

Index_Fields=supplier_id,invoice_id,invoice_date,currency,total_amount
IF_COMMON_PATH=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField
IF_Elements=name,value
IFP_name=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Name
IFP_value=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Value
IF_supplier_id=SupplierID
IF_invoice_id=InvoiceNumber
IF_invoice_date=InvoiceDate
IF_currency=Currency
IF_total_amount=TotalAmount
```

### Acordar os campos de destino

Registe origem DocBits, alias/coluna de saída, XPath ou campo API exato de destino, tipo, obrigatoriedade e transformação. Verifique o pacote ION aprovado. Por exemplo:

| Origem DocBits | Alias ilustrativo | Significado a confirmar no destino |
| --- | --- | --- |
| supplier_id | SupplierID | Fornecedor existente na empresa de destino |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | Identidade da fatura e formato de data |
| currency / total_amount | Currency / TotalAmount | Moeda e significado do valor |
| purchase_order | PurchaseOrder | Referência completa do pedido |
| Linhas fiscais e contabilísticas | Colunas acordadas | Código/país/base/valor fiscal, contas e dimensões |

Para linhas use Tables, Table_COMMON_PATH, TableColumn_MappedFields/TCP_ e `TN_<table>_TC_<column>`. A transformação de destino determina os nomes; os aliases contabilísticos M3 não são automaticamente campos CSD. O guia BOD descreve tabelas e linhas contabilísticas.

O excerto não define uma fatura completa nem todo o mapeamento fiscal/de linhas e não é uma configuração cliente CSD pronta. Logical ID, empresa, credenciais e versões devem corresponder ao ambiente.

## Validar a saída real

Exporte faturas autorizadas fora de produção com pedido, sem pedido se necessário e com várias linhas fiscais se suportadas. Compare DocBits, XML, transformações e registo ERP ou rejeição. Verifique IDM se usado. Procure registos existentes antes de repetir. Guarde identificadores reais e mapeamentos de clientes em registos protegidos; partilhe exemplos neutros.

Para convenções e aceitação consulte: [Exemplo de mapeamento LN](ln/example-export-ln/README.md) · [Guia de mapeamento BOD](creating-a-bod-mapping-file.md) · [Lista de verificação](integration-checklist.md).
