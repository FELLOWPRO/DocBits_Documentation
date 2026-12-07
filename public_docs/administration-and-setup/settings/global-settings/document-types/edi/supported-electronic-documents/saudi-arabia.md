---
description: ZATCA Fatoorah, Reporting, Simplified and Tax Invoice have separate entries.
---

# Saudi Arabia

This page lists the Saudi Arabia e-document formats that DocBits has configured, the exact format labels to search for in Settings, and which configuration components exist for each. How to check and test a format is described in the [overview](README.md#check-a-format-in-your-organization).

[All countries and support scope](README.md)

## Country explainer

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_saudi_arabia/v2/en.mp4" %}

[Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_saudi_arabia/v2/en.vtt)

## Variants and version limits

ZATCA Fatoorah, Reporting, Simplified and Tax Invoice have separate entries.

**Syntax:** UBL XML

These labels describe different processes and invoice variants. Parsing does not prove signing, clearance or reporting through ZATCA.

The tables reflect a configuration check from October 2026. They list available rules and configuration components, not a certification of every file, legal requirement or production rollout. See [how to read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Inspected rule and component matrix

| Exact format label  | Document type | Available components (C / T / P / E) |
| ------------------- | ----------------- | -------------------- |
| `ZATCA FATOORAH`    | `INVOICE`         | C / T / P / E        |
| `ZATCA REPORTING`   | `INVOICE`         | C / T / P / E        |
| `ZATCA SIMPLIFIED`  | `INVOICE`         | C / T / P / E        |
| `ZATCA TAX INVOICE` | `INVOICE`         | C / T / P / E        |

C = classification, T = Transformation, P = Preview, E = Extraction Paths. A dash means no dedicated component was reported for this format and document type. Details: [read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Find the mapping in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-saudi-arabia-en.png" alt="E-Doc list in Settings showing ZATCA TAX INVOICE and its configuration components"><figcaption><p>The representative format in the E-Doc list with its configuration components. Other versions are listed in the matrix.</p></figcaption></figure>

## Test before rollout

Test a representative source file before relying on a format, as described in [Check a format in your organization](README.md#check-a-format-in-your-organization) and [Acceptance checks](README.md#acceptance-checks).

## Related format reference

* [🇸🇦 ZATCA FATOORAH](zatca-fatoorah.md)
* [🇸🇦 ZATCA REPORTING](zatca-reporting.md)
* [🇸🇦 ZATCA SIMPLIFIED](zatca-simplified.md)
* [🇸🇦 ZATCA TAX INVOICE](zatca-tax-invoice.md)
