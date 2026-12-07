# Mapeamento de campos ZUGFeRD + Swiss QR Code

## Visão geral

Muitas faturas suíças são PDFs que contêm tanto dados XML ZUGFeRD quanto um Swiss QR Code. O DocBits lê as duas fontes e as mescla, de modo que os dados de pagamento, como o IBAN, o valor e a referência de pagamento, fiquem completos mesmo quando o XML deixa um campo vazio. Os valores do XML nunca são sobrescritos.

Use esta página para entender qual fonte preenche qual campo e o que verificar se um campo de pagamento estiver ausente ou vier de uma fonte inesperada.

## Pré-requisitos

* Ative **Configurações → Processamento de documentos → Módulo → Extração de código de barras/QR Code**. Sem isso, o DocBits não lê o QR Code e apenas o XML ZUGFeRD é usado. Veja [Extração de códigos de barras / QR](../../../document-processing/module/bar-code-qr-code-extraction/README.md).
* A fatura deve ser um PDF com XML ZUGFeRD incorporado e um Swiss QR Bill. Para o próprio QR Code, veja [Swiss QR Bill](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md).

## Como funciona

1. **Extração do XML ZUGFeRD:** o DocBits extrai primeiro os campos do XML ZUGFeRD incorporado.
2. **Detecção do Swiss QR Code:** o serviço de código de barras detecta e analisa o Swiss QR Code.
3. **Mesclagem:** os campos vazios são preenchidos com os dados do Swiss QR. Os campos que já têm um valor são preservados.
4. **Rastreabilidade:** os dados completos do QR Code são armazenados com o documento em `qr_code_data`, para que você possa verificar de onde veio um valor.

## Tabela de mapeamento de campos

### Mapeamento de campos Swiss QR Code → DocBits

| Campo Swiss QR | Campo DocBits | Descrição |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | IBAN do credor (ex.: CH9300762011...) |
| Amount | `total_amount` | Valor do pagamento (ex.: 1234.56) |
| Currency | `currency` | Código da moeda (CHF ou EUR) |
| Reference | `payment_reference` / `esr_reference` | Referência QR ou número ESR |
| Creditor.Name | `supplier_name` | Nome da empresa fornecedora |
| Creditor.AddressLine1 | `supplier_address` | Endereço (rua) |
| Creditor.PostalCode | `supplier_plz` | Código postal |
| Creditor.City | `supplier_city` | Cidade |
| Creditor.Country | `supplier_country` | Código do país (CH) |
| Debtor.Name | `company_name` | Nome da empresa destinatária |
| Debtor.AddressLine1 | `company_street` | Endereço do destinatário |
| Debtor.PostalCode | `company_plz` | Código postal do destinatário |
| Debtor.City | `company_city` | Cidade do destinatário |

## Exemplo: fatura de amostra

### Documento de entrada

*   **PDF**: fatura com XML ZUGFeRD 1.0 incorporado + código de barras Swiss QR Code

### Dados extraídos do Swiss QR Code

<details>

<summary>Mostrar os dados QR extraídos (técnico)</summary>

```json
{
  "supplier_iban": "CH9300762011623852957",
  "amount_to_pay": 1234.56,
  "currency": "CHF",
  "esr_reference": "210000000003139471430009017",
  "supplier_name": "Sample Company GmbH",
  "supplier": {
    "name": "Sample Company GmbH",
    "address_line_1": "Musterstrasse",
    "address_line_2": "123",
    "postal_code": "8000",
    "city": "Zürich",
    "country": "CH"
  },
  "recipient": {
    "name": "Demo Customer AG",
    "address_line_1": "Beispielweg 45",
    "postal_code": "3000",
    "city": "Bern",
    "country": "CH"
  }
}
```

</details>

### Resultados da extração de campos

A coluna **Método** mostra como cada valor foi obtido (veja os códigos abaixo).

| Campo | Valor | Fonte | Método |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | ZUGFeRD XML | ED |
| `total_amount` | 1234.56 | ZUGFeRD XML | ED |
| `currency` | CHF | ZUGFeRD XML | ED |
| `supplier_name` | Sample Company GmbH | ZUGFeRD XML | ED |
| `supplier_address` | Musterstrasse 123 | ZUGFeRD XML | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## Códigos dos métodos de extração

Cada campo extraído registra como o seu valor foi obtido:

| Código do método | Descrição |
| :--- | :--- |
| **ED** | Documento eletrônico: o valor vem do XML estruturado (ZUGFeRD, XRechnung, Peppol). |
| **SWISS_QR** | O valor vem do Swiss QR Code. |
| **OCR** | O valor foi lido da página impressa por reconhecimento de texto. |
| **ML** | O valor foi encontrado pela extração por aprendizado de máquina. |

## Prioridade de mesclagem

1.  **ZUGFeRD XML** tem a maior prioridade (dados estruturados e confiáveis)
2.  **Swiss QR Code** preenche campos vazios (garantido como preciso para dados de pagamento)
3.  **OCR/ML** usado para campos não presentes em fontes eletrônicas

## Variantes de Swiss QR Code suportadas

*   Formato Swiss QR Bill (ISO 20022)
*   Formato QR-IBAN (começa com 30, 31)
*   Formato IBAN padrão
*   Com/sem referência estruturada (QRR, SCOR)
