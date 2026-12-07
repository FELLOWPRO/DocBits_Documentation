---
description: Suporte para o documento eletrônico MYINVOIS no DocBits
---

# 🇲🇾 MYINVOIS

Utilize esta página quando fornecedores malaios enviarem documentos MyInvois como UBL 2.1 XML. O DocBits lê o XML e preenche os campos da fatura a partir dele.

{% hint style="info" %}
O DocBits lê o caminho XML deste formato. A plataforma nacional também aceita JSON, mas isso não significa que a importação JSON esteja disponível neste mapeamento do DocBits. Ler um ficheiro não submete nada à LHDN, e um ficheiro lido com êxito não é prova de que a LHDN o aceitou.
{% endhint %}

| Propriedade          | Valor                                                 |
| -------------------- | ----------------------------------------------------- |
| **País / Região**    | Malásia                                               |
| **Tipos de documento** | Fatura, Nota de crédito, Nota de débito, Autofatura |
| **Formato**          | UBL 2.1 XML                                    |
| **Padrão**           | MyInvois (LHDN - Lembaga Hasil Dalam Negeri)          |

O MyInvois é o sistema de faturação eletrónica da Malásia, operado pela Autoridade Tributária (LHDN). Exige que as faturas sejam submetidas ao portal MyInvois para validação, onde recebem um identificador único. O sistema utiliza UBL 2.1; consulte os anúncios da LHDN para saber as datas de implementação em vigor para a dimensão da sua empresa.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato dedicada para esta norma (designação exata: `MYINVOIS`). As faturas e as notas de crédito têm, cada uma, a sua própria entrada de regra, com classificação, transformação, pré-visualização e extraction paths. O [guia da Malásia](malaysia.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="Pré-visualização de uma fatura MyInvois no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Malaysia MyInvois</p></figcaption></figure>

## Relacionados

* [Documentos eletrónicos suportados](./)
* [Guia da Malásia](malaysia.md)
