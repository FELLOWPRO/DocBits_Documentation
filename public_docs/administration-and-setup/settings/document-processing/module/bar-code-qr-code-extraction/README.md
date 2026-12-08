# Bar-Code / QR Code Extraction

## **Overview**

This module extracts information from **barcodes and QR codes** embedded in documents during processing. One switch activates extraction for both kinds of code. The extracted values can be used for matching, validation and export, for assigning a value to a field, and for splitting multi-page scans into separate documents.

{% hint style="info" %}
**Related:** To manually read a barcode/QR value while validating a document and assign it to a field, see [Barcode Assignment](../barcode-assignment.md).
{% endhint %}

## How to Enable Bar-Code / QR Code Extraction

To enable the Bar-Code / QR Code Extraction feature, follow these steps:

1. **Navigate to Settings**:
   * From the Dashboard, go to **Settings**.
   * Select **Document Processing** (sidebar group **Document Processing**) and then choose **Module** and open **Document Integration**.
2. **Enable the Feature**:
   * In the **Document Type** card, locate the **Bar-Code/QR Code extraction** option.
   * Toggle the slider to enable it. The field **Select** then appears; choose the code types DocBits should read.

## **Supported Code Types**

DocBits supports extraction of the following code types:

* **QR-CODE**
* **EAN-2**, **EAN-5**, **EAN-8**, **EAN-13**
* **UPC-A**, **UPC-E**
* **ISBN-10**, **ISBN-13**
* **COMPOSITE**
* **I25**
* **DATABAR**, **DATABAR-EXP**
* **CODABAR**
* **CODE-39**, **CODE-93**, **CODE-128**
* **PDF-417**
* **SQ-CODE**

## Payment QR Code Standards

Beyond generic QR decoding, DocBits recognises **seven distinct Payment QR Code standards** and auto-extracts their payment fields into the document API response. Every standard comes with its own field prefix (for example `swissqr_*`, `girocode_*`), so the values are available for matching, validation and export without manual decoding.

| # | Standard | Region | Field prefix | Typical use |
|---|----------|--------|--------------|-------------|
| 1 | [Swiss QR Bill](swiss-qr-code.md) | Switzerland | `swissqr_*` | Every Swiss invoice since 2020 |
| 2 | [GiroCode (EPC069-12)](girocode.md) | DE, AT, NL, BE, FI | `girocode_*` | SEPA payments |
| 3 | [SPAYD / SPD](spayd.md) | CZ, partially SK | `spayd_*` | Czech Banking Association standard |
| 4 | [PagoPA](pagopa.md) | IT (public admin) | `pagopa_*` | Mandatory on Italian PA invoices |
| 5 | [Crypto Payment URIs](crypto-uris.md) | Global crypto | `crypto_*` | Bitcoin, Lightning, Ethereum, Zcash, Litecoin |
| 6 | [EMVCo MPM](emvco-mpm.md) | BR, IN, SG, TH, MY, ID, PH, VN, HK + more | `emvmpm_*` | Pix, UPI, PayNow, PromptPay, QRIS, QR Ph, VietQR, FPS |
| 7 | [ZATCA Fatoora](zatca-fatoora.md) | Saudi Arabia | `zatca_*` | Mandatory on every KSA invoice |

**Detection is automatic.** Each decoded QR string is inspected for its magic prefix (e.g. `SPC\n0200` for Swiss QR Bill v2.0, `PAGOPA|002|` for PagoPA) and only recognised standards are parsed into structured fields.

## Barcode Assignment

Barcode Assignment lets validators assign an extracted barcode value to a document field, such as PO Number or Invoice Number, during field validation. It has its own switch under **Settings → Document Processing → Module**. See [Barcode Assignment](../barcode-assignment.md).

## Split documents by barcode / QR code

You can split a multi-page document into separate documents whenever a page carries a matching barcode.

1. Go to **Settings → Document Processing → Classification and Extraction**.
2. Locate the **Document Splitting** option.
3. For **Split**, select **Split by Barcode / QR Code**.
4. For **Barcode Type**, choose one or more of the supported code types listed above.
5. For **Barcode Pattern**, define the pattern that triggers a split. This can be a fixed string or a regular expression, for example `^INV\d{6}$` to match barcodes such as `INV123456`.

During processing, each page that contains a matching barcode starts a **new document**.
