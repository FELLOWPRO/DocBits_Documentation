---
description: Suporte para o documento eletrónico PARAGUAY SIFEN no DocBits (DTE, SIFEN e SIFEN 150)
---

# 🇵🇾 PARAGUAY SIFEN

Utilize esta página quando fornecedores paraguaios enviarem faturas eletrónicas como XML. O DocBits lê o XML e utiliza-o para a pré-visualização e para os campos da fatura. Esta página abrange as entradas DTE, SIFEN e SIFEN 150.

{% hint style="info" %}
As três entradas não são intermutáveis; por isso, verifique qual delas corresponde ao seu ficheiro. Ler um ficheiro não submete nada ao SIFEN, e um ficheiro lido com êxito não é prova de que o SIFEN o aceitou.
{% endhint %}

| Propriedade          | Valor                                                         |
| -------------------- | ------------------------------------------------------------- |
| **País / Região**    | Paraguai                                                      |
| **Tipos de documento** | Fatura, Nota de crédito, Nota de débito, Retenção           |
| **Formato**          | XML                                                           |
| **Padrão**           | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) / DTE (Documento Tributario Electrónico) |

O SIFEN é o sistema nacional integrado de faturação eletrónica do Paraguai, operado pela SET.

## Entradas e versões

| Designação exata do formato | Significado | Tipos de documento |
| --- | --- | --- |
| `PARAGUAY DTE` | Documento tributário eletrónico paraguaio (DTE), regulamentado pela Subsecretaría de Estado de Tributación (SET). Abrange faturas e notas de crédito eletrónicas, com identificação fiscal por RUC e categorias de imposto. | Fatura, nota de crédito |
| `PARAGUAY SIFEN` | O SIFEN é o sistema nacional integrado de faturação eletrónica operado pela SET. Os documentos eletrónicos são submetidos ao SIFEN para validação e recebem um código de controlo único (CDC). | Fatura, nota de crédito, nota de débito, retenção |
| `PARAGUAY SIFEN 150` | Versão de esquema 150 do SIFEN, com regras de validação e requisitos de campos atualizados. | Fatura, nota de crédito |

## Como o DocBits trata este formato

Para faturas, cada entrada tem classificação, transformação, pré-visualização e extraction paths. O [guia do Paraguai](paraguay.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* Notas de crédito: para `PARAGUAY DTE` e `PARAGUAY SIFEN`, a lista de regras só tem uma entrada de classificação para notas de crédito, e `PARAGUAY SIFEN 150` não tem nenhuma. Não foi comunicado nenhum componente dedicado de transformação, pré-visualização ou extração para notas de crédito. Pode aplicar-se um mapeamento partilhado ou de recurso; por isso, teste uma nota de crédito representativa antes de depender dela.

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Pré-visualização de uma fatura Paraguay SIFEN no DocBits"><figcaption><p>Pré-visualização padrão do DocBits de uma fatura Paraguay SIFEN</p></figcaption></figure>

## Relacionados

* [Documentos eletrónicos suportados](./)
* [Guia do Paraguai](paraguay.md)
