# Infor CSD · Setup and acceptance

Trace the invoice message through ION to the vendor invoice in CSD. Test supplier write-back separately.

[Infor CSD Integration](../infor-integration-and-configuration/exporting-to-infor/csd/README.md)

1. **Scope** — Agree on a test organisation, roles and measurable acceptance criteria. Check a denied action with a regular account as well. [Setup and acceptance](implementation.md)
2. **Master data** — Check supplier and order line against master data. Map the number, currency and tax to the target fields. [Plan your DocBits API integration](../advanced-functions-and-tools/api-integration/README.md)
3. **Mapping** — `inv-4711` → `PO-45001234` → 2,706.25 USD · [Infor CSD Integration](../infor-integration-and-configuration/exporting-to-infor/csd/README.md) · [Check an invoice in 5 minutes](invoice-check.md)
4. **Test** — Test a matching document and a discrepancy. Record expected and actual values and the external ID. If the test fails, stop and restore the last verified configuration. [Import and export data with the DocBits API](../advanced-functions-and-tools/api-integration/import-and-export.md) · [LN and CSD Integration Checklist](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

Compare destination, time and external ID before sending again. [Document Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
