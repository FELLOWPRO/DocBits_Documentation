---
description: Suporte para documentos eletrónicos PERU CPE no DocBits (UBL 2.0, UBL 2.1 e Factura Electrónica)
---

# 🇵🇪 PERU CPE

Utilize esta página quando fornecedores peruanos enviarem comprovativos de pagamento eletrónicos (CPE) como XML UBL. O DocBits lê o XML e utiliza-o para a pré-visualização e para os campos da fatura. Esta página abrange as entradas CPE, CPE UBL 2.0, CPE UBL 2.1 e Factura Electrónica.

{% hint style="info" %}
Verifique qual a versão UBL e a estrutura de documento que o seu ficheiro declara e compare-as com as entradas abaixo. Ler um ficheiro não submete nada à SUNAT, e um ficheiro lido com êxito não é prova de que a SUNAT o aceitou.
{% endhint %}

| Propriedade          | Valor                                   |
| -------------------- | --------------------------------------- |
| **País / Região**    | Peru                                    |
| **Tipos de documento** | Fatura, Nota de crédito, Nota de débito |
| **Formato**          | UBL XML (2.0 e 2.1)                     |
| **Padrão**           | CPE (Comprobante de Pago Electrónico)   |

O CPE (Comprobante de Pago Electrónico) é o padrão peruano de comprovativo de pagamento eletrónico regulamentado pela SUNAT.

## Entradas e versões

| Designação exata do formato | Significado | Tipos de documento |
| --- | --- | --- |
| `PERU CPE` | Entrada genérica. O CPE é o padrão peruano de comprovativo de pagamento eletrónico regulamentado pela SUNAT; o DocBits suporta as versões UBL 2.0 e 2.1 utilizadas na faturação eletrónica no Peru. | Fatura, nota de crédito, nota de débito |
| `PERU CPE UBL 2.0` | O formato anterior, baseado em UBL. A SUNAT passou para o UBL 2.1, mas muitos documentos existentes ainda utilizam esta versão. | Fatura, nota de crédito, nota de débito |
| `PERU CPE UBL 2.1` | O formato atual. Utiliza o OASIS UBL 2.1 com extensões peruanas para a identificação por RUC, o cálculo do IGV (IVA) e as retenções de detracción/retención. | Fatura, nota de crédito, nota de débito |
| `PERU FACTURA ELECTRONICA` | O tipo de documento de fatura eletrónica no sistema CPE da SUNAT (código de tipo de documento 01, Factura), com série, número sequencial e assinatura eletrónica. | Fatura |

## Como o DocBits trata este formato

Para faturas, cada entrada tem classificação, transformação, pré-visualização e extraction paths. O [guia do Peru](peru.md) lista os componentes de configuração exatos. Para decidir qual a entrada aplicável, leia no ficheiro o espaço de nomes, o esquema ou o identificador de personalização e a versão declarada. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* As notas de crédito e de débito estão listadas como tipos de documento das entradas CPE. A lista de regras contém apenas entradas de faturas; por isso, teste notas de crédito e de débito representativas antes de depender delas.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Visualização de fatura Peru CPE no DocBits"><figcaption><p>Visualização padrão do DocBits de uma fatura Peru CPE</p></figcaption></figure>

## Veja também

* [Documentos eletrónicos suportados](./)
* [Guia do Peru](peru.md)
