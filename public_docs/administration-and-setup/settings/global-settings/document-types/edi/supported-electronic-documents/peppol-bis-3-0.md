---
description: Suporte para o documento eletrônico PEPPOL BIS 3.0 no DocBits
---

# 🇪🇺 PEPPOL BIS 3.0

Utilize esta página quando fornecedores enviarem faturas como Peppol BIS Billing 3.0, o perfil europeu comum de e-fatura. O DocBits lê o XML UBL e utiliza-o para a pré-visualização e para os campos da fatura.

{% hint style="info" %}
Ler um ficheiro Peppol no DocBits não o liga à rede Peppol. A receção de ficheiros através de um ponto de acesso é uma ligação separada. Para a Alemanha, consulte também [XRechnung](../xrechnung/). As faturas, encomendas, respostas a encomendas e avisos de expedição Peppol têm entradas separadas.
{% endhint %}

| Propriedade          | Valor                                          |
| -------------------- | ---------------------------------------------- |
| **País / Região**    | União Europeia / Internacional |
| **Tipos de documento** | Fatura, Nota de crédito                      |
| **Formato**          | UBL 2.1 XML                                    |
| **Padrão**           | Peppol BIS Billing 3.0                         |

O Peppol BIS Billing 3.0 é o perfil europeu de faturação eletrónica utilizado em toda a rede Peppol. Baseia-se no OASIS UBL 2.1 e implementa a Norma Europeia EN 16931 para faturação eletrónica. O Peppol permite a troca transfronteiriça de faturas B2B e B2G através de Access Points certificados.

Existem as seguintes entradas Peppol:

| Designação exata do formato | Tipo de documento |
| --- | --- |
| `PEPPOL BIS 3.0` | Fatura |
| `PEPPOL ORDER 3.0` | Encomenda |
| `PEPPOL ORDER RESPONSE 3.0` | Resposta a encomenda |
| `PEPPOL DESPATCH ADVICE 3.0` | Aviso de expedição (guia de remessa) |

## Como o DocBits trata este formato

O DocBits tem uma entrada de formato dedicada para esta norma (designação exata: `PEPPOL BIS 3.0`). Para faturas estão disponíveis classificação, transformação, pré-visualização e extraction paths. O [guia internacional](international.md) lista os componentes de configuração exatos. Pode verificar ou substituir o mapeamento em **Definições → Processamento de documentos → Tipos de documento → E-Doc**; as definições da sua organização têm precedência sobre as predefinições.

## Limites

* Notas de crédito: a lista de regras não tem uma entrada separada de nota de crédito para este formato. Uma transformação pode classificar uma nota de crédito através do mapeamento de faturas; por isso, teste uma nota de crédito representativa antes de depender dela.
* O Peppol BIS 3.0 é um de vários perfis baseados em UBL. Compare os identificadores de personalização e de perfil do seu ficheiro com as entradas [OIOUBL 2.1](oioubl-2-1.md), [SI-UBL 2.0](si-ubl-2-0.md) e a entrada genérica [UBL 2.1](ubl-2-1.md).

## Pré-visualização padrão

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="Pré-visualização de uma fatura Peppol BIS 3.0 no DocBits"><figcaption><p>Pré-visualização padrão do DocBits para uma fatura Peppol BIS 3.0</p></figcaption></figure>

## Relacionados

* [Documentos eletrónicos suportados](./)
* [Guia internacional](international.md)
* [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)
