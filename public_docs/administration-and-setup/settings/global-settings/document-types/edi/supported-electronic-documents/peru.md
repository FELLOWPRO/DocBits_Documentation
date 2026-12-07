---
description: >-
  Peru CPE has generic, UBL 2.0 and UBL 2.1 entries. Factura Electronica is
  another label.
---

# Peru

This page lists the Peru e-document formats that DocBits has configured, the exact format labels to search for in Settings, and which configuration components exist for each. How to check and test a format is described in the [overview](README.md#check-a-format-in-your-organization).

[All countries and support scope](README.md)

## Country explainer

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_peru/v2/en.mp4" %}

[Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_peru/v2/en.vtt)

## Variants and version limits

Peru CPE has generic, UBL 2.0 and UBL 2.1 entries. Factura Electronica is another label.

**Syntax:** UBL XML

Select the actual UBL version and document structure. Processing a file does not prove acceptance by SUNAT.

The tables reflect a configuration check from October 2026. They list available rules and configuration components, not a certification of every file, legal requirement or production rollout. See [how to read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Inspected rule and component matrix

| Exact format label         | Document type | Available components (C / T / P / E) |
| -------------------------- | ----------------- | -------------------- |
| `PERU CPE`                 | `INVOICE`         | C / T / P / E        |
| `PERU CPE UBL 2.0`         | `INVOICE`         | C / T / P / E        |
| `PERU CPE UBL 2.1`         | `INVOICE`         | C / T / P / E        |
| `PERU FACTURA ELECTRONICA` | `INVOICE`         | C / T / P / E        |

C = classification, T = Transformation, P = Preview, E = Extraction Paths. A dash means no dedicated component was reported for this format and document type. Details: [read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Find the mapping in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-peru-en.png" alt="E-Doc list in Settings showing PERU CPE UBL 2.1 and its configuration components"><figcaption><p>The representative format in the E-Doc list with its configuration components. Other versions are listed in the matrix.</p></figcaption></figure>

## Test before rollout

Test a representative source file before relying on a format, as described in [Check a format in your organization](README.md#check-a-format-in-your-organization) and [Acceptance checks](README.md#acceptance-checks).

## Related format reference

* [🇵🇪 PERU CPE](peru-cpe.md)
* [🇵🇪 PERU CPE UBL 2.0](peru-cpe-ubl-2-0.md)
* [🇵🇪 PERU CPE UBL 2.1](peru-cpe-ubl-2-1.md)
* [🇵🇪 PERU FACTURA ELECTRONICA](peru-factura-electronica.md)
