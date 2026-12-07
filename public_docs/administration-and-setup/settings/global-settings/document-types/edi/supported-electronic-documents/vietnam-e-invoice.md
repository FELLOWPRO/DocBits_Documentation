---
description: Suporte para documentos eletrônicos VIETNAM E-INVOICE no DocBits
---

# 🇻🇳 VIETNAM E-INVOICE

{% hint style="info" %}
As e-faturas vietnamitas vêm de diferentes provedores de faturamento e plataformas fiscais, e a sua estrutura XML pode variar. A designação não indica uma versão; por isso, verifique o espaço de nomes e o esquema do arquivo que você recebe. Para as verificações de configuração, consulte o guia do país: [Vietnã](vietnam.md).
{% endhint %}

| Propriedade          | Valor                                                 |
| -------------------- | ----------------------------------------------------- |
| **País / Região**    | Vietnã                                                |
| **Tipos de documento** | Fatura                                              |
| **Formato**          | XML                                                   |
| **Padrão**           | Vietnamese E-Invoice (Decree 123/2020, Circular 78/2021) |

O Vietnam E-Invoice é o padrão de faturamento eletrônico exigido pelo General Department of Taxation, conforme o Decreto 123/2020 e a Circular 78/2021. As empresas do Vietnã emitem e-faturas que são transmitidas ao sistema da autoridade tributária e validadas por ele, e cada fatura traz um código de verificação exclusivo. Use esta entrada para e-faturas XML recebidas de fornecedores vietnamitas. O DocBits lê os dados da fatura a partir do arquivo XML.

## Status de suporte

| Componente          | Status       |
| ------------------- | ------------ |
| Visualização        | ✅ Suportado |
| Extração de campos  | ✅ Suportado |
| Transformação       | ✅ Suportado |

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/vietnam-e-invoice-preview.png" alt="Visualização de Vietnam E-Invoice no DocBits"><figcaption><p>Visualização padrão do DocBits para uma Vietnam E-Invoice</p></figcaption></figure>

## Veja também

* [Documentos eletrônicos suportados](./)
* [Guia do país Vietnã](vietnam.md)
