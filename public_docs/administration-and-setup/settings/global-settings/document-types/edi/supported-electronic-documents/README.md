---
description: >-
  Find the configured eDocs family, syntax, version and profile before testing
  document processing.
---

# eDocs formats, versions and country guides

Electronic invoices arrive in many formats. This page and the country guides help you find out whether DocBits has a configuration for the format you receive, which versions are available and where to find them in the settings. Start with the source document and the matching country guide. A country name alone does not identify a file format.

{% hint style="info" %}
The guides describe the available rules and configuration components, not a certification of every file, legal requirement or production rollout. Your organization can override the defaults.
{% endhint %}

## Read the support matrix correctly

A format has four independent properties. Examples:

* **Family:** the electronic-document format, for example XRechnung, Factur-X, KSeF or CFDI.
* **Syntax:** the actual payload, for example CII XML, UBL XML or a PDF with embedded XML. A PDF scan, JSON export or QR image is not an equivalent XML payload.
* **Version:** the declared publication or schema release, for example 3.0.2 for XRechnung. A generic family label does not establish support for every release.
* **Profile:** a business or data subset, for example BASIC, EN16931, EXTENDED or self-billing. A profile is not a publication version.

Every format in the country guides is shown with its **components**. Each component is a separate configuration step:

| Component | What it does |
| --- | --- |
| Recognition | DocBits identifies the file as this format and business document. |
| Transformation | Converts the source XML into a structured XML tree. |
| Preview | Defines the readable view of the document. |
| Extraction Paths | Fills DocBits fields and table columns from the transformed XML. |

A configured profile does not necessarily have its own recognition rule. The document type shown in a country guide is the type under which the configuration is looked up; a Transformation can still classify a credit note through an Invoice mapping, so test a credit note and check the stored type. Rendering or extracting a file also does not by itself verify all legal rules, signatures, tax clearance or network delivery.

## Important notes

* Catalogue entries describe available configuration. Check the effective rules in your organization and test representative source files before you rely on a format.
* File processing, legal validation and network transmission require separate checks.
* **Chorus Pro** is a transmission platform. Processing Factur-X or Peppol XML does not establish connectivity to Chorus Pro or tax clearance. Confirm the required connector, environment and transmission process separately.
* For an additional requirement, keep an original sample and identify its format, syntax, version, profile and business document type. Compare it with the country guide, then test the required extraction and export in your organization.
* Version references: [ZUGFeRD 2.5](zugferd-2-5.md), [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md).

## Country guides

The table links to the guide of each country or region and to one international guide. Each guide lists the exact format labels as they appear in DocBits, the document types and the available components.

| Country / region                                | Families and version scope |
| --- | --- |
| [Austria](austria.md)                           | ebInterface 4.3, 5.0, 6.0 and 6.1 have separate entries. |
| [Denmark](denmark.md)                           | OIOUBL 2.1 is the named Danish entry. |
| [Finland](finland.md)                           | Finvoice 1.3, 2.0, 2.01 and 3.0 have separate entries. TEAPPSXML is another family. |
| [France](france.md)                             | Factur-X has generic and release-specific entries, including 1.0.05, 1.08 and 1.09. VRBL FR CIUS 1.0 is separate. |
| [Germany](germany.md)                           | XRechnung has thirteen version labels from 1.0 to 3.0.2, each in CII and UBL. ZUGFeRD includes legacy profiles and 2.5 CII and UBL entries. |
| [Italy](italy.md)                               | FatturaPA is the configured Italian family. |
| [Netherlands](netherlands.md)                   | SI-UBL 2.0 has a dedicated entry. |
| [Norway](norway.md)                             | EHF Invoice 3.0 is listed alongside EHF Order, Order Response and Despatch Advice. |
| [Poland](poland.md)                             | KSeF has generic, FA2 and FA3 entries. |
| [Slovenia](slovenia.md)                         | e-SLOG 1.6 and 2.0 have separate entries. |
| [Spain](spain.md)                               | Facturae has generic, 3.2, 3.2.1 and 3.2.2 entries. |
| [Sweden](sweden.md)                             | Svefaktura 1.0 is the named Swedish entry. |
| [Australia](australia.md)                       | PINT A-NZ has invoice and credit-note rule entries shared with New Zealand. |
| [New Zealand](new-zealand.md)                   | PINT A-NZ has invoice and credit-note rule entries shared with Australia. |
| [India](india.md)                               | India GST E-Invoice and GST CreditNote have separate entries. |
| [Indonesia](indonesia.md)                       | Indonesia E-Faktur is the configured family. |
| [China](china.md)                               | The catalogue includes Fapiao, E-Fapiao, General VAT Invoice and Special VAT Invoice. |
| [Japan](japan.md)                               | JP PINT and JP PINT Self-Billing are separate entries. |
| [South Korea](korea.md)                         | Korea E-Tax Invoice and Korea NTS are configured families. |
| [Malaysia](malaysia.md)                         | MyInvois has invoice and credit-note rule entries. |
| [Philippines](philippines.md)                   | Philippines EIS is the configured family. |
| [Singapore](singapore.md)                       | InvoiceNow has invoice and credit-note entries; InvoiceNow SG is another configured label. |
| [Taiwan](taiwan.md)                             | Taiwan eGUI is the configured family. |
| [Thailand](thailand.md)                         | Thailand E-Tax Invoice is the configured family. |
| [Vietnam](vietnam.md)                           | Vietnam E-Invoice is the configured family. |
| [Argentina](argentina.md)                       | Argentina AFIP and Factura Electronica are configured labels. |
| [Brazil](brazil.md)                             | Brazil has NF-e, NFC-e, CT-e, NFS-e and SPED NFS-e entries. NFS-e includes versions 1.00 and 2.00 to 2.04; SPED includes 1.00.02 and 1.01. |
| [Chile](chile.md)                               | Chile DTE has invoice, credit-note and despatch-guide entries. |
| [Colombia](colombia.md)                         | Colombia Factura Electronica and Documento Soporte have separate entries. |
| Costa Rica                                      | No Costa Rica-specific format entry is configured at present. Current built-in processing is not confirmed: ask support to verify the deployed mapping and test a representative source file before rollout. |
| [Ecuador](ecuador.md)                           | Ecuador SRI has generic, 1.0.0, 1.1.0, 2.0.0 and 2.1.0 entries. Withholding is a separate document type. |
| [Mexico](mexico.md)                             | Mexico CFDI 3.3 and 4.0 have separate entries. |
| [Paraguay](paraguay.md)                         | Paraguay DTE, SIFEN and SIFEN 150 are configured labels. |
| [Peru](peru.md)                                 | Peru CPE has generic, UBL 2.0 and UBL 2.1 entries. Factura Electronica is another label. |
| [Uruguay](uruguay.md)                           | Uruguay CFE has generic, 24 and 25 entries. E-Factura and E-Nota Credito are also listed. |
| [Kazakhstan](kazakhstan.md)                     | Kazakhstan ESF is the configured family. |
| [Saudi Arabia](saudi-arabia.md)                 | ZATCA Fatoorah, Reporting, Simplified and Tax Invoice have separate entries. |
| [Turkey](turkey.md)                             | Turkey E-Fatura and E-Arsiv are separate configured families. |
| [United Arab Emirates](united-arab-emirates.md) | UAE VAT Invoice is the configured label. |
| [International](international.md)               | International entries include Peppol BIS 3.0, UBL 2.1, pure CII, EDI, INVOIC02, cXML, OCI, BOD and SPS Commerce RSX 7.7.4. |

## Factur-X / ZUGFeRD: do not invent a publication version

A harmonized CII Guideline ID can identify a family and profile while sharing the same 1p0 marker across several releases. Factur-X XMP Version 1.0 is a schema marker, not a publication such as 1.08 or 1.09. ZUGFeRD XMP can declare its version. When authoritative metadata is absent, keep the generic family result and confirm the original file with the sender.

MINIMUM and BASIC WL can omit line-item information needed downstream. BASIC, EN16931/COMFORT and EXTENDED offer different data coverage. A more extensive profile can carry fields that your extraction mapping does not use. Check required fields with actual examples.

## Read the component matrix on country pages

Each country guide lists exact format labels, the document type they apply to, and which configuration components exist:

* **C** = classification (recognizes the file as this format), **T** = Transformation, **P** = Preview, **E** = Extraction Paths.
* A dash means the check did not report a dedicated component for this exact format and document type. It does not rule out a shared or fallback mapping. Verify the effective mapping with a representative file before relying on it.
* The document type is the lookup key for the rule (for example `INVOICE` or `CREDIT_NOTE`). It does not guarantee the final stored invoice type: a transformation can classify a credit note through an `INVOICE` mapping.

## Check a format in your organization

1. Keep the original XML or the PDF with its embedded XML. Read the namespace, schema or customization identifier and the declared version/profile.
2. Open **Settings → Document Processing → Document Types**, select the applicable business document (for example **Invoice**) and open **E-Doc**. Search for the exact electronic-document format shown in the guide.
3. Check the effective Default or Custom source and its active configuration version. Inspect Transformation, Preview and Extraction Paths. Saving a draft does not activate it.
4. Test representative source files for each syntax, version and business document you need. Verify key fields, amounts, tax, invoice/credit-note classification and the ERP export.
5. Confirm validation policy and transport separately. Preserve custom mappings and check approvals and export history before restarting existing documents.

For credit notes that show up as invoices and for safe activation of a change, see [Acceptance checks](../credit-note-recognized-as-invoice.md).

To review or change formats with an AI assistant, see [Configure DocBits with Claude or Codex](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). It covers the connection, copyable prompts, previews, versioned changes, checks and rollback.
