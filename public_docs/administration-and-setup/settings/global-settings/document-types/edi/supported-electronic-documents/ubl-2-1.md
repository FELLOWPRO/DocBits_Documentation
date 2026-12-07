---
description: Suporte para documentos eletrônicos UBL 2.1 no DocBits
---

# UBL 2.1

Use esta página para arquivos UBL 2.1 genéricos que não pertencem a um padrão específico de um país. O DocBits lê o XML UBL e o utiliza para a visualização e para os campos do documento.

{% hint style="info" %}
O UBL 2.1 é uma sintaxe, não um perfil nacional. Se o seu arquivo trouxer um identificador de perfil nacional ou Peppol, use a entrada correspondente, como [Peppol BIS 3.0](peppol-bis-3-0.md), [OIOUBL 2.1](oioubl-2-1.md) ou [SI-UBL 2.0](si-ubl-2-0.md). Ler um arquivo não conecta você à rede Peppol; um ponto de acesso é uma conexão separada.
{% endhint %}

| Propriedade          | Valor                                                    |
| -------------------- | -------------------------------------------------------- |
| **País / Região**    | Internacional                                            |
| **Tipos de documento** | Fatura, Nota de crédito, Pedido, Aviso de expedição    |
| **Formato**          | UBL 2.1 XML                                              |
| **Padrão**           | OASIS UBL 2.1 (Universal Business Language)              |

O UBL 2.1 (Universal Business Language) é o padrão aberto da OASIS para documentos comerciais. Serve de base para muitos padrões nacionais de faturamento eletrônico, incluindo Peppol BIS, XRechnung (variante UBL), OIOUBL e SI-UBL. O DocBits processa faturas UBL 2.1 genéricas que não correspondem a nenhum padrão específico de um país.

Existem as seguintes entradas para o UBL 2.1:

| Designação exata do formato | Tipo de documento                 |
| --------------------------- | --------------------------------- |
| `UBL 2.1`                   | Fatura                            |
| `UBL 2.1 CREDITNOTE`        | Nota de crédito                   |
| `UBL 2.1 ORDER`             | Pedido de compra                  |
| `UBL 2.1 ORDER RESPONSE`    | Resposta ao pedido                |
| `UBL 2.1 DESPATCH ADVICE`   | Aviso de expedição (guia de remessa) |

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `UBL 2.1`). Existem entradas separadas para cada tipo de documento UBL (veja a tabela acima). O [guia Internacional](international.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="Visualização de fatura UBL 2.1 no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura UBL 2.1</p></figcaption></figure>

## Veja também

* [Documentos eletrônicos suportados](./)
* [Guia Internacional](international.md)
