# Peppol BIS Billing 3.0

Peppol BIS Billing 3.0 is the European e-invoicing format used on the Peppol network. It is a UBL XML invoice that follows the European standard EN 16931. DocBits reads such an invoice directly from its XML, extracts the invoice data into the DocBits fields and renders a readable PDF preview, so that no data has to be keyed in or recognised from a scan.

Use this page to see which Peppol elements DocBits reads, and where you can adjust them.

{% hint style="info" %}
DocBits processes the Peppol invoice **file**. Receiving files from the Peppol network requires an access point or another way to deliver the XML to DocBits (for example e-mail or upload); this is a separate integration. See the [International guide](../supported-electronic-documents/international.md).
{% endhint %}

## Where to find it

**Settings → Document Processing → Document Types → Invoice → E-Doc**, then open the format **PEPPOL BIS 3.0** (listed under International). The format has the three steps **Transformation**, **Extraction Paths** and **Preview**; see [Electronic documents and EDI configuration](../README.md) for how they work together.

* The Transformation of this format and its XML mapping are documented in [Transformation file and Mapping](transformation-file-and-mapping.md), including a download of the standard Transformation file.
* To change a step, create a draft with the pencil icon, test it with a representative document and activate it with the checkmark.

## What DocBits reads

The standard configuration covers these areas of the Peppol invoice:

| Area | UBL element | Content |
| --- | --- | --- |
| Vendor | `cac:AccountingSupplierParty` | Electronic address (`cbc:EndpointID`), name, legal registration number (`cbc:CompanyID`), street, city and postal code |
| Buyer | `cac:AccountingCustomerParty` | Electronic address, name, legal registration number, street, city and postal code |
| Invoice details | `cbc:ID`, `cbc:IssueDate`, `cbc:DueDate`, `cbc:InvoiceTypeCode` | Invoice number, issue date, due date and invoice type |
| Invoice lines | `cac:InvoiceLine` | Line number, invoiced quantity, line amount, description, item name, the vendor's item number, price per unit and base quantity |
| Payment instructions | `cac:PaymentMeans` | Code for the payment method (`cbc:PaymentMeansCode`) and payment identifier (`cbc:PaymentID`) |
| Tax | `cac:TaxTotal` | Total tax amount and the details per tax subtotal (`cac:TaxSubtotal`) |

The Transformation maps each of these elements to a structured XML tree, which the Extraction Paths then assign to DocBits fields and table columns. The complete element list is in [Transformation file and Mapping](transformation-file-and-mapping.md).

## Preview

DocBits generates a PDF from the imported fields with a standard layout, so users have a readable document for reference. The layout is defined in the **Preview** step of the format and can be adjusted there.
