# PagoPA

{% hint style="info" %}
This page is a reference for the extracted field names, which are returned in the document API response. It is mainly useful for integration partners and for mapping fields in exports and validation.
{% endhint %}

## Overview

**PagoPA** is the payment QR standard of the Italian public administration. Every invoice issued by an Italian public-administration body (municipalities, universities, healthcare, tax authorities) carries a PagoPA QR code. DocBits decodes the payload and returns the payment fields in the document API response.

### Feature Overview

PagoPA payloads are compact and strictly structured: exactly **six pipe-separated segments** on a single line (the two prefix segments `PAGOPA|002` followed by four data fields). Amounts are encoded in **cents** (integer) and automatically converted to a euro decimal by the extractor. The leading zeros of the `codice_avviso` (18-digit payment notice) are preserved — they must never be parsed as integer because the notice is a fixed-width identifier.

***

### Detection

- Magic prefix: `PAGOPA|002|`
- Exactly **four data fields** after the `PAGOPA|002|` prefix: `PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **EUR-only** — no other currency is valid under the specification

### Extracted Fields

All fields use the `pagopa_` prefix:

| Field | Description |
|-------|-------------|
| `pagopa_codice_avviso` | 18-digit payment notice number — leading zeros preserved (string) |
| `pagopa_fiscal_code_creditor` | 11-digit creditor fiscal code (string) |
| `pagopa_amount_cents` | Amount in cents (integer) |
| `pagopa_amount` | Amount in euro (decimal, derived from `pagopa_amount_cents`) |
| `pagopa_auth` | Optional auth/version indicator from the payload |

### Sample API Response

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

### How to enable

No standard-specific configuration is required. Parsing is covered by the general **Bar-Code / QR Code Extraction** module switch. See [How to enable Bar-Code / QR Code Extraction](README.md#how-to-enable-bar-code--qr-code-extraction) for the steps and the [overview of all Payment QR Code standards](README.md#payment-qr-code-standards).
