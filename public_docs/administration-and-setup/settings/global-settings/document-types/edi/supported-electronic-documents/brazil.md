---
description: >-
  Brazil has NF-e, NFC-e, CT-e, NFS-e and SPED NFS-e entries. NFS-e includes
  versions 1.00 and 2.00 to 2.04; SPED includes 1.00.02 and 1.01.
---

# Brazil

This page lists the Brazil e-document formats that DocBits has configured, the exact format labels to search for in Settings, and which configuration components exist for each. How to check and test a format is described in the [overview](README.md#check-a-format-in-your-organization).

[All countries and support scope](README.md)

## Country explainer

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_brazil/v2/en.mp4" %}

[Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_brazil/v2/en.vtt)

## Variants and version limits

Brazil has NF-e, NFC-e, CT-e, NFS-e and SPED NFS-e entries. NFS-e includes versions 1.00 and 2.00 to 2.04; SPED includes 1.00.02 and 1.01.

**Syntax:** XML

These are different document families: NF-e (goods and interstate commerce), NFC-e, CT-e and NFS-e (service invoices). A configured NFS-e version does not certify every municipal schema or every national service-invoice layout.

The tables reflect a configuration check from October 2026. They list available rules and configuration components, not a certification of every file, legal requirement or production rollout. See [how to read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Inspected rule and component matrix

| Exact format label          | Document type | Available components (C / T / P / E) |
| --------------------------- | ----------------- | -------------------- |
| `BRAZIL CT-E`               | `INVOICE`         | C / T / P / E        |
| `BRAZIL NF-E`               | `INVOICE`         | C / T / P / E        |
| `BRAZIL NF-E (Import)`      | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFC-E`              | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E`              | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 1.00`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.00`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.01`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.02`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.03`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL NFS-E 2.04`         | `INVOICE`         | C / T / P / E        |
| `BRAZIL SPED NFS-E 1.00.02` | `INVOICE`         | C / T / P / E        |
| `BRAZIL SPED NFS-E 1.01`    | `INVOICE`         | C / T / P / E        |

C = classification, T = Transformation, P = Preview, E = Extraction Paths. A dash means no dedicated component was reported for this format and document type. Details: [read the component matrix](README.md#read-the-component-matrix-on-country-pages).

## Find the mapping in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-brazil-en.png" alt="E-Doc list in Settings showing BRAZIL NFS-E and its configuration components"><figcaption><p>The representative format in the E-Doc list with its configuration components. Other versions are listed in the matrix.</p></figcaption></figure>

## Test before rollout

Test a representative source file before relying on a format, as described in [Check a format in your organization](README.md#check-a-format-in-your-organization) and [Acceptance checks](README.md#acceptance-checks).

## Related format reference

* [🇧🇷 BRAZIL NF-E](brazil-nfe.md)
* [🇧🇷 BRAZIL NFC-E](brazil-nfce.md)
* [🇧🇷 BRAZIL CT-E](brazil-cte.md)
* [🇧🇷 BRAZIL NFS-E](brazil-nfse.md)
