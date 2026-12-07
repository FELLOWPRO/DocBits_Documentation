---
description: Suporte para o documento eletrónico KSEF no DocBits (genérico, FA2 e FA3)
---

# 🇵🇱 KSEF

Utilize esta página quando fornecedores polacos enviarem faturas como XML KSeF. O DocBits lê o XML e utiliza-o para a pré-visualização e para os campos da fatura. Esta página abrange a entrada KSeF genérica e as versões de esquema FA(2) e FA(3).

{% hint style="info" %}
FA(2) e FA(3) utilizam estruturas diferentes; por isso, verifique qual o esquema que o seu ficheiro utiliza e teste a entrada correspondente. Ler um ficheiro não submete uma fatura ao KSeF, e um ficheiro lido com êxito não é prova de que o KSeF o aceitou.
{% endhint %}

| Propriedade          | Valor                                    |
| -------------------- | ---------------------------------------- |
| **País / Região**    | Polónia                                  |
| **Tipos de documento** | Fatura, Nota de crédito, Fatura retificativa |
| **Formato**          | XML                                      |
| **Padrão**           | KSeF (Krajowy System e-Faktur)           |

O KSeF é o Sistema Nacional de Faturação Eletrónica polaco, operado pelo Ministério das Finanças e utilizado pelas empresas polacas registadas para efeitos de IVA.

## Entradas e versões

| Designação exata do formato | Esquema | Tipos de documento |
| --- | --- | --- |
| `KSEF` | Entrada genérica | Fatura, nota de crédito, fatura retificativa |
| `KSEF FA2` | FA(2), a segunda versão do esquema. Define a estrutura XML das faturas estruturadas (faktury): dados do vendedor e do comprador, linhas, taxas de IVA e condições de pagamento. | Fatura, fatura retificativa |
| `KSEF FA3` | FA(3), a versão mais recente do esquema. Acrescenta tipos de documento adicionais, melhor tratamento das faturas retificativas e regras de validação atualizadas, alinhadas com a regulamentação polaca do IVA. | Fatura, fatura retificativa |

## Como o DocBits trata este formato

Cada entrada da tabela tem uma regra própria, com classificação, transformação, pré-visualização e extraction paths para faturas. O [guia da Polónia](poland.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* Teste faturas retificativas representativas do esquema que recebe (FA(2) ou FA(3)).

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="Pré-visualização de uma fatura KSeF FA(3) no DocBits"><figcaption><p>Pré-visualização padrão do DocBits de uma fatura polaca KSeF FA(3)</p></figcaption></figure>

## Relacionados

* [Documentos eletrónicos suportados](./)
* [Guia da Polónia](poland.md)
