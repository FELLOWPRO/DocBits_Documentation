---
description: "Understand supplier data and invoice integration with Infor LN, and the requirements for Supplier Portal writeback."
---

# Supplier Portal and Infor LN

DocBits supports [Infor LN invoice integration](../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md) and [importing existing suppliers from LN](../../../infor-integration-and-configuration/importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md). These flows do not create or change an LN supplier/business partner when a supplier registers in the portal.

## Choose the supplier flow

| Requirement | Configuration |
| --- | --- |
| Identify a supplier on an invoice and use it in matching. | Import the existing LN supplier master data into DocBits. |
| Send an invoice containing an existing supplier number to LN. | Configure the LN invoice API or approved ION/BOD export under **Settings → Document Processing → Export**. |
| Create a supplier/business partner or write changed portal details back to LN. | Agree and validate a separate Supplier Portal writeback integration. |

## Standard portal export scope

The [M3 Supplier Portal configuration](export-configuration-for-supplier-portal-for-m3.md) uses M3 MI programs, including `CRS620MI`, and M3 add/update transactions. Its URL fields and editable JSON do not make that template an LN supplier connector. Do not copy its programs, actions or field names into an LN setup.

The standard portal configuration described here does not establish a ready-to-use LN supplier create/update mapping. An LN invoice export is not a substitute. Check any project-specific supplier interface with the integration team before enabling writeback.

## Define LN supplier writeback

Record and approve:

1. The target LN company and supported supplier/business-partner creation and update operations.
2. The portal approval status that triggers the write, and the treatment of later changes.
3. The mapping for identifiers, name, addresses, contacts, tax information and payment data required by the target operation. Decide which system owns each identifier.
4. Creation versus update rules, required fields and duplicate handling.
5. The returned LN identifier, where DocBits stores it and how the normal supplier import reconciles it.
6. Error reporting and what happens to portal approval if the write fails.

Use a non-production supplier to verify creation, a subsequent change and a rejected request. Compare the LN business-partner record and the supplier in DocBits. Record the approved mapping and results before go-live.

Until writeback is defined, maintain the supplier in LN and import it into DocBits through the existing master-data flow. Document that process for portal administrators; do not describe an invoice export as supplier creation.
