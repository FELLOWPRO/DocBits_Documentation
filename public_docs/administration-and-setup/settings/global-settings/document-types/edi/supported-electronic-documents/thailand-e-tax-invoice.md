---
description: Suporte para documentos eletrônicos THAILAND E-TAX INVOICE no DocBits
---

# 🇹🇭 THAILAND E-TAX INVOICE

Use esta página quando fornecedores tailandeses enviarem faturas e-Tax. O DocBits lê o XML estruturado, que também pode estar incorporado em um arquivo PDF/A-3, e o utiliza para a visualização e para os campos da fatura.

{% hint style="info" %}
O DocBits lê os dados XML. A verificação da assinatura digital e a entrega ao Revenue Department não fazem parte da leitura do arquivo e exigem verificações separadas. Guarde o XML original ou o PDF com o XML incorporado.
{% endhint %}

| Propriedade          | Valor                                          |
| -------------------- | ---------------------------------------------- |
| **País / Região**    | Tailândia                                      |
| **Tipos de documento** | Fatura fiscal, Recibo                        |
| **Formato**          | XML (incorporado em PDF/A-3)                   |
| **Padrão**           | e-Tax Invoice & e-Receipt (Revenue Department) |

O Thailand e-Tax Invoice é o padrão de fatura fiscal e recibo eletrônicos regulamentado pelo Revenue Department. Usa um formato híbrido semelhante ao ZUGFeRD, incorporando dados XML estruturados em um documento PDF/A-3. O sistema exige assinatura digital com um certificado emitido por uma autoridade certificadora (CA) tailandesa.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `THAILAND E-TAX INVOICE`). Para faturas, estão disponíveis classificação, transformação, visualização e caminhos de extração. O [guia da Tailândia](thailand.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito por meio do mapeamento de fatura; por isso, teste uma nota de crédito representativa antes de depender disso.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="Visualização de Thailand e-Tax Invoice no DocBits"><figcaption><p>Visualização padrão do DocBits para uma Thailand e-Tax Invoice</p></figcaption></figure>

## Veja também

* [Documentos eletrônicos suportados](./)
* [Guia da Tailândia](thailand.md)
