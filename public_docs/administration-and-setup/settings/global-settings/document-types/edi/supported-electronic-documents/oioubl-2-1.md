---
description: Suporte para o documento eletrônico OIOUBL 2.1 no DocBits
---

# 🇩🇰 OIOUBL 2.1

Utilize esta página quando fornecedores dinamarqueses enviarem ficheiros OIOUBL 2.1. O DocBits lê o XML UBL e utiliza-o para a pré-visualização e para os campos da fatura.

{% hint style="info" %}
O OIOUBL e o [Peppol BIS](peppol-bis-3-0.md) são perfis distintos. A sintaxe UBL, por si só, não indica que um ficheiro é OIOUBL; por isso, verifique o identificador de perfil no ficheiro.
{% endhint %}

| Propriedade          | Valor                                          |
| -------------------- | ---------------------------------------------- |
| **País / Região**    | Dinamarca                                      |
| **Tipos de documento** | Fatura, Nota de crédito, Aviso de pagamento, Extrato |
| **Formato**          | UBL 2.1 XML                                    |
| **Padrão**           | OIOUBL 2.1                                     |

O OIOUBL 2.1 é a versão atual do padrão dinamarquês de faturação eletrônica. Baseado no OASIS UBL 2.1, alarga o padrão internacional com regras de negócio e listas de códigos específicas da Dinamarca, exigidas pelo setor público dinamarquês.

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato dedicada para esta norma (designação exata: `OIOUBL 2.1`). Para faturas estão disponíveis classificação, transformação, pré-visualização e extraction paths. O [guia da Dinamarca](denmark.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito através do mapeamento de faturas; por isso, teste uma nota de crédito representativa antes de depender dela.
* Aviso de pagamento (Reminder) e Extrato (Statement) são tipos de documento da norma OIOUBL. A lista de regras só tem uma entrada para faturas; por isso, teste estes tipos de documento antes de depender deles.

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="Pré-visualização de uma fatura OIOUBL 2.1 no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Denmark OIOUBL 2.1</p></figcaption></figure>

## Relacionados

* [Documentos eletrónicos suportados](./)
* [Guia da Dinamarca](denmark.md)
* [Denmark OIOUBL](denmark-oioubl.md)
