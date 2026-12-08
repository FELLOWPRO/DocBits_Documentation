---
description: "Configure and verify an Infor CSD invoice integration through ION BODs, separately from supplier master-data writeback."
---

# Infor CSD Integration

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-en.png" alt="Schematic of master data entering DocBits, invoices sent to LN or CSD, and a separate Supplier Portal interface."><figcaption><p>General overview. Validate the agreed interface and receiving business result for your environment.</p></figcaption></figure>

Infor CSD means **Infor CloudSuite Distribution**. Its documentation also uses **Distribution SX.e**. Use this guide when the agreed integration between DocBits and CSD uses Infor ION BODs.

DocBits provides ION/BOD export configurations. The transformation and receiving CSD configuration determine how a message becomes a vendor invoice. There is no separate CSD selection in the export types covered here; do not select M3 or LN merely because CSD is another Infor ERP.

## Data flows

| Direction | Purpose |
| --- | --- |
| CSD → DocBits | Import existing vendors, purchase orders and any required receipts for validation and matching. |
| DocBits → ION → CSD | Send validated invoice data through the approved BOD transformation to CSD. |
| DocBits → IDM | Store the document and its configured metadata, if IDM is part of the solution. |
| Supplier Portal → CSD | Create or change a vendor master record. This needs a separate agreed interface; see [Supplier Portal and Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md). |

## Prerequisites

Confirm with the integration administrator:

* The CSD tenant/company, DocBits organisation/sub-organisation and test environment.
* Existing vendor identifiers and the initial master-data load into DocBits. Use the [supplier import guide](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md) for the DocBits receiving interface. Check the actual BOD published by CSD and its field mapping before enabling the flow.
* The DocBits BOD mapping, ION transformation, connection points and invoice message accepted by CSD. A `CaptureDocument` message is not automatically a CSD `SupplierInvoice`; its transformation must be agreed and configured.
* Whether IDM is included, and how document metadata links to the ERP record.
* How receiving errors or confirmations are monitored. HTTP success from the ION transport alone does not prove that CSD accepted an invoice.

## Configure the ION/BOD export

1. Prepare the [ION API endpoint](../creating-an-ion-api-endpoint.md), tenant-specific [ION API credentials](../creating-an-ion-api-file.md) and approved [BOD mapping](../creating-a-bod-mapping-file.md).
2. In ION, configure the agreed flow from the DocBits connection point, through the CSD-specific transformation, to the CSD receiver. Confirm the exact input/output BOD names and target company.
3. Open **Settings → Document Processing → Export** in the intended DocBits organisation. Create or edit the configuration for **Invoice** and the required sub-organisation.
4. Use **Infor ION** for the BOD route, or **Infor IDM + ION BOD** when the agreed design includes IDM. Supply the ION API credentials and BOD mapping; add the IDM mapping only for the IDM route. See [Export settings](../../../administration-and-setup/settings/document-processing/export/README.md).
5. Review and save the configuration. Activate the approved ION flow after checking its destinations and mappings.
6. Export one non-production invoice with an existing vendor. Check the DocBits result, ION processing, any IDM document and the invoice created in CSD **Vendor Invoice Center Entry**.

Use the CSD mapping approved for the project. M3 MI mappings and LN `ExternalInvoiceRegistration` mappings are different interfaces.

## Cost invoices without a purchase order

CSD has a vendor setting **Allow Invoices Without Purchase Orders** under **Vendor Setup → eCommerce → Process Invoice Settings**. If it is disabled, an invoice without a purchase order can be rejected without creating a Vendor Invoice Center Entry record. If the vendor has ship-from records, the corresponding ship-from setting takes precedence. Confirm the intended process with the CSD administrator before changing it. See [Infor's field descriptions](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html).

For a missing or invalid purchase-order error on a cost invoice, check that setting and the mapped invoice type. Also check the ledger-account and dimension data required by the agreed CSD mapping.

## Acceptance checks

Test a purchase-order invoice and, if required, a cost invoice without a purchase order. Compare vendor, company, invoice number, currency, amounts and taxes between DocBits and CSD. Check order and receipt references. Verify the receiving business result and the error path. Record identifiers and results before repeating a failed export to avoid duplicate invoices.

Use the [LN and CSD integration checklist](../integration-checklist.md) for mapping review, acceptance scenarios and troubleshooting.

## Supplier Portal scope

CSD invoice integration does not by itself provide Supplier Portal vendor creation or updates. The standard M3 portal template calls M3 MI programs. CSD supplier writeback needs its own target operation, mapping, approval trigger and result handling. See [Supplier Portal and Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

This guide documents the ION/BOD setup path. It does not certify a particular customer's mapping, deployment or successful export.

[Export Mappings for Infor LN and CSD](../export-mapping-for-ln-and-csd.md)
