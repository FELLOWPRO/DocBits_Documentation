---
description: "Distinguish CSD vendor imports and invoice export from Supplier Portal vendor creation and updates."
---

# Supplier Portal and Infor CSD

DocBits can participate in an [Infor CSD / CloudSuite Distribution invoice integration](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md). CSD calls a supplier a **vendor**. Importing vendor data into DocBits and sending an invoice to CSD are separate from creating or changing a CSD vendor through the Supplier Portal.

## Data direction and responsibility

| Requirement | Configuration |
| --- | --- |
| Use an existing CSD vendor in recognition and matching. | Import vendor data through the agreed CSD-to-DocBits flow. Use the [supplier BOD import guide](../../../infor-integration-and-configuration/importing-customer-master-data/importing-via-the-api/supplier-bod.md) for the receiving interface. |
| Send an invoice for an existing vendor to CSD. | Configure the approved ION/BOD invoice export under **Settings → Document Processing → Export**. |
| Create a vendor from portal registration or update its details in CSD. | Define and validate a separate Supplier Portal writeback integration. |

## Why the M3 template is not a CSD configuration

The [M3 Supplier Portal export](export-configuration-for-supplier-portal-for-m3.md) calls M3 MI programs such as `CRS620MI`. Changing its URL does not make CSD an M3 interface. Do not reuse M3 transactions or an LN invoice mapping for CSD vendor creation.

Infor documents `SupplierPartyMaster` BOD fields associated with CSD vendor records, for example in its [Supplier Warranty Allowance guide](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/apolh/xad1565619054433.html). That ERP capability does not establish a configured DocBits portal writeback. Agree the target operation, message direction and mapping for the project.

## Define CSD vendor writeback

Before enabling it, record:

1. The CSD tenant/company, target vendor operation and transport.
2. The portal approval event that triggers creation or an update.
3. The vendor identifier and required name, address, contact, tax and payment mappings. Decide which system assigns the vendor number.
4. Handling of existing vendors, duplicates and later changes.
5. How a CSD response or rejection reaches DocBits, and whether failed writes leave approval pending.
6. Storage of the returned vendor number and reconciliation with the normal CSD-to-DocBits import.

Verify a new test vendor, a later change and a rejected request in a non-production environment. Check the actual CSD vendor and the corresponding DocBits supplier. Keep the approved mapping and acceptance results.

If writeback has not been agreed, maintain the vendor in CSD and import it into DocBits. Invoice-export success alone does not prove that the portal can create or update a vendor.
