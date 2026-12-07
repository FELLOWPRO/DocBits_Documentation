# SPAYD / Short Payment Descriptor (Czech)

{% hint style="info" %}
This page is a reference for the extracted field names, which are returned in the document API response. It is mainly useful for integration partners and for mapping fields in exports and validation.
{% endhint %}

## Overview

**SPAYD** (Short Payment Descriptor), also known as **SPD**, is the standard payment QR code defined by the Czech Banking Association. It is printed on virtually every Czech business invoice and is also used in part of Slovakia. DocBits decodes SPAYD payloads and returns the complete payment instruction — including Czech-specific symbols (variable, specific, constant) — in the document API response.

### Feature Overview

A SPAYD payload is a star-separated list of key:value pairs. Values are percent-encoded, so UTF-8 recipient names and messages are preserved. DocBits supports the common `ACC` variant (IBAN plus optional BIC, plus-separated), `ALT-ACC` (alternative IBANs, comma-separated), and preserves any unknown vendor-specific keys in a dedicated `spayd_raw_pairs` field so downstream consumers never lose data.

***

### Detection

- Magic prefix: `SPD*1.0*`
- Payload is a `*`-separated list of `KEY:value` pairs, e.g. `SPD*1.0*ACC:CZ5508000000001234567899*AM:480.55*CC:CZK`
- Values are **percent-encoded** (RFC 3986)
- `ACC` may carry `IBAN+BIC` (plus-separated); `ALT-ACC` carries comma-separated alternative IBANs

### Extracted Fields

All fields use the `spayd_` prefix:

| Field | Description |
|-------|-------------|
| `spayd_iban` | Primary IBAN (from `ACC`) |
| `spayd_bic` | BIC (from `ACC`, if present) |
| `spayd_alt_ibans` | List of alternative IBANs (from `ALT-ACC`) |
| `spayd_amount` | Amount (decimal, from `AM`) |
| `spayd_currency` | Currency (from `CC`, typically `CZK`) |
| `spayd_variable_symbol` | Variable symbol (`VS`) — invoice / reference number |
| `spayd_specific_symbol` | Specific symbol (`SS`) |
| `spayd_constant_symbol` | Constant symbol (`KS`) |
| `spayd_recipient_name` | Recipient / beneficiary name (from `RN`) |
| `spayd_due_date` | Due date (from `DT`, `YYYYMMDD`) |
| `spayd_message` | Free-text message (from `MSG`) |
| `spayd_raw_pairs` | Any unknown or vendor-specific `KEY:value` pairs, preserved verbatim |

### Sample API Response

```json
{
  "spayd_iban": "CZ5508000000001234567899",
  "spayd_amount": 480.55,
  "spayd_currency": "CZK",
  "spayd_variable_symbol": "2026041720",
  "spayd_constant_symbol": "0308",
  "spayd_recipient_name": "Moje firma, s.r.o.",
  "spayd_due_date": "20260507",
  "spayd_message": "Platba za fakturu 2026041720"
}
```

### How to enable

No standard-specific configuration is required. Parsing is covered by the general **Bar-Code / QR Code Extraction** module switch. See [How to enable Bar-Code / QR Code Extraction](README.md#how-to-enable-bar-code--qr-code-extraction) for the steps and the [overview of all Payment QR Code standards](README.md#payment-qr-code-standards).
