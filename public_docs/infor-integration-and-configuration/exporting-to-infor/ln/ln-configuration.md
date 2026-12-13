# LN Configuration

Configure the invoice interface agreed for your LN environment. The two routes below use different mappings; choose the route before preparing files or building an ION flow.

| Route | DocBits selection | Required configuration |
| --- | --- | --- |
| LN invoice API | **Infor IDM + LN** | ION API credentials, IDM mapping and LN mapping for `ExternalInvoiceRegistration`. |
| ION/BOD | **Infor ION**, or **Infor IDM + ION BOD** when IDM is included | ION API credentials, approved BOD mapping, ION connection points and transformations; IDM mapping for the IDM route. |

The LN invoice API route does not require the BOD transformation chain described below. An ION transport success and an IDM upload are separate from the receiving LN business result.

## Prepare the environment and files

Confirm with the integration administrator:

* The test environment, LN financial/logistic companies and DocBits organisation/sub-organisation.
* The invoice supplier identifier, required accounts, dimensions, tax codes and order/receipt references.
* The [ION API endpoint](../creating-an-ion-api-endpoint.md) and [ION API credentials](../creating-an-ion-api-file.md) for that environment.
* The approved mapping files for the selected route and their versions.
* The receiving LN operation and the way an invoice result or rejection will be checked.

Keep the `.ionapi` file in the authorised configuration process. It contains credentials and must not be copied into shared examples, screenshots or Git.

## Configure an ION/BOD flow

Follow this section only for the BOD route. Navigation and available actions can vary with the Infor OS version and permissions.

1. In **ION Desk → Connect → Mappings**, import and approve the transformation package agreed for your integration.
2. In **Connection Points**, create or select the DocBits **IMS via API Gateway** connection point. Use the logical ID and client information for the intended environment. Where an **ION API Client Id** is required, use the `ci` value from the authorised `.ionapi` file.
3. On the connection point's **Documents** tab, configure the outbound document agreed for DocBits. The `Sync.CaptureDocument` flow described here requires that document to be configured at the sending connection point.
4. In **Data Flows**, create a **Document Flow** connecting the DocBits source, the approved transformations and the LN connection point for the correct company.
5. Check every mapping's input/output document and the receiving subscription. One documented design transforms `Sync.CaptureDocument` into `Load.SupplierInvoice`, then `Process.SupplierInvoice`. Use the actual approved transformation package; mapping names and intermediate documents are not universal defaults.
6. If the design returns `Acknowledge.SupplierInvoice`, configure its route to the intended DocBits receiver and verify how it identifies the export attempt. Do not assume that a return flow exists merely because the outbound flow is active.
7. Validate the destinations, mappings and document subscriptions with the Infor administrator, then activate the intended test flow.

The [Infor ION overview](https://docs.infor.com/ln/10.8/en-us/lnesolh/lnoshybridng/wxa1699288671147.html) explains connection points and document flows. Use the version applicable to your environment.

## Configure export in DocBits

1. Open **Settings → Document Processing → Export** in the intended organisation and select **New**, or open the configuration being maintained.
2. Enter a **Configuration Title**, select the **Document Type**, and select a **Sub-Organization** if required by the agreed routing.
3. Choose **Infor** and the **Infor Type** for the selected route in the table above.
4. Supply the ION API credentials and the mapping files for that route. For **Infor IDM + LN**, the form requires the **ION API File**, **IDM Mapping File** and **LN Mapping File**. For a BOD route, use the approved BOD mapping and include the IDM mapping only when IDM is part of the selection.
5. Check the target environment, company values and scope before saving.

See [Export settings](../../../administration-and-setup/settings/document-processing/export/README.md) for the common configuration fields.

## Review an LN API mapping

The [LN mapping example](example-export-ln/README.md) describes the header, tax, receipt and cost fields for the invoice API. Check the actual required fields with the receiving LN service.

The following extract illustrates existing mapping conventions only. It is incomplete and is not an uploadable configuration. Replace the placeholder with the approved company value.

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

A field shown in the DocBits invoice must also be included in the applicable export mapping to reach LN. Review tax country, tax code, base and amount in the outgoing tax lines; see [Export Tax Codes to LN](export-tax-codes-to-ln.md).

## Verify before go-live

Run the [LN and CSD integration checklist](../integration-checklist.md) with authorised non-production invoices. Check DocBits, ION where used, IDM where used, and the receiving LN record or rejection. Keep the approved mapping version and test result in the implementation records.

This invoice configuration does not create suppliers/business partners from portal registration. For that separate requirement, see [Supplier Portal and Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

**How do I verify the LN configuration?** · [Infor and export](../../../practice/50-cases.md#set-7)
