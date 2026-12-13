# Configuração LN

Escolha primeiro a interface acordada para o ambiente LN. Os mapeamentos API e BOD são diferentes.

| Via | Seleção DocBits | Ficheiros |
| --- | --- | --- |
| API de faturas LN | **Infor IDM + LN** | Credenciais ION, mapeamento IDM e mapeamento LN para `ExternalInvoiceRegistration`. |
| ION/BOD | **Infor ION** ou **Infor IDM + ION BOD** | Credenciais ION e mapeamento BOD; mapeamento IDM se incluído. |

A via API LN não exige a cadeia de transformações BOD abaixo.

## Preparação

Confirme ambiente, empresas financeira/logística, organização/suborganização, fornecedor existente e campos exigidos. Obtenha o [endpoint](../creating-an-ion-api-endpoint.md), as [credenciais ION](../creating-an-ion-api-file.md) e os mapeamentos aprovados. Não coloque o ficheiro `.ionapi` no Git, em exemplos ou capturas partilhadas.

## Fluxo ION/BOD

1. Importe e aprove o pacote em **ION Desk → Connect → Mappings**.
2. Crie ou selecione o connection point DocBits **IMS via API Gateway**. Use a Logical ID do ambiente e, em **ION API Client Id**, o valor `ci` do ficheiro autorizado.
3. Configure os documentos de saída em **Documents**. O fluxo `Sync.CaptureDocument` exige esse documento na origem.
4. Crie um **Document Flow** com DocBits, transformações e connection point LN da empresa correta.
5. Verifique entradas, saídas e subscriptions. Um desenho documentado segue `Sync.CaptureDocument → Load.SupplierInvoice → Process.SupplierInvoice`; nomes e passos exatos dependem do pacote aprovado.
6. Se existir retorno `Acknowledge.SupplierInvoice`, configure e teste o destinatário DocBits e a correlação. Não presuma um canal de retorno.
7. Valide os destinos com a administração Infor e ative o fluxo de teste.

## DocBits e mapeamento API

Em **Configurações → Processamento de documentos → Exportação**, crie ou edite a configuração, escolha documento/suborganização e **Infor** com o tipo acordado. Carregue os ficheiros da tabela e confirme ambiente e empresa antes de guardar.

O [exemplo LN](example-export-ln/README.md) descreve cabeçalhos, impostos, recebimentos e custos. Este excerto é parcial, não uma configuração para carregar:

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

Confira os impostos nos dados efetivamente enviados; veja [códigos fiscais LN](export-tax-codes-to-ln.md). Conclua a [lista de verificação](../integration-checklist.md) antes da produção. Esta configuração de faturas não cria fornecedores a partir do portal.

**Como verifico a configuração do LN?** · [Infor e exportação](../../../practice/50-cases.md#set-7)
