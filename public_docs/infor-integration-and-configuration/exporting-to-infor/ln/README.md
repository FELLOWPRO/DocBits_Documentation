# Integração com Infor LN

O DocBits pode importar fornecedores e pedidos do LN e exportar faturas para o LN. A gravação de fornecedores a partir do portal é uma integração separada.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-pt.png" alt="Esquema dos dados mestre para o DocBits, das faturas para LN ou CSD e da interface separada do portal de fornecedores."><figcaption><p>Esquema geral. Valide a interface acordada e o resultado no ambiente de destino.</p></figcaption></figure>

## Fluxos e pré-requisitos

Importe os dados existentes com o [guia de importação LN](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md), incluindo recebimentos quando necessários. Confirme ambiente, empresas financeira/logística, organização/suborganização DocBits e identificadores dos fornecedores. Verifique moeda, impostos, contas, dimensões e referências de pedido, linha e recebimento.

## Configurar faturas

1. Abra **Configurações → Processamento de documentos → Exportação** para o documento e a suborganização pretendidos.
2. Para a API LN, selecione **Infor IDM + LN**, com credenciais ION e mapeamentos IDM e LN. A operação é `ExternalInvoiceRegistration`; veja o [exemplo de mapeamento](example-export-ln/README.md).
3. Para BOD, use **Infor ION** ou **Infor IDM + ION BOD**, com mapeamento BOD e fluxo de receção LN aprovados. Veja [Configuração LN](ln-configuration.md).
4. Reveja e guarde. Teste uma fatura fora de produção e verifique DocBits, ION/IDM quando usados e LN.

Um mapeamento de API LN não é um mapeamento BOD. A [lista de verificação](../integration-checklist.md) cobre campos, testes e diagnóstico. Para HTTP 500, consulte o [guia de erros LN](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md).

## Portal de fornecedores

Exportar uma fatura não cria o fornecedor. O modelo M3 chama programas como `CRS620MI`; alterar o URL não o transforma numa interface LN. Veja [Portal de fornecedores e Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

[Mapeamentos de exportação para Infor LN e CSD](../export-mapping-for-ln-and-csd.md)
