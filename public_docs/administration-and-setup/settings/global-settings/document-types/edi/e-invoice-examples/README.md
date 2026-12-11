# E-Invoice examples

See [E-Invoice Validation with KoSIT rules](../../../../document-processing/e-documents/validation-rules/README.md) to find out which checks run and when an error stops processing.

This page shows what an e-invoice looks like after DocBits has processed it and exported it to the target systems: the document management system (IDM), Infor ERP / SAP and Infor M3. Each format below has an example input file you can download and screenshots of the result. The screenshots are historical examples from the external systems; their interface language and layout can differ from your installation, and your own fields depend on your export configuration. For the field mapping of the XRechnung CII formats, see the [XRechnung overview](../xrechnung/README.md).

{% embed url="https://youtu.be/li8KjWO18eU" %}
DocBits E-Invoice Tutorial: Process XRechnung & ZUGFeRD/Factur-X, Validate Data & Automate Workflows
{% endembed %}

| Format | Syntax | Example file | Export screenshots |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | not available | below on this page |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | below on this page |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | below on this page |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | below on this page |
| XRechnung Cross Industry Invoice | CII | `INVOICE_uncefact.xml` | below on this page |
| FacturX | CII (PDF with embedded XML) | `extended.xml`, `Basic.xml` | below on this page |


## XRechnung 1.2 and 2.0

**XRechnung UBL 1.2** example file:

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[How the file gets exported (1.2)](xrechnung-1.2.md)

**XRechnung UBL 2.0** example file:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[How the file gets exported (2.0)](xrechnung-2.0.md)

## XRechnung 2.1

No example file is available for this version.

**Exports to the document management system (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Infor IDM document view with the Attributes tab showing invoice fields, supplier details and the PDF preview of a sample invoice"><figcaption><p>Infor IDM document view with the Attributes tab showing invoice fields, supplier details and the PDF preview of a sample invoice</p></figcaption></figure>

**Exported to Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Infor received purchase invoice form for a sample invoice with general data, dates, amounts and a tax lines tab"><figcaption><p>Infor received purchase invoice form for a sample invoice with general data, dates, amounts and a tax lines tab</p></figcaption></figure>

**Exported to Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="APS450 supplier invoice list showing the exported sample invoice with amount 1514,87 EUR"><figcaption><p>APS450 supplier invoice list showing the exported sample invoice with amount 1514,87 EUR</p></figcaption></figure>

## XRechnung 2.2

Example file:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Exports to the document management system (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Infor IDM document view of the exported invoice with PDF preview and Attributes tab showing invoice number, dates and totals"><figcaption><p>Infor IDM document view of the exported invoice with PDF preview and Attributes tab showing invoice number, dates and totals</p></figcaption></figure>

**Exported to Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Infor ERP / SAP received purchase invoice with invoice data, amounts and the Tax Lines by External Invoice tab"><figcaption><p>Infor ERP / SAP received purchase invoice with invoice data, amounts and the Tax Lines by External Invoice tab</p></figcaption></figure>

**Exported to Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Infor M3 supplier invoice list row for supplier a sample supplier with amount 357,00 EUR"><figcaption><p>Infor M3 supplier invoice list row for supplier a sample supplier with amount 357,00 EUR</p></figcaption></figure>

## XRechnung 2.3

Example file:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Exports to the document management system (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="IDM document with the attributes tab showing invoice number, dates, purchase order, net, tax and total amounts and supplier a sample supplier next to the invoice preview"><figcaption><p>IDM document with the attributes tab showing invoice number, dates, purchase order, net, tax and total amounts and supplier a sample supplier next to the invoice preview</p></figcaption></figure>

**Exported to Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Infor ERP / SAP received purchase invoice with invoice data, dates, amounts of 8.980,00 EUR and a tax line for tax code 004"><figcaption><p>Infor ERP / SAP received purchase invoice with invoice data, dates, amounts of 8.980,00 EUR and a tax line for tax code 004</p></figcaption></figure>

**Exported to Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Infor M3 supplier invoice list row for a sample invoice from a sample supplier, amount 10686,20 EUR, type 20-Supplier invoice"><figcaption><p>Infor M3 supplier invoice list row for a sample invoice from a sample supplier, amount 10686,20 EUR, type 20-Supplier invoice</p></figcaption></figure>

## XRechnung 3.0

Example file:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Exports to the document management system (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="IDM document view with the rendered invoice PDF and the Attributes tab showing invoice number, dates, amounts and currency"><figcaption><p>IDM document view with the rendered invoice PDF and the Attributes tab showing invoice number, dates, amounts and currency</p></figcaption></figure>

**Exported to Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Infor ERP / SAP received purchase invoice with invoice data, amounts and a tax line for Germany"><figcaption><p>Infor ERP / SAP received purchase invoice with invoice data, amounts and a tax line for Germany</p></figcaption></figure>

**Exported to Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Infor M3 supplier invoice list row with supplier invoice number, payee, supplier name, amount in EUR and dates"><figcaption><p>Infor M3 supplier invoice list row with supplier invoice number, payee, supplier name, amount in EUR and dates</p></figcaption></figure>

## XRechnung Cross Industry Invoice

Example file:

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Exports to the document management system (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Infor document attributes for a sample invoice showing the values extracted by DocBits"><figcaption><p>Infor document attributes for a sample invoice showing the values extracted by DocBits</p></figcaption></figure>

**Exported to Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Infor ERP / SAP received purchase invoice with invoice data, amounts and a tax line"><figcaption><p>Infor ERP / SAP received purchase invoice with invoice data, amounts and a tax line</p></figcaption></figure>

**Exported to Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Infor grid row for supplier a sample invoice with amount, supplier name and correlation ID"><figcaption><p>Infor grid row for supplier a sample invoice with amount, supplier name and correlation ID</p></figcaption></figure>

## FacturX

Example files: Extended and Basic profile.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Exports to the document management system (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="FacturX Extended IDM Export"><figcaption><p>FacturX Extended IDM Export</p></figcaption></figure>

**Exported to Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="FacturX Extended Infor ERP / SAP Export"><figcaption><p>FacturX Extended Infor ERP / SAP Export</p></figcaption></figure>

**Exported to Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="FacturX Extended Infor M3 Export"><figcaption><p>FacturX Extended Infor M3 Export</p></figcaption></figure>

### Basic

**Exports to the document management system (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="FacturX Basic IDM Export"><figcaption><p>FacturX Basic IDM Export</p></figcaption></figure>

**Exported to Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="FacturX Basic Infor ERP / SAP Export"><figcaption><p>FacturX Basic Infor ERP / SAP Export</p></figcaption></figure>

**Exported to Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="FacturX Basic Infor M3 Export"><figcaption><p>FacturX Basic Infor M3 Export</p></figcaption></figure>
