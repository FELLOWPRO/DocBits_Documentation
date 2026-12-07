---
description: "Suporte para documentos eletrônicos URUGUAY CFE no DocBits (genérico, CFE 24, CFE 25 e e-Factura)"
---

# 🇺🇾 URUGUAY CFE

Use esta página quando fornecedores uruguaios enviarem documentos fiscais eletrônicos (CFE) em XML. O DocBits lê o XML e o utiliza para a visualização e para os campos da fatura. Esta página cobre a entrada CFE genérica, as versões de esquema 24 e 25 e a e-Factura.

{% hint style="info" %}
Confirme a versão do esquema CFE do seu arquivo e use a entrada correspondente. Ler um arquivo não envia nada à DGI, e um arquivo lido com sucesso não é prova de que a DGI o tenha aceitado.
{% endhint %}

| Propriedade          | Valor                                                   |
| -------------------- | ------------------------------------------------------- |
| **País / Região**    | Uruguai                                                 |
| **Tipos de documento** | e-Fatura, e-Ticket, Nota de crédito, Nota de débito   |
| **Formato**          | XML                                                     |
| **Padrão**           | CFE (Comprobante Fiscal Electrónico)                    |

O tipo de documento nota de crédito tem a sua própria página: [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md).

## Entradas e versões

| Designação exata do formato | Significado | Tipos de documento |
| --------------------------- | ----------- | ------------------ |
| `URUGUAY CFE` | Entrada genérica. O CFE é o padrão uruguaio de documento fiscal eletrônico regulamentado pela DGI (Dirección General Impositiva). Abrange a e-Factura (tipo 111), o e-Ticket (tipo 101) e as respectivas variantes de nota de crédito e de débito. | e-Fatura, e-Ticket, Nota de crédito, Nota de débito |
| `URUGUAY CFE 24` | Versão de esquema 24. Usada por muitos documentos existentes; inclui os campos exigidos pela DGI, como o CAE (Código de Autorización Electrónico). | e-Fatura, Nota de crédito |
| `URUGUAY CFE 25` | Versão de esquema 25, com regras de validação e requisitos de campos atualizados para documentos enviados à DGI. | e-Fatura, Nota de crédito |
| `URUGUAY E-FACTURA` | O tipo de documento de fatura eletrônica dentro do CFE (tipo 111), usado em transações B2B formais entre entidades registradas com RUT. | e-Fatura |

## Como o DocBits trata este formato

Para faturas, cada entrada tem classificação, transformação, visualização e caminhos de extração. O [guia do Uruguai](uruguay.md) lista os componentes de configuração exatos. Você pode verificar ou substituir o mapeamento em **Configurações → Processamento de documentos → Tipos de documentos → E-Doc**; as configurações da sua organização têm prioridade sobre os padrões.

## Limites

* Notas de crédito: para `URUGUAY E-FACTURA` e `URUGUAY E-NOTA CREDITO`, a lista de regras tem apenas uma entrada de classificação para notas de crédito. Nenhum componente dedicado de transformação, visualização ou extração foi reportado para notas de crédito. Um mapeamento compartilhado ou de contingência pode ser aplicado; por isso, teste uma nota de crédito representativa antes de depender disso.

## Visualização padrão

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Visualização de fatura Uruguay CFE no DocBits"><figcaption><p>Visualização padrão do DocBits para uma fatura Uruguay CFE</p></figcaption></figure>

## Veja também

* [Guia do Uruguai](uruguay.md)
* [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md)
* [Documentos eletrônicos suportados](./)
