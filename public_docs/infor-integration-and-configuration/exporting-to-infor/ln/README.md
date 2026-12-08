# Infor LN Integration

DocBits can import supplier and purchase-order data from Infor LN and export invoice data to LN. Choose the interface agreed for your environment. Master-data import and invoice export are separate from Supplier Portal writeback.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-en.png" alt="Schematic of master data entering DocBits, invoices sent to LN or CSD, and a separate Supplier Portal interface."><figcaption><p>General overview. Validate the agreed interface and receiving business result for your environment.</p></figcaption></figure>

## Data flows

| Direction | Purpose | Guide |
| --- | --- | --- |
| LN → DocBits | Make existing suppliers and purchase orders available for identification and matching. Include goods receipts if your process requires them. | [Suppliers and Purchase Orders from Infor LN](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md) |
| DocBits → LN invoice API | Register an invoice with header, tax, cost and receipt lines as required by the mapping. | [LN mapping example](example-export-ln/README.md) |
| DocBits → ION → LN | Send a BOD through the approved ION transformation and document flow. | [LN configuration](ln-configuration.md) and [BOD mapping](../creating-a-bod-mapping-file.md) |
| Supplier Portal → LN | Create or change a supplier/business partner only through a separately agreed and validated writeback interface. | [Supplier Portal and Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md) |

## Prerequisites

Confirm the LN environment, financial and logistic companies, DocBits organisation/sub-organisation, and whether the project uses the LN invoice API or an ION/BOD route. Obtain the tenant-specific ION API credentials and approved mapping files from the integration administrator.

The invoice supplier must already exist in LN. Its identifier must match the imported supplier in DocBits. Review the financial company, currency, tax codes, ledger accounts and dimensions. For a purchase-order invoice, also check the order, line and receipt references.

## Configure invoice export

1. Open **Settings → Document Processing → Export**. Create or edit the configuration for the intended document type and sub-organisation.
2. For the LN invoice API, choose **Infor IDM + LN** and supply the ION API credentials, IDM mapping and LN mapping for this environment. See the [LN mapping example](example-export-ln/README.md).
3. For an ION/BOD integration, use **Infor ION** or **Infor IDM + ION BOD**, as agreed for the project, and the approved BOD mapping. Configure the receiving LN connection point and transformation in ION; see [LN configuration](ln-configuration.md).
4. Review the configuration before saving. Keep the two interface designs separate: an LN API mapping is not a BOD mapping.
5. Test the agreed route with one non-production invoice, then verify the result in DocBits, ION where used, IDM where used, and LN.

The LN invoice API uses `ExternalInvoiceRegistration`. The [mapping example](example-export-ln/README.md) describes the header, tax, receipt and cost fields. Replace its example company numbers with the values for your company.

## Verify and diagnose

Record the invoice number, supplier number, target company and correlation identifier. Check the DocBits export result and the receiving LN result. For a BOD flow, follow the message and any acknowledgement or rejection through ION. For an IDM export, also check that the stored document can be opened from the intended record.

If the invoice is missing, check the organisation, selected export configuration, authentication, company values, mapping and receiving service or ION flow before retrying. See the [LN export-error guide](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md) for a reported HTTP 500, and the [tax-code guide](export-tax-codes-to-ln.md) for tax mapping.

Use the [LN and CSD integration checklist](../integration-checklist.md) for mapping review, acceptance scenarios and troubleshooting.

## Supplier Portal scope

Exporting an invoice does not create its supplier or business partner. The Supplier Portal's M3 template uses M3 MI programs such as `CRS620MI`; changing a URL does not turn it into an LN supplier interface. See [Supplier Portal and Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md) for the separate requirements.

A saved configuration is not proof of a successful transfer in your tenant. Record the non-production test result before go-live.

[Export Mappings for Infor LN and CSD](../export-mapping-for-ln-and-csd.md)
