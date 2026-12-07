---
description: Suporte para documentos eletrônicos TEAPPSXML no DocBits
---

# 🇫🇮 TEAPPSXML

Use esta página quando fornecedores finlandeses enviarem faturas como TEAPPSXML. O DocBits lê o XML e o utiliza para a visualização e para os campos da fatura.

{% hint style="info" %}
A entrada TEAPPSXML não indica uma versão. Verifique a versão do arquivo de origem antes de confiar no mapeamento.
{% endhint %}

| Propriedade          | Valor                   |
| -------------------- | ----------------------- |
| **País / Região**    | Finlândia               |
| **Tipos de documento** | Fatura, Nota de crédito |
| **Formato**          | XML                     |
| **Padrão**           | TEAPPSXML               |

O TEAPPSXML é um formato XML finlandês de fatura. Ele é listado ao lado das versões 1.3, 2.0, 2.01 e 3.0 do Finvoice, que têm entradas próprias; consulte o guia da Finlândia.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `TEAPPSXML`). Para faturas, estão disponíveis classificação, transformação, visualização e caminhos de extração. O [guia da Finlândia](finland.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito por meio do mapeamento de fatura; por isso, teste uma nota de crédito representativa antes de depender disso.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="Visualização de fatura TEAPPSXML no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura TEAPPSXML da Finlândia</p></figcaption></figure>

## Veja também

* [Documentos eletrônicos suportados](./)
* [Guia da Finlândia](finland.md)
