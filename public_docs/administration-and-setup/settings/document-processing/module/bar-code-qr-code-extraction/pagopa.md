# PagoPA

{% hint style="info" %}
Esta página é uma referência dos nomes dos campos extraídos, que são devolvidos na resposta da API do documento. É útil sobretudo para parceiros de integração e para mapear campos em exportações e na validação.
{% endhint %}

## Visão geral

**PagoPA** é o padrão de QR code de pagamento da administração pública italiana. Toda fatura emitida por um órgão da PA italiana (municípios, universidades, saúde, autoridades fiscais) traz um QR code PagoPA. O DocBits decodifica o payload e retorna os quatro campos de pagamento obrigatórios na resposta da API do documento.

### Visão geral da funcionalidade

Os payloads PagoPA são compactos e rigidamente estruturados: exatamente **seis segmentos separados por pipe** em uma única linha (os dois segmentos de prefixo `PAGOPA|002` seguidos de quatro campos de dados). Os valores são codificados em **centavos** (inteiro) e convertidos automaticamente pelo extrator em euros decimais. Os zeros à esquerda do `codice_avviso` (aviso de pagamento de 18 dígitos) são preservados — ele nunca deve ser interpretado como inteiro, pois é um identificador de largura fixa.

***

### Detecção

- Prefixo mágico: `PAGOPA|002|`
- Exatamente **quatro campos de dados** após o prefixo `PAGOPA|002|`: `PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **Apenas EUR** — nenhuma outra moeda é válida segundo a especificação

### Campos extraídos

Todos os campos usam o prefixo `pagopa_`:

| Campo | Descrição |
|-------|-----------|
| `pagopa_codice_avviso` | Aviso de pagamento de 18 dígitos — zeros à esquerda preservados (string) |
| `pagopa_fiscal_code_creditor` | Código fiscal de 11 dígitos do credor (string) |
| `pagopa_amount_cents` | Valor em centavos (inteiro) |
| `pagopa_amount` | Valor em euros (decimal, derivado de `pagopa_amount_cents`) |
| `pagopa_auth` | Indicador opcional de auth/versão do payload |

### Exemplo de resposta da API

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

### Como habilitar

Nenhuma configuração específica do padrão é necessária. A análise é coberta pelo interruptor geral do módulo **Extração de códigos de barras / QR**. Consulte [Como habilitar a Extração de códigos de barras / QR](README.md#como-habilitar-a-extracao-de-codigos-de-barras--qr) para os passos e a [visão geral de todos os padrões de QR codes de pagamento](README.md#padroes-de-qr-codes-de-pagamento).
