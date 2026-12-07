---
description: >-
  International entries include Peppol BIS 3.0, UBL 2.1, pure CII, EDI,
  INVOIC02, cXML, OCI, BOD and SPS Commerce RSX 7.7.4.
---

# International

This page lists the International e-document formats that DocBits has configured, the exact format labels to search for in Settings, and which configuration components exist for each. How to check and test a format is described in the [overview](README.md#check-a-format-in-your-organization).

[All countries and support scope](README.md)

## Country explainer

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_international/v2/en.mp4" %}

[Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_international/v2/en.vtt)

## Variants and version limits

International entries include Peppol BIS 3.0, UBL 2.1, pure CII, EDI, INVOIC02, cXML, OCI, BOD and SPS Commerce RSX 7.7.4.

**Syntax:** UBL / CII / EDI / cXML

Invoice, order, response and despatch mappings are distinct. File processing does not itself provide a Peppol access point or trading-partner connectivity.

The tables reflect a configuration check from October 2026. They list available rules and configuration components, not a certification of every file, legal requirement or production rollout. See [how to read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## What the format families are

* **Peppol BIS 3.0 and the other Peppol entries:** documents in the Peppol business specifications (invoice, order, order response, despatch advice), based on UBL XML.
* **UBL 2.1 and pure CII:** two XML syntaxes for electronic invoices and credit notes. The pure CII entries are listed per release (D16B to D24B) and for EU and non-EU variants.
* **EDI and INVOIC02:** classic EDI-style purchase order, order confirmation and invoice messages.
* **cXML and OCI:** purchase-order and order-confirmation formats used by procurement and punch-out catalogs.
* **BOD:** Business Object Documents (purchase order). The entry named `BOD` has classification only; `PURCHASE ORDER BOD` has all components.
* **SPS Commerce RSX 7.7.4:** a trading-partner XML format; see the matrix for its document types.

## Inspected rule and component matrix

| Exact format label                | Document type               | Available components (C / T / P / E) |
| --------------------------------- | ------------------------------- | -------------------- |
| `BOD`                             | `PURCHASE_ORDER`                | C / — / — / —        |
| `CXML ORDER CONFIRMATION`         | `ORDER_CONFIRMATION`            | C / T / P / E        |
| `CXML PURCHASE ORDER`             | `PURCHASE_ORDER`                | C / T / P / E        |
| `EDI`                             | `PURCHASE_ORDER`                | C / T / P / E        |
| `EDI`                             | `ORDER_CONFIRMATION`            | C / T / P / E        |
| `EDI`                             | `INVOICE`                       | C / T / P / E        |
| `INVOIC02`                        | `INVOICE`                       | C / T / P / E        |
| `OCI CATALOG ORDER`               | `PURCHASE_ORDER`                | C / T / P / E        |
| `PEPPOL BIS 3.0`                  | `INVOICE`                       | C / T / P / E        |
| `PEPPOL DESPATCH ADVICE 3.0`      | `DELIVERY_NOTE`                 | C / T / P / E        |
| `PEPPOL ORDER 3.0`                | `PURCHASE_ORDER`                | C / T / P / E        |
| `PEPPOL ORDER RESPONSE 3.0`       | `ORDER_CONFIRMATION`            | C / T / P / E        |
| `PURCHASE ORDER BOD`              | `PURCHASE_ORDER`                | C / T / P / E        |
| `PURE CII D16B EU`                | `INVOICE`                       | C / T / P / E        |
| `PURE CII D16B EU CREDITNOTE`     | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D16B NON-EU`            | `INVOICE`                       | C / T / P / E        |
| `PURE CII D16B NON-EU CREDITNOTE` | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D22B EU`                | `INVOICE`                       | C / T / P / E        |
| `PURE CII D22B EU CREDITNOTE`     | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D22B NON-EU`            | `INVOICE`                       | C / T / P / E        |
| `PURE CII D22B NON-EU CREDITNOTE` | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D23B EU`                | `INVOICE`                       | C / T / P / E        |
| `PURE CII D23B EU CREDITNOTE`     | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D23B NON-EU`            | `INVOICE`                       | C / T / P / E        |
| `PURE CII D23B NON-EU CREDITNOTE` | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D24B EU`                | `INVOICE`                       | C / T / P / E        |
| `PURE CII D24B EU CREDITNOTE`     | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII D24B NON-EU`            | `INVOICE`                       | C / T / P / E        |
| `PURE CII D24B NON-EU CREDITNOTE` | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII V1 EU`                  | `INVOICE`                       | C / T / P / E        |
| `PURE CII V1 EU CREDITNOTE`       | `CREDIT_NOTE`                   | C / T / P / E        |
| `PURE CII V1 NON-EU`              | `INVOICE`                       | C / T / P / E        |
| `PURE CII V1 NON-EU CREDITNOTE`   | `CREDIT_NOTE`                   | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `PURCHASE_ORDER_ACKNOWLEDGMENT` | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `ADVANCE_SHIP_NOTICE`           | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `PURCHASE_ORDER`                | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `INVOICE`                       | C / T / P / E        |
| `SPS COMMERCE RSX 7.7.4`          | `PURCHASE_ORDER_CHANGE`         | C / T / P / E        |
| `UBL 2.1`                         | `INVOICE`                       | C / T / P / E        |
| `UBL 2.1 CREDITNOTE`              | `CREDIT_NOTE`                   | C / T / P / E        |
| `UBL 2.1 DESPATCH ADVICE`         | `DELIVERY_NOTE`                 | C / T / P / E        |
| `UBL 2.1 ORDER`                   | `PURCHASE_ORDER`                | C / T / P / E        |
| `UBL 2.1 ORDER RESPONSE`          | `ORDER_CONFIRMATION`            | C / T / P / E        |

C = classification, T = Transformation, P = Preview, E = Extraction Paths. A dash means no dedicated component was reported for this format and document type. Details: [read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Find the mapping in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-international-en.png" alt="E-Doc list in Settings showing UBL 2.1 and its configuration components"><figcaption><p>The representative format in the E-Doc list with its configuration components. Other versions are listed in the matrix.</p></figcaption></figure>

## Test before rollout

Test a representative source file before relying on a format, as described in [Check a format in your organization](README.md#check-a-format-in-your-organization) and [Acceptance checks](README.md#acceptance-checks).

## Related format reference

* [INVOIC02](invoic02.md)
* [🇪🇺 PEPPOL BIS 3.0](peppol-bis-3-0.md)
* [SPS COMMERCE RSX 7.7.4](sps-commerce-rsx-7-7-4.md)
* [UBL 2.1](ubl-2-1.md)
