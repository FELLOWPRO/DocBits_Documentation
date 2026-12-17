# EMVCo MPM (Merchant-Presented Mode)

{% hint style="info" %}
This page is a reference for the extracted field names, which are returned in the document API response. It is mainly useful for integration partners and for mapping fields in exports and validation.
{% endhint %}

## Overview

**EMVCo MPM** (Merchant-Presented Mode) is the global QR code specification maintained by EMVCo — the same body behind chip-card and contactless payment standards. A single TLV (Tag-Length-Value) envelope is shared across more than a dozen national instant-payment schemes, so one parser unlocks **Pix** (Brazil), **UPI** (India), **PayNow** (Singapore), **PromptPay** (Thailand), **QRIS** (Indonesia), **QR Ph** (Philippines), **VietQR** (Vietnam), **FPS** (Hong Kong), **DuitNow** (Malaysia), **NETS** (Singapore) and many more.

These codes are relevant only if your documents actually carry them; they are recognised automatically and ignored otherwise.

### Feature Overview

Every EMVCo MPM payload shares the same wrapper: it begins with `000201` (Payload Format Indicator = 01) and ends with `6304<CRC>` where `<CRC>` is a 4-hex CRC16-CCITT-FALSE checksum. Inside, TLV-encoded tags 26–51 carry **Merchant Account Info** templates identified by a **GUI sub-tag** — that GUI tag is how DocBits detects which national scheme the QR belongs to. The CRC is validated and the result is exposed as a boolean so merchants can detect tampered or damaged QR codes.

***

### Detection

- Magic shape: starts with `000201` and ends with `6304<4-hex CRC16-CCITT-FALSE>`
- Generic TLV (Tag-Length-Value) decoder walks every tag
- National schemes are identified by the **GUI sub-tag** inside the Merchant Account Info templates (tags 26–51)

### Recognised National Schemes

| GUI sub-tag | Scheme | Country |
|-------------|--------|---------|
| `br.gov.bcb.pix` | **Pix** | Brazil |
| `UPI` | **UPI** | India |
| `SG.PAYNOW` | **PayNow / SGQR** | Singapore |
| `SG.COM.NETS` | **NETS** | Singapore |
| `HK.COM.HKICL.FPS` | **FPS** | Hong Kong |
| `ID.CO.QRIS.WWW` | **QRIS** | Indonesia |
| `COM.BDO.QRPH` / `COM.BPI.QRPH` / `PH.PPMI.P2MEMV` | **QR Ph** | Philippines |
| `COM.QRCODE.TELLUSBANGKOK` + AID `A000000677010111` | **PromptPay** | Thailand |
| `A000000727` | **VietQR** | Vietnam |

Unrecognised GUI / AID values still parse — the extractor falls back to the generic EMVCo MPM field set.

### Extracted Fields

All fields use the `emvmpm_` prefix:

| Field | Description |
|-------|-------------|
| `emvmpm_scheme` | Detected national scheme (e.g. `pix`, `upi`, `paynow`, `qris`, `promptpay`, `vietqr`, `fps`, `qrph`, `nets`) or `generic` |
| `emvmpm_merchant_name` | Merchant name (tag 59) |
| `emvmpm_merchant_city` | Merchant city (tag 60) |
| `emvmpm_country_code` | Country code ISO 3166 alpha-2 (tag 58) |
| `emvmpm_amount` | Transaction amount (decimal, tag 54) |
| `emvmpm_currency` | Currency alpha-3 (converted from the tag-53 numeric code) |
| `emvmpm_additional_data` | Nested object: bill number, reference label, terminal label, purpose of transaction (tag 62 sub-tags) |
| `emvmpm_crc16_valid` | Boolean — `true` if the CRC16 checksum matches |

### Sample API Response (Pix)

```json
{
  "emvmpm_scheme": "pix",
  "emvmpm_merchant_name": "ACME COMERCIO LTDA",
  "emvmpm_merchant_city": "SAO PAULO",
  "emvmpm_country_code": "BR",
  "emvmpm_amount": 125.00,
  "emvmpm_currency": "BRL",
  "emvmpm_additional_data": {
    "reference_label": "PEDIDO-2026-0427"
  },
  "emvmpm_crc16_valid": true
}
```

### How to enable

No standard-specific configuration is required. Parsing is covered by the general **Bar-Code / QR Code Extraction** module switch. See [How to enable Bar-Code / QR Code Extraction](README.md#how-to-enable-bar-code--qr-code-extraction) for the steps and the [overview of all Payment QR Code standards](README.md#payment-qr-code-standards).
