---
description: Suporte para documentos eletrônicos TURKEY E-FATURA no DocBits
---

# 🇹🇷 TURKEY E-FATURA

Use esta página quando receber faturas e-Fatura de contribuintes turcos registrados. O DocBits lê o XML UBL-TR e o utiliza para a visualização e para os campos da fatura.

{% hint style="info" %}
A entrada não identifica uma versão específica do UBL-TR; por isso, verifique o perfil e a estrutura do documento do seu arquivo. Ler um arquivo não envia nada à GİB, e um arquivo lido com sucesso não é prova de que a GİB o tenha aceitado.
{% endhint %}

| Propriedade          | Valor                                   |
| -------------------- | --------------------------------------- |
| **País / Região**    | Turquia                                 |
| **Tipos de documento** | Fatura, Nota de crédito               |
| **Formato**          | UBL-TR XML                          |
| **Padrão**           | e-Fatura (GİB - Revenue Administration) |
| **Destinatário**       | Contribuinte e-Fatura registrado |

O Turkey e-Fatura é o principal padrão de fatura eletrônica exigido pela GİB (Revenue Administration) para transações B2B entre contribuintes registrados. As faturas são trocadas por meio de integradores registrados e da plataforma da GİB. O formato usa o UBL-TR, a versão localizada do UBL na Turquia, com campos específicos turcos para a identificação fiscal por TCKN/VKN.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `TURKEY E-FATURA`). Para faturas, estão disponíveis classificação, transformação, visualização e caminhos de extração. O [guia da Turquia](turkey.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito por meio do mapeamento de fatura; por isso, teste uma nota de crédito representativa antes de depender disso.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="Visualização de fatura Turkey E-Fatura no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Turkey E-Fatura</p></figcaption></figure>

## Veja também

* [Guia da Turquia](turkey.md)
* [TURKEY E-ARSIV](turkey-e-arsiv.md)
* [Documentos eletrônicos suportados](./)
