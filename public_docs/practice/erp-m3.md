# Infor M3 · Setup and acceptance

For ION, check the connection point and target division. For API exports, compare the first rejected line with the mapping and M3 response.

[M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md)

1. **Scope** — Agree on a test organisation, roles and measurable acceptance criteria. Check a denied action with a regular account as well. [Setup and acceptance](implementation.md)
2. **Master data** — Check supplier and order line against master data. Map the number, currency and tax to the target fields. [M3](../infor-integration-and-configuration/importing-customer-master-data/m3/README.md)
3. **Mapping** — `inv-4711` → `PO-45001234` → 2,706.25 USD · [M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md) · [Check an invoice in 5 minutes](invoice-check.md)
4. **Test** — Test a matching document and a discrepancy. Record expected and actual values and the external ID. If the test fails, stop and restore the last verified configuration. [Invoice Automation Testing with DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [M3 API Export Diagnostic Guide](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

Compare destination, time and external ID before sending again. [Document Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
