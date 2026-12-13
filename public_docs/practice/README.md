# What do you want to do in DocBits?

[Check an invoice in 5 minutes](invoice-check.md) · [20 search examples](search-examples.md) · [Troubleshoot by symptom](diagnosis.md) · [Setup and acceptance](implementation.md)

[Your first invoice in 15 minutes](first-invoice.md) · [50 practical cases by task](50-cases.md) · [Examples](../advanced-functions-and-tools/docbits-mcp/examples.md)

## What went wrong?

**Invoice missing** · Check filters and the last successful import before uploading again. [Import](../administration-and-setup/settings/document-processing/import/README.md)

**Field marked red** · Compare the OCR text with the original, then find the rule that flagged the field. [Rule Execution Logs](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**Purchase order mismatch** · Check the number, supplier and unit. Matching EUR 50 of EUR 118 leaves EUR 68 open. [Purchase Order Matching Screen](../end-user-and-partner-section/end-user-section/purchase-order-matching.md)

**Approval pending** · Check the current stage in the approval history. Check delegation separately if available. [Approval History](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**Export uncertain** · Compare the destination, time and external document ID before retrying. [LN and CSD Integration Checklist](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## Access and changes

Your job title does not grant access. The settings assistant must be enabled and you need access to Settings. In a document, the validation assistant explains blocking fields. MCP uses the rights of the connected account.

[Access Control](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Settings Assistant](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## Customer · Find and check an invoice <a href="#role-1" id="role-1"></a>

Check the organisation and invoice status first. Open the document and compare the highlighted area with the original. If you cannot open Settings, send the document ID and time to your admin.

[Your first invoice in 15 minutes](first-invoice.md) · [Global Quick Search](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Validation Screen](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [Purchase Order Matching Screen](../end-user-and-partner-section/end-user-section/purchase-order-matching.md)

[Customer · invoices are missing](50-cases.md#chat-1)

## Junior consultant · Set up a document type <a href="#role-2" id="role-2"></a>

For a credit note, check the active document type, field group and master data in that order. Test a required field with and without a purchase order and with an empty invoice number. Keep the draft inactive until approval.

[Activation](../administration-and-setup/settings/global-settings/document-types/activation.md) · [Adding and Editing Fields](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [Master Data Settings](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [Custom Validation Rules](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [Import](../administration-and-setup/settings/document-processing/import/README.md)

[Junior consultant · set up credit notes](50-cases.md#chat-2)

## Senior consultant · Isolate a problem <a href="#role-3" id="role-3"></a>

Use the document ID, time and rule version to find the first unexpected step. Compare a working document from the same supplier. Check units, quantities and prices separately.

[Rule Execution Logs](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [Which Extraction Path Was Used?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [M3 API Export Diagnostic Guide](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [LN and CSD Integration Checklist](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[Senior consultant · trace a rule](50-cases.md#chat-3)

## Organisation admin · Review access and operations <a href="#role-4" id="role-4"></a>

Check pending imports and exports daily. Group errors by source and rule weekly. Review group permissions and delegations monthly. Record the organisation, original value and expected effect for each change.

[Settings Assistant: What the Chat Can Do](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [Access Control](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Approval delegation](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [Logs and History](../administration-and-setup/setup/testing/testing-module/logs.md)

[Organisation admin · change QR code extraction](50-cases.md#chat-5)

Ask the assistant to show what would change if you switched off QR code extraction. The technical name in the example is optional. **Open setting** takes you to the page. **Apply** opens the preview.

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-en.png" alt="QR code extraction preview for the whole organisation" width="375"><figcaption><p>QR code extraction preview for the whole organisation</p></figcaption></figure>

Check the organisation and the direction **On → Off**. **Cancel** leaves the value unchanged, as in this example. Select **Confirm** only after you have checked and approved the proposed change. Read the value again. If **Undo** is available, check the time remaining.

## Partner · Prepare for customer acceptance <a href="#role-5" id="role-5"></a>

Verify the environment, organisation and enabled modules. Use synthetic documents. Record expected and actual results, version and owner. Resolve groups and references separately for each tenant.

[Invoice Automation Testing with DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Templates](../administration-and-setup/setup/testing/testing-module/templates.md) · [Inputs](../administration-and-setup/setup/testing/testing-module/inputs.md) · [Logs and History](../administration-and-setup/setup/testing/testing-module/logs.md)

## Three approval scenarios to test

Test the exact threshold and the smallest amount above it. [Advanced case study: invoice routing](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

If delegation is available, test before, during and after the absence. [Approval delegation](../end-user-and-partner-section/end-user-section/approval-delegation.md)

For two stages, verify recipients by cost centre and their order. If a mapping is missing, record the escalation and stop the export. [Configure and test invoice approvals](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[Two-step approval with decision tables](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/en/ccfc1fa61109a56c/index.html?v=short-workflow-two-step)

No results? Include the search term, page, language and expected result in a support ticket. Remove customer data and credentials from screenshots. [Create a ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)
