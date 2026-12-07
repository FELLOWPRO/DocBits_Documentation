---
description: Suporte para documentos eletrônicos TAIWAN EGUI no DocBits
---

# 🇹🇼 TAIWAN EGUI

Use esta página quando receber Faturas Uniformes Governamentais de Taiwan (eGUI) em XML. O DocBits lê o XML e o utiliza para a visualização e para os campos da fatura.

{% hint style="info" %}
A entrada cobre o eGUI como uma única família, sem número de versão. Verifique o esquema XML real do seu arquivo e teste faturas eletrônicas representativas.
{% endhint %}

| Propriedade          | Valor                                        |
| -------------------- | -------------------------------------------- |
| **País / Região**    | Taiwan                                       |
| **Tipos de documento** | Fatura (Fatura uniforme), Nota de crédito  |
| **Formato**          | XML                                          |
| **Padrão**           | eGUI (Electronic Government Uniform Invoice) |

O Taiwan eGUI é o sistema eletrônico de Fatura Uniforme Governamental (Government Uniform Invoice) operado pelo Ministério das Finanças. É um padrão obrigatório de faturamento eletrônico para todas as transações comerciais em Taiwan, com as faturas armazenadas na plataforma do governo e identificadas por um formato de número de fatura exclusivo.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `TAIWAN EGUI`). Para faturas, estão disponíveis classificação, transformação, visualização e caminhos de extração. O [guia de Taiwan](taiwan.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito por meio do mapeamento de fatura; por isso, teste uma nota de crédito representativa antes de depender disso.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="Visualização de fatura Taiwan eGUI no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Taiwan eGUI</p></figcaption></figure>

## Veja também

* [Documentos eletrônicos suportados](./)
* [Guia de Taiwan](taiwan.md)
