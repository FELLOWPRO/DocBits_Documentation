---
description: Suporte para documentos eletrônicos SVEFAKTURA 1.0 no DocBits
---

# 🇸🇪 SVEFAKTURA 1.0

Use esta página quando fornecedores suecos ainda enviarem arquivos Svefaktura 1.0. O DocBits lê o XML UBL e o utiliza para a visualização e para os campos da fatura.

{% hint style="info" %}
O Svefaktura 1.0 é um formato legado. Mantenha-o separado do [Peppol BIS Billing 3.0](peppol-bis-3-0.md) e verifique qual perfil o destinatário espera.
{% endhint %}

| Propriedade          | Valor          |
| -------------------- | -------------- |
| **País / Região**    | Suécia         |
| **Tipos de documento** | Fatura       |
| **Formato**          | UBL XML        |
| **Padrão**           | Svefaktura 1.0 |

O Svefaktura 1.0 é o formato sueco de faturamento eletrônico baseado em UBL, mantido pela Associação Sueca de Autoridades Locais e Regiões (SFTI). Embora o faturamento eletrônico sueco mais recente tenha migrado para o Peppol BIS, o Svefaktura 1.0 continua em uso e é suportado para o processamento de documentos legados.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `SVEFAKTURA 1.0`). Para faturas, estão disponíveis classificação, transformação, visualização e caminhos de extração. O [guia da Suécia](sweden.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="Visualização de fatura Svefaktura 1.0 no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Svefaktura 1.0 da Suécia</p></figcaption></figure>

## Veja também

* [Documentos eletrônicos suportados](./)
* [Guia da Suécia](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
