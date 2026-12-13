# Infor LN · Setup and acceptance

Confirm financial and logistics companies and the supplier ID. Use the agreed LN invoice API or ION/BOD route and verify the document number in LN.

[Infor LN Integration](../infor-integration-and-configuration/exporting-to-infor/ln/README.md)

1. **Scope** — Agree on a test organisation, roles and measurable acceptance criteria. Check a denied action with a regular account as well. [Setup and acceptance](implementation.md)
2. **Master data** — Check supplier and order line against master data. Map the number, currency and tax to the target fields. [LN](../infor-integration-and-configuration/importing-customer-master-data/ln/README.md)
3. **Mapping** — `inv-4711` → `PO-45001234` → 2,706.25 USD · [Infor LN Integration](../infor-integration-and-configuration/exporting-to-infor/ln/README.md) · [Check an invoice in 5 minutes](invoice-check.md)
4. **Test** — Test a matching document and a discrepancy. Record expected and actual values and the external ID. If the test fails, stop and restore the last verified configuration. [Invoice Automation Testing with DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [LN and CSD Integration Checklist](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

Compare destination, time and external ID before sending again. [Document Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
