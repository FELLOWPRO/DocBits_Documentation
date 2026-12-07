# Peppol BIS Billing 3.0

O Peppol BIS Billing 3.0 é o formato europeu de faturamento eletrônico usado na rede Peppol. Ele é uma fatura XML UBL que segue a norma europeia EN 16931. O DocBits lê essa fatura diretamente do XML, extrai os dados da fatura para os campos do DocBits e gera uma pré-visualização legível em PDF, de modo que nenhum dado precisa ser digitado ou reconhecido a partir de uma digitalização.

Use esta página para ver quais elementos Peppol o DocBits lê e onde você pode ajustá-los.

{% hint style="info" %}
O DocBits processa o **arquivo** da fatura Peppol. Receber arquivos da rede Peppol exige um access point ou outra forma de entregar o XML ao DocBits (por exemplo, e-mail ou upload); isso é uma integração separada. Consulte o [guia Internacional](../supported-electronic-documents/international.md).
{% endhint %}

## Onde encontrar

**Configurações → Processamento de documentos → Tipos de documentos → Fatura → E-Doc** e depois abra o formato **PEPPOL BIS 3.0** (listado em Internacional). O formato tem as três etapas **Transformação**, **Caminhos de extração** e **Pré-visualização**; consulte [Documentos eletrônicos e configuração de EDI](../README.md) para ver como elas funcionam em conjunto.

* A Transformação deste formato e o seu mapeamento XML estão documentados em [Arquivo de transformação e mapeamento](transformation-file-and-mapping.md), incluindo o download do arquivo de Transformação padrão.
* Para alterar uma etapa, crie um rascunho com o ícone de lápis, teste-o com um documento representativo e ative-o com a marca de seleção.

## O que o DocBits lê

A configuração padrão cobre estas áreas da fatura Peppol:

| Área | Elemento UBL | Conteúdo |
| --- | --- | --- |
| Fornecedor | `cac:AccountingSupplierParty` | Endereço eletrônico (`cbc:EndpointID`), nome, número de registro legal (`cbc:CompanyID`), rua, cidade e código postal |
| Comprador | `cac:AccountingCustomerParty` | Endereço eletrônico, nome, número de registro legal, rua, cidade e código postal |
| Detalhes da fatura | `cbc:ID`, `cbc:IssueDate`, `cbc:DueDate`, `cbc:InvoiceTypeCode` | Número da fatura, data de emissão, data de vencimento e tipo da fatura |
| Linhas da fatura | `cac:InvoiceLine` | Número da linha, quantidade faturada, valor da linha, descrição, nome do item, número do item do fornecedor, preço por unidade e quantidade base |
| Instruções de pagamento | `cac:PaymentMeans` | Código da forma de pagamento (`cbc:PaymentMeansCode`) e identificador do pagamento (`cbc:PaymentID`) |
| Impostos | `cac:TaxTotal` | Valor total do imposto e os detalhes por subtotal de imposto (`cac:TaxSubtotal`) |

A Transformação mapeia cada um desses elementos para uma árvore XML estruturada, que os Caminhos de extração atribuem então aos campos e às colunas de tabela do DocBits. A lista completa de elementos está em [Arquivo de transformação e mapeamento](transformation-file-and-mapping.md).

## Pré-visualização

O DocBits gera um PDF a partir dos campos importados com um layout padrão, para que os usuários tenham um documento legível como referência. O layout é definido na etapa **Pré-visualização** do formato e pode ser ajustado ali.
