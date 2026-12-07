---
description: Suporte para documentos eletrônicos TURKEY E-ARSIV no DocBits
---

# 🇹🇷 TURKEY E-ARSIV

Use esta página quando receber faturas e-Arşiv da Turquia. O DocBits lê o XML UBL-TR e o utiliza para a visualização e para os campos da fatura.

{% hint style="info" %}
A entrada não identifica uma versão específica do UBL-TR; por isso, verifique o perfil e a estrutura do documento do seu arquivo. Ler um arquivo não envia nada à GİB, e um arquivo lido com sucesso não é prova de que a GİB o tenha aceitado.
{% endhint %}

| Propriedade          | Valor                                         |
| -------------------- | --------------------------------------------- |
| **País / Região**    | Turquia                                       |
| **Tipos de documento** | Fatura de arquivo                           |
| **Formato**          | UBL-TR XML                                    |
| **Padrão**           | e-Arşiv Fatura (GİB - Revenue Administration) |
| **Destinatário**       | Não registrado no sistema e-Fatura |

O Turkey e-Arşiv (e-Archive) é usado para faturas emitidas a destinatários que não estão registrados no sistema turco e-Fatura. As faturas e-Arşiv são armazenadas na plataforma da GİB (Gelir İdaresi Başkanlığı) e podem ser entregues aos destinatários em PDF ou em papel. O DocBits processa o formato UBL-TR XML.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato própria para este padrão (designação exata: `TURKEY E-ARSIV`). Para faturas, estão disponíveis classificação, transformação, visualização e caminhos de extração. O [guia da Turquia](turkey.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="Visualização de fatura Turkey E-Arsiv no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Turkey E-Arsiv</p></figcaption></figure>

## Veja também

* [Guia da Turquia](turkey.md)
* [TURKEY E-FATURA](turkey-e-fatura.md)
* [Documentos eletrônicos suportados](./)
