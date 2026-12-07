---
description: Suporte para o documento eletrônico MEXICO CFDI 4.0 no DocBits
---

# 🇲🇽 MEXICO CFDI 4.0

Utilize esta página para ficheiros CFDI mexicanos da versão 4.0, a versão atual da norma. Os ficheiros mais antigos utilizam o [CFDI 3.3](mexico-cfdi-3-3.md).

{% hint style="info" %}
Verifique o espaço de nomes, a versão e o atributo `TipoDeComprobante` do ficheiro para ver qual o tipo de documento e a versão que tem. Uma nota de crédito não é reconhecida apenas por um montante negativo. Ler um ficheiro não submete nada ao SAT, e um ficheiro lido com êxito não é prova de que o SAT o aceitou.
{% endhint %}

| Propriedade          | Valor                                              |
| -------------------- | -------------------------------------------------- |
| **País / Região**    | México                                             |
| **Tipos de documento** | Fatura, Nota de crédito, Recibo de pagamento     |
| **Formato**          | XML                                                |
| **Padrão**           | CFDI 4.0 (Comprobante Fiscal Digital por Internet) |

O CFDI 4.0 é a versão atual do padrão mexicano de comprovativo fiscal digital. Em comparação com o [CFDI 3.3](mexico-cfdi-3-3.md), exige o nome do destinatário e o seu regime fiscal (régimen fiscal), acrescenta o campo de exportação e inclui o selo digital atualizado e a cadeia de certificados do SAT.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato dedicada para esta norma (designação exata: `MEXICO CFDI 4.0`). Para faturas estão disponíveis classificação, transformação, pré-visualização e extraction paths. O [guia do México](mexico.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito através do mapeamento de faturas; por isso, teste uma nota de crédito representativa antes de depender dela.

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-4-0-preview.png" alt="Pré-visualização de uma fatura Mexico CFDI 4.0 no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Mexico CFDI 4.0</p></figcaption></figure>

## Relacionados

* [Documentos eletrónicos suportados](./)
* [Guia do México](mexico.md)
