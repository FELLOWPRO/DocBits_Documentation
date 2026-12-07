# Mapeamento do XRechnung no DocBits

Esta página mostra quais elementos do XRechnung o DocBits lê para quais campos do DocBits na configuração padrão. Use-a para verificar por que um valor está ausente ou errado em uma fatura XRechnung e para decidir se é necessário alterar o mapeamento. Para a administração de E-Doc em si (Transformation, Preview, Extraction Paths), consulte [Configuração do XRechnung](../configuration.md).

**Onde encontrar:** **Configurações → Processamento de documentos → Tipos de documentos → Fatura → E-Doc** e, em seguida, abra o formato XRECHNUNG da sua versão em **Alemanha**. A etapa **Extraction Paths** contém este mapeamento: o lado esquerdo é o ID do campo do DocBits e o lado direito é o caminho no XML transformado.

## Como funciona o mapeamento

O XRechnung existe em duas sintaxes XML: **CII** (Cross Industry Invoice) e **UBL** (Universal Business Language). O DocBits suporta ambas em todas as versões listadas (veja o [guia da Alemanha](../../supported-electronic-documents/germany.md)). A Transformation padrão converte o XML recebido em uma estrutura que os Extraction Paths leem. Após a extração, os valores passam pela validação e, a partir daí, seguem para a exportação para o seu ERP (por exemplo, Infor ERP / SAP).

* **Tipos de documento:** fatura e nota de crédito usam o mesmo mapeamento; veja abaixo como o DocBits as distingue.
* **IDs de campo:** os nomes dos campos nas tabelas são os IDs de campo do DocBits da configuração padrão. Se você renomeou ou adicionou campos, verifique os IDs em **Configurações → Processamento de documentos → Tipos de documentos → Fatura → Campos**.
* **O que não está listado não é preenchido:** os campos do DocBits que não aparecem nas tabelas abaixo (por exemplo, `due_date`, `charges`, `payment_method` ou os campos personalizados) não são preenchidos a partir do XRechnung na configuração padrão. Você pode adicioná-los em um rascunho dos Extraction Paths.

## Como a fatura e a nota de crédito são distinguidas

O DocBits não lê `invoice_type` com uma simples consulta de caminho. A Transformation padrão substitui o código numérico UN/CEFACT 1001 no elemento `TypeCode` de origem por um rótulo legível:

| `TypeCode` de origem | Significado UNCL 1001 | `invoice_type` do DocBits |
|---|---|---|
| `381` | Nota de crédito | **Credit Note** |
| `261` | Nota de crédito de autofaturação | **Credit Note** |
| `380`, `383`, `384`, `386`, `389`, `325`, qualquer outro valor | Fatura / nota de débito / pró-forma etc. | **Invoice** |

A substituição ocorre em:

- **Variante CII**: `<ram:ExchangedDocument><ram:TypeCode>`
- **Variante UBL**: `<cbc:InvoiceTypeCode>` (perfil de fatura) ou `<cbc:CreditNoteTypeCode>` (perfil de nota de crédito)

`invoice_sub_type` não é definido para o XRechnung. Para o comportamento dos subtipos, consulte a [visão geral do ZUGFeRD](../../zugferd/README.md).

## Mapeamento CII: campos do cabeçalho

| Campo do DocBits | Elemento CII do XRechnung | Descrição |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | Número de identificação do fornecedor. |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | Nome do fornecedor. |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Primeira linha do endereço do fornecedor. |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Número de identificação fiscal do fornecedor. |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | Número de identificação da empresa. |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | Nome da empresa. |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Primeira linha do endereço da empresa. |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | Código postal da empresa. |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Número de IVA da empresa. |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | Número de identificação da fatura. |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | Data de emissão da fatura. |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | Data da entrega efetiva. |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | IBAN do fornecedor. |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | Descrição das condições de pagamento. |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Referência ao pedido de compra. |
| `currency` | `<ram:InvoiceCurrencyCode>` | Moeda usada na fatura. |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Valor líquido antes dos impostos. |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Valor do imposto. |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Alíquota de IVA aplicada. |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Valor líquido antes dos impostos. |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Valor do imposto. |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Alíquota de IVA aplicada. |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | Valor líquido total antes dos impostos. |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | Valor total do imposto. |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | Valor total da fatura. |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | Número de identificação do comprador. |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | Nome do comprador. |

## Mapeamento CII: linhas da fatura

Os campos de linha preenchem as colunas da tabela da fatura.

| Campo do DocBits | Elemento CII do XRechnung | Descrição |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | Número da posição da linha na fatura. |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Referência do pedido de compra. |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | Número do item atribuído pelo vendedor. |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | Número de item global atribuído pelo fornecedor. |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | Descrição do item. |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | Quantidade de itens faturados. |
| `UNIT` | `<ram:BilledQuantity>unitCode` | Unidade de medida da quantidade. |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | Preço unitário do item. |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Alíquota de IVA aplicada ao item da linha. |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | Valor total do item da linha. |

## Mapeamento UBL

As variantes UBL do XRechnung são suportadas para visualização, extração de campos e transformação (veja as páginas de versão no [guia da Alemanha](../../supported-electronic-documents/germany.md)). Os seus elementos são diferentes dos elementos CII acima (por exemplo, `cac:AccountingSupplierParty` em vez de `ram:SellerTradeParty`). O mapeamento campo a campo do UBL faz parte dos Extraction Paths de cada formato UBL em E-Doc; abra-o lá para ver os caminhos exatos da sua versão.

## Regras efetivas e ativação

Se uma nota de crédito eletrônica aparecer como fatura, siga o [guia de resolução de problemas de classificação](../../credit-note-recognized-as-invoice.md). Ele cobre a origem efetiva personalizada/padrão, os códigos de tipo, os Extraction Paths e a ativação segura. As alterações são salvas primeiro como rascunho; teste o rascunho com um documento representativo e ative-o com a marca de verificação.
