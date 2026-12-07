---
description: Suporte a documentos eletrônicos EHF INVOICE 3.0 no DocBits
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**Antes de confiar neste formato.** Escolha o mapeamento para o documento de negócio real. Uma encomenda ou um aviso de expedição não é uma fatura. Visão geral do país: [Noruega](norway.md).
{% endhint %}

| Propriedade | Valor |
| --- | --- |
| **País / Região** | Noruega |
| **Tipos de documento** | Fatura, nota de crédito |
| **Formato** | UBL 2.1 XML |
| **Padrão** | EHF Invoice 3.0 (baseado no Peppol BIS Billing 3.0) |

O EHF (Elektronisk Handelsformat) Invoice 3.0 é o padrão norueguês de fatura eletrônica, mantido pela Agency for Public Management and eGovernment (Difi). A versão 3.0 está alinhada ao Peppol BIS Billing 3.0, o que torna as faturas eletrônicas norueguesas interoperáveis em toda a rede europeia Peppol.

## Onde encontrar

Abra **Definições → Processamento de documentos → Tipos de documento**, selecione o tipo de documento e abra **E-Doc**. Aí vê os três passos que o DocBits executa para este formato (Transformation, Extraction paths, Preview). Consulte [Documentos eletrónicos e configuração EDI](../README.md).

## O que o DocBits oferece

| Componente | Status |
| --- | --- |
| Visualização | ✅ Suportado |
| Extração de campos | ✅ Suportado |
| Transformação | ✅ Suportado |

Estes são os passos que o DocBits disponibiliza para este formato. Não certificam uma assinatura digital nem a aceitação por uma autoridade fiscal ou por uma rede. Teste ficheiros representativos dos seus próprios parceiros comerciais antes de entrar em produção.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="Visualização de EHF Invoice 3.0 no DocBits"><figcaption><p>Visualização padrão do DocBits para um EHF Invoice 3.0 da Noruega</p></figcaption></figure>

## Relacionado

* [Documentos Eletrônicos Suportados](./)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
