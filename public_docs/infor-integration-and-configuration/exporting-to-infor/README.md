# Exporting to INFOR

DocBits integration with Infor is not limited to M3. Start with the guide for your ERP and the data flow you need.

| ERP | Invoice export | Supplier master data |
| --- | --- | --- |
| [Infor M3](m3/README.md) | M3 API or an approved ION/BOD flow. | The [Supplier Portal export template](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md) creates or updates suppliers through M3 MI programs. |
| [Infor LN](ln/README.md) | LN invoice API or an approved ION/BOD flow. | Import existing suppliers from LN. [Supplier Portal writeback to LN](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md) needs its own agreed integration. |
| [Infor CSD / CloudSuite Distribution](csd/README.md) | Use the ION/BOD route described in the CSD guide when this is the agreed project interface. | Import existing vendors through the agreed master-data flow. [Supplier Portal writeback to CSD](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md) is a separate integration requirement. |

Use the [LN and CSD integration checklist](integration-checklist.md) to review mappings and verify an agreed invoice integration.

## Choose the data direction

* **ERP → DocBits:** import existing suppliers, purchase orders and any required goods receipts for validation and matching.
* **DocBits → ERP:** send validated invoice data. A supplier number on an invoice identifies an existing supplier; it does not create that supplier.
* **Supplier Portal → ERP:** create or update a supplier master record after portal approval. This requires a supplier-specific interface and mapping.

An IDM upload stores a document. ION delivery transports a message. Neither alone proves that the ERP accepted an invoice or created a supplier. Verify the business result in the receiving ERP.


