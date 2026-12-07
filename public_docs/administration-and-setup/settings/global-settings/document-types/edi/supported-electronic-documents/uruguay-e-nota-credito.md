---
description: Suporte para documentos eletrônicos URUGUAY E-NOTA CREDITO no DocBits
---

# 🇺🇾 URUGUAY E-NOTA CREDITO

{% hint style="info" %}
Use esta entrada para notas de crédito emitidas no sistema CFE do Uruguai. Para a lista completa de formatos, versões e a verificação da configuração do Uruguai, consulte o guia do país: [Uruguai](uruguay.md).
{% endhint %}

| Propriedade          | Valor                              |
| -------------------- | ---------------------------------- |
| **País / Região**    | Uruguai                            |
| **Tipos de documento** | Nota de crédito (e-Nota de Crédito) |
| **Formato**          | XML                                |
| **Padrão**           | e-Nota de Crédito (CFE tipo 112)   |

A Uruguay e-Nota de Crédito é a nota de crédito eletrônica dentro do sistema CFE, identificada pelo código de tipo 112. É usada para ajustar ou cancelar e-Facturas emitidas anteriormente e deve fazer referência ao documento original.

## O que o DocBits faz com ele

O DocBits reconhece o documento como nota de crédito (classificação dedicada). A extração de campos, a transformação e a visualização usam os caminhos compartilhados de fatura; não há um conjunto separado de nota de crédito para esta designação. Antes de depender disso, verifique com um arquivo representativo se o mapeamento efetivo de fatura ou nota de crédito na sua organização produz os valores corretos (montantes, impostos, referência à e-Factura original). A entrada relacionada [URUGUAY CFE](uruguay-cfe.md) cobre a própria fatura.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="Visualização da e-Nota de Crédito do Uruguai (nota de crédito) no DocBits"><figcaption><p>Visualização padrão do DocBits para uma e-Nota de Crédito do Uruguai</p></figcaption></figure>

## Veja também

* [Guia do Uruguai](uruguay.md)
* [URUGUAY CFE](uruguay-cfe.md)
* [Documentos eletrônicos suportados](./)
