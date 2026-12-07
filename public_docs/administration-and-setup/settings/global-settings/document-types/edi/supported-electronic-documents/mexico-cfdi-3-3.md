---
description: Suporte para o documento eletrônico MEXICO CFDI 3.3 no DocBits
---

# 🇲🇽 MEXICO CFDI 3.3

Utilize esta página para ficheiros CFDI mexicanos da versão 3.3. Esta versão foi substituída pelo [CFDI 4.0](mexico-cfdi-4-0.md); encontrá-la-á sobretudo em faturas históricas.

{% hint style="info" %}
Verifique o espaço de nomes, a versão e o atributo `TipoDeComprobante` do ficheiro para ver qual o tipo de documento e a versão que tem. Uma nota de crédito não é reconhecida apenas por um montante negativo. Ler um ficheiro não submete nada ao SAT, e um ficheiro lido com êxito não é prova de que o SAT o aceitou.
{% endhint %}

| Propriedade          | Valor                                              |
| -------------------- | -------------------------------------------------- |
| **País / Região**    | México                                             |
| **Tipos de documento** | Fatura, Nota de crédito, Recibo de pagamento     |
| **Formato**          | XML                                                |
| **Padrão**           | CFDI 3.3 (Comprobante Fiscal Digital por Internet) |

O CFDI 3.3 é a geração anterior do padrão mexicano de comprovativo fiscal digital emitido pelo SAT (Servicio de Administración Tributaria). Embora tenha sido substituído pelo CFDI 4.0, muitas faturas históricas ainda utilizam esta versão. Inclui o UUID (folio fiscal), os identificadores RFC e os cálculos de impostos IEPS/IVA.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato dedicada para esta norma (designação exata: `MEXICO CFDI 3.3`). Para faturas estão disponíveis classificação, transformação, pré-visualização e extraction paths. O [guia do México](mexico.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito através do mapeamento de faturas; por isso, teste uma nota de crédito representativa antes de depender dela.

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-3-3-preview.png" alt="Pré-visualização de uma fatura Mexico CFDI 3.3 no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Mexico CFDI 3.3</p></figcaption></figure>

## Relacionados

* [Documentos eletrónicos suportados](./)
* [Guia do México](mexico.md)
