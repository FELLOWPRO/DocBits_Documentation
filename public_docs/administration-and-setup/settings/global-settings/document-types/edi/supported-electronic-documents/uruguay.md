---
description: >-
  Uruguay CFE has generic, 24 and 25 entries. E-Factura and E-Nota Credito are
  also listed.
---

# Uruguay

This page lists the Uruguay e-document formats that DocBits has configured, the exact format labels to search for in Settings, and which configuration components exist for each. How to check and test a format is described in the [overview](README.md#check-a-format-in-your-organization).

[All countries and support scope](README.md)

## Country explainer

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/en.mp4" %}

[Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/en.vtt)

## Variants and version limits

Uruguay CFE has generic, 24 and 25 entries. E-Factura and E-Nota Credito are also listed.

**Syntax:** XML

Credit-note entries lack dedicated extraction bundles in the inspected status. Confirm the CFE version and the effective invoice or credit-note mapping.

The tables reflect a configuration check from October 2026. They list available rules and configuration components, not a certification of every file, legal requirement or production rollout. See [how to read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Inspected rule and component matrix

| Exact format label       | Document type | Available components (C / T / P / E) |
| ------------------------ | ----------------- | -------------------- |
| `URUGUAY E-FACTURA`      | `CREDIT_NOTE`     | C / — / — / —        |
| `URUGUAY E-NOTA CREDITO` | `CREDIT_NOTE`     | C / — / — / —        |
| `URUGUAY CFE`            | `INVOICE`         | C / T / P / E        |
| `URUGUAY CFE 24`         | `INVOICE`         | C / T / P / E        |
| `URUGUAY CFE 25`         | `INVOICE`         | C / T / P / E        |
| `URUGUAY E-FACTURA`      | `INVOICE`         | C / T / P / E        |

C = classification, T = Transformation, P = Preview, E = Extraction Paths. A dash means no dedicated component was reported for this format and document type. Details: [read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Find the mapping in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-uruguay-en.png" alt="E-Doc list in Settings showing URUGUAY CFE 25 and its configuration components"><figcaption><p>The representative format in the E-Doc list with its configuration components. Other versions are listed in the matrix.</p></figcaption></figure>

## Test before rollout

Test a representative source file before relying on a format, as described in [Check a format in your organization](README.md#check-a-format-in-your-organization) and [Acceptance checks](README.md#acceptance-checks).

## Related format reference

* [🇺🇾 URUGUAY CFE](uruguay-cfe.md)
* [🇺🇾 URUGUAY CFE 24](uruguay-cfe-24.md)
* [🇺🇾 URUGUAY CFE 25](uruguay-cfe-25.md)
* [🇺🇾 URUGUAY E-FACTURA](uruguay-e-factura.md)
* [🇺🇾 URUGUAY E-NOTA CREDITO](uruguay-e-nota-credito.md)
