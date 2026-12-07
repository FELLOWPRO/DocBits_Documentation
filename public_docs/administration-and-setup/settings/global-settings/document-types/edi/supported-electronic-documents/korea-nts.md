---
description: Suporte para o documento eletrônico KOREA NTS no DocBits
---

# 🇰🇷 KOREA NTS

Utilize esta página quando receber documentos fiscais coreanos na estrutura XML do Serviço Nacional de Impostos (NTS). O DocBits lê o XML como dados estruturados e utiliza-o para a pré-visualização e para os campos da fatura.

{% hint style="info" %}
O DocBits lê o ficheiro, mostra-o na pré-visualização e preenche os campos da fatura. Não submete nada à plataforma fiscal coreana, e um ficheiro lido com êxito não é prova de que a plataforma fiscal coreana o aceitou. Korea NTS e [Korea E-Tax Invoice](korea-e-tax-invoice.md) são entradas separadas, sem número de edição; por isso, compare a estrutura XML do seu ficheiro com a entrada.
{% endhint %}

| Propriedade          | Valor                                  |
| -------------------- | -------------------------------------- |
| **País / Região**    | Coreia do Sul                          |
| **Tipos de documento** | Fatura fiscal, Recibo de caixa       |
| **Formato**          | XML                                    |
| **Padrão**           | NTS (Serviço Nacional de Impostos)     |

O Korea NTS refere-se ao sistema mais amplo de documentos eletrônicos do Serviço Nacional de Impostos, que abrange faturas fiscais, recibos de caixa e outros documentos fiscais. O DocBits processa os documentos NTS e extrai todos os campos padrão, incluindo os números de registro comercial, os valores de fornecimento e os montantes de imposto.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato dedicada para esta norma (designação exata: `KOREA NTS`). Para faturas estão disponíveis classificação, transformação, pré-visualização e extraction paths. O [guia da Coreia do Sul](korea.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* A entrada não tem número de edição. Faça corresponder a estrutura XML real do seu ficheiro e teste documentos representativos.

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Pré-visualização de uma fatura Korea NTS no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Korea NTS</p></figcaption></figure>

## Relacionados

* [Documentos eletrónicos suportados](./)
* [Guia da Coreia do Sul](korea.md)
* [Korea E-Tax Invoice](korea-e-tax-invoice.md)
