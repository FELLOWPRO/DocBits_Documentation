---
description: Paraguay DTE, SIFEN and SIFEN 150 are configured labels.
---

# Paraguay

This page lists the Paraguay e-document formats that DocBits has configured, the exact format labels to search for in Settings, and which configuration components exist for each. How to check and test a format is described in the [overview](README.md#check-a-format-in-your-organization).

[All countries and support scope](README.md)

## Country explainer

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_paraguay/v2/en.mp4" %}

[Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_paraguay/v2/en.vtt)

## Variants and version limits

Paraguay DTE, SIFEN and SIFEN 150 are configured labels.

**Syntax:** XML

Credit-note classification entries lack dedicated extraction bundles in the inspected status. Verify the effective mapping and do not treat the labels as interchangeable.

The tables reflect a configuration check from October 2026. They list available rules and configuration components, not a certification of every file, legal requirement or production rollout. See [how to read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Inspected rule and component matrix

| Exact format label   | Document type | Available components (C / T / P / E) |
| -------------------- | ----------------- | -------------------- |
| `PARAGUAY DTE`       | `CREDIT_NOTE`     | C / — / — / —        |
| `PARAGUAY SIFEN`     | `CREDIT_NOTE`     | C / — / — / —        |
| `PARAGUAY DTE`       | `INVOICE`         | C / T / P / E        |
| `PARAGUAY SIFEN`     | `INVOICE`         | C / T / P / E        |
| `PARAGUAY SIFEN 150` | `INVOICE`         | C / T / P / E        |

C = classification, T = Transformation, P = Preview, E = Extraction Paths. A dash means no dedicated component was reported for this format and document type. Details: [read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Find the mapping in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-paraguay-en.png" alt="E-Doc list in Settings showing PARAGUAY SIFEN 150 and its configuration components"><figcaption><p>The representative format in the E-Doc list with its configuration components. Other versions are listed in the matrix.</p></figcaption></figure>

## Test before rollout

Test a representative source file before relying on a format, as described in [Check a format in your organization](README.md#check-a-format-in-your-organization) and [Acceptance checks](README.md#acceptance-checks).

## Related format reference

* [🇵🇾 PARAGUAY DTE](paraguay-dte.md)
* [🇵🇾 PARAGUAY SIFEN](paraguay-sifen.md)
* [🇵🇾 PARAGUAY SIFEN 150](paraguay-sifen-150.md)
