# Setup and acceptance

Agree on a test organisation, roles and measurable acceptance criteria. Check a denied action with a regular account as well.

| # | Task | Check |
| --- | --- | --- |
| 1 | [Groups, Users and Permissions](../administration-and-setup/settings/global-settings/groups-users-and-permissions/README.md) | Test environment · Owner |
| 2 | [Document Types](../administration-and-setup/settings/global-settings/document-types/README.md) | Invoice / Credit note |
| 3 | [Import](../administration-and-setup/settings/document-processing/import/README.md) | [Manual Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) |
| 4 | [Which Extraction Path Was Used?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) | [Validation Screen](../end-user-and-partner-section/end-user-section/validation-screen/README.md) |
| 5 | [Workflow](../administration-and-setup/workflow/README.md) | [Approval History](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| 6 | [Export](../administration-and-setup/settings/document-processing/export/README.md) | [Infor LN](erp-ln.md) · [Infor M3](erp-m3.md) · [Infor CSD](erp-csd.md) · [SAP](erp-sap.md) |
| 7 | [Invoice Automation Testing with DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) | [Troubleshoot by symptom](diagnosis.md) |

## Go-live

Test a matching document and a discrepancy. Record expected and actual values and the external ID. If the test fails, stop and restore the last verified configuration.

Activate only after business acceptance. Assign a rollback owner and reconcile the first live document with the target system.

[Partner Section](../end-user-and-partner-section/partner-section/README.md) · [Check an invoice in 5 minutes](invoice-check.md)
