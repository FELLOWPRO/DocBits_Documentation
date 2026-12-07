---
description: Chile DTE has invoice, credit-note and despatch-guide entries.
---

# Chile

This page lists the Chile e-document formats that DocBits has configured, the exact format labels to search for in Settings, and which configuration components exist for each. How to check and test a format is described in the [overview](README.md#check-a-format-in-your-organization).

[All countries and support scope](README.md)

## Country explainer

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/en.mp4" %}

[Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/en.vtt)

## Variants and version limits

Chile DTE has invoice, credit-note and despatch-guide entries.

**Syntax:** XML

Select the business document type before checking fields. Invoice, credit note and delivery information use different mappings.

The tables reflect a configuration check from October 2026. They list available rules and configuration components, not a certification of every file, legal requirement or production rollout. See [how to read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Inspected rule and component matrix

| Exact format label        | Document type | Available components (C / T / P / E) |
| ------------------------- | ----------------- | -------------------- |
| `CHILE DTE FACTURA`       | `INVOICE`         | C / T / P / E        |
| `CHILE DTE GUIA DESPACHO` | `DELIVERY_NOTE`   | C / T / P / E        |
| `CHILE DTE NOTA CREDITO`  | `CREDIT_NOTE`     | C / T / P / E        |

C = classification, T = Transformation, P = Preview, E = Extraction Paths. A dash means no dedicated component was reported for this format and document type. Details: [read the component matrix](README.md#read-the-component-matrix-on-country-pages).

### Additional configuration labels

These labels have configuration entries but no standalone classification rule in the inspected catalogue. A generic family or identity refinement may select a compatible path. Their presence alone does not prove automatic detection of that publication or profile.

* `CHILE DTE`
* `CHILE FACTURA ELECTRONICA`

## Find the mapping in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-chile-en.png" alt="E-Doc list in Settings showing CHILE DTE FACTURA and its configuration components"><figcaption><p>The representative format in the E-Doc list with its configuration components. Other versions are listed in the matrix.</p></figcaption></figure>

## Test before rollout

Test a representative source file before relying on a format, as described in [Check a format in your organization](README.md#check-a-format-in-your-organization) and [Acceptance checks](README.md#acceptance-checks).

## Related format reference

* [🇨🇱 CHILE DTE](chile-dte.md)
