# ZATCA Fatoora (Saudi Arabia)

{% hint style="info" %}
This page is a reference for the extracted field names, which are returned in the document API response. It is mainly useful for integration partners and for mapping fields in exports and validation.
{% endhint %}

## Overview

**ZATCA Fatoora** is the e-invoicing QR code mandated by the Zakat, Tax and Customs Authority of Saudi Arabia. Since **December 2021 (Phase 1)** every B2C invoice issued in the Kingdom must carry a Fatoora QR with the five core invoice fields, and since **January 2023 (Phase 2)** the QR additionally carries a cryptographic signature envelope. DocBits decodes both phases and returns every Phase 1 payment field as a named property in the document API response.

### Feature Overview

ZATCA Fatoora uses a **binary TLV** format (1-byte tag ID, 1-byte length, value) wrapped in **Base64**. All text is UTF-8, so Arabic seller names decode cleanly. The extractor exposes Phase 1 tags 1–5 as structured fields and — when present — Phase 2 tags 6–9 as Base64 strings for downstream compliance tooling. **Signature and hash verification are intentionally out of scope**; they belong to dedicated e-invoicing compliance stacks.

***

### Detection

- Base64-wrapped binary TLV (tags 1–9, 1-byte tag ID + 1-byte length + value)
- Phase detection: `zatca_phase = 1` when only tags 1–5 are present; `zatca_phase = 2` when tags 6–9 are also present

### TLV Tag Layout

| Tag | Phase | Content |
|-----|-------|---------|
| 1 | 1 | Seller name (UTF-8, supports Arabic) |
| 2 | 1 | VAT registration number |
| 3 | 1 | Invoice timestamp (ISO 8601) |
| 4 | 1 | Invoice total |
| 5 | 1 | VAT total |
| 6 | 2 | XML invoice hash (Base64) |
| 7 | 2 | Digital signature (Base64) |
| 8 | 2 | Public key (Base64) |
| 9 | 2 | Certificate signature (Base64) |

### Extracted Fields

All fields use the `zatca_` prefix:

| Field | Description |
|-------|-------------|
| `zatca_seller_name` | Seller name (UTF-8) |
| `zatca_vat_number` | VAT registration number |
| `zatca_invoice_timestamp` | Invoice date/time |
| `zatca_invoice_total` | Invoice total (decimal) |
| `zatca_vat_total` | VAT total (decimal) |
| `zatca_phase` | `1` (Phase 1) or `2` (Phase 2) |
| `zatca_invoice_hash` | XML invoice hash — Phase 2 only, Base64 |
| `zatca_signature` | Digital signature — Phase 2 only, Base64 |
| `zatca_public_key` | Public key — Phase 2 only, Base64 |
| `zatca_certificate_signature` | Certificate signature — Phase 2 only, Base64 |

{% hint style="warning" %}
**Out of scope**: DocBits does not verify the cryptographic signature, hash or certificate chain. That verification is a dedicated compliance concern and should be handled by a ZATCA-certified e-invoicing stack.
{% endhint %}

### Sample API Response (Phase 1)

```json
{
  "zatca_seller_name": "شركة أكمي التجارية",
  "zatca_vat_number": "300123456700003",
  "zatca_invoice_timestamp": "2026-04-24T10:00:00",
  "zatca_invoice_total": 115.00,
  "zatca_vat_total": 15.00,
  "zatca_phase": 1
}
```

### How to enable

No standard-specific configuration is required. Parsing is covered by the general **Bar-Code / QR Code Extraction** module switch. See [How to enable Bar-Code / QR Code Extraction](README.md#how-to-enable-bar-code--qr-code-extraction) for the steps and the [overview of all Payment QR Code standards](README.md#payment-qr-code-standards).
