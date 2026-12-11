# Visão geral do XRechnung

[Validar faturas eletrónicas com as regras da KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

## Introdução

O XRechnung é um padrão alemão de faturamento eletrônico para a administração pública. Baseia-se na norma europeia EN 16931 e existe em duas sintaxes técnicas: **UBL** (Universal Business Language) e **CII** (Cross Industry Invoice). O DocBits lê faturas XRechnung, extrai os seus dados estruturados para campos do DocBits e pode exportar o resultado para sistemas Infor. As versões e os limites exatos por país estão listados nos guias por país abaixo.

## Versões do XRechnung nesta documentação

| Versão | Sintaxe | Mapeamento de campos | Exportação de exemplo |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [Mapeamento de campos CII](versions/xrechnung-3-0.md) | [Exemplo UBL](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | não documentado separadamente | [Exemplo](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [Mapeamento de campos CII](versions/xrechnung-3-0.md) | [Exemplos](../e-invoice-examples/README.md) |
| 2.2, 2.3 | UBL | não documentado separadamente | [Exemplos](../e-invoice-examples/README.md) |
| 3.0, 3.0.1, 3.0.2 | CII | [Mapeamento de campos CII](versions/xrechnung-3-0.md) | [Exemplos](../e-invoice-examples/README.md) |

A página de mapeamento de campos cobre a sintaxe CII das versões 1.2, 2.1, 3.0, 3.0.1 e 3.0.2. Os arquivos de exemplo na página [Exemplos de e-faturas](../e-invoice-examples/README.md) são UBL (mais um exemplo de Cross Industry Invoice).

## Fluxo de dados

1. **Extração**: o DocBits interpreta o XML de acordo com a versão e a sintaxe do XRechnung (CII ou UBL).
2. **Mapeamento de campos**: os valores extraídos são mapeados para os campos padrão do DocBits.
3. **Alinhamento com o ERP**: os campos do DocBits são mapeados para os campos da mensagem de fatura de fornecedor da Infor (o BOD `SyncSupplierInvoice`, um documento de negócio XML definido pela Infor).
4. **Exportação**: os dados mapeados são exportados para o sistema Infor.

## Padrões por trás do mapeamento

* **UN/CEFACT CII**: a base da estrutura XML CII do XRechnung.
* **OAGIS**: o padrão no qual os BODs da Infor se baseiam.
* **EN 16931**: a norma europeia de faturamento eletrônico.

## Páginas relacionadas

* [Configurar o XRechnung](configuration.md): os arquivos que um administrador mantém.
* [Visualização padrão](standard-preview.md): a apresentação legível de um XRechnung.
* [Exemplos de e-faturas](../e-invoice-examples/README.md).
* [Formatos, versões e guias por país para eDocs](../supported-electronic-documents/README.md).
