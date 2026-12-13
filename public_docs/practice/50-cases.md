# 50 practical cases by task

These screenshots come from a test organisation with admin access. The roles describe tasks. The other 45 study questions link to instructions and have no recorded chat responses.

## Five questions with real chat responses

In DocBits, open **Settings** and click the **light bulb**. Ask a short question on the relevant page and press **Enter**. You do not need a tool name. These examples show navigation in a test organisation. The images cannot establish which MCP tools ran.

Your role guides the question. To use the chat, you need access to Settings and the assistant must be enabled. Only organisation admins can confirm supported changes. If you lack access, send the question to your admin. The validation assistant inside a document explains blocking fields and cannot change settings.

Chat examples recorded · 12.12.2026 · NOVA 11.36.8 / 11.36.9 · [Examples](../advanced-functions-and-tools/docbits-mcp/examples.md)

### 01 · Customer · invoices are missing <a href="#chat-1" id="chat-1"></a>

> Where do I check failed FTP imports and retry intervals? No connection details or changes, please.

Open **Import** and ask about FTP failures. Select **Open setting** and check the connection and last import. Zero authentication failures alone cannot tell you whether the import succeeded.

<figure><img src="../.gitbook/assets/mcp-assistant-a04-20261212-en.png" alt="Settings Assistant · Where do I check failed FTP imports and retry intervals?" width="375"><figcaption><p>Settings Assistant · Where do I check failed FTP imports and retry intervals?</p></figcaption></figure>

### 02 · Junior consultant · set up credit notes <a href="#chat-2" id="chat-2"></a>

> Where do I find the field settings for credit notes? Show the link without making changes.

Under **Document Types**, ask where the credit note fields are. Open the **Fields** card and look for the field group you need before adding a new field.

<figure><img src="../.gitbook/assets/mcp-assistant-a03-20261212-en.png" alt="Settings Assistant · Where do I find the field settings for credit notes?" width="375"><figcaption><p>Settings Assistant · Where do I find the field settings for credit notes?</p></figcaption></figure>

### 03 · Senior consultant · trace a rule <a href="#chat-3" id="chat-3"></a>

> Where is the Rule Execution Log for custom validation rules? Show the link only. Do not change anything.

Open the log mentioned in the answer and look up the run by document ID. Identify the rule that flagged the field before considering a change.

<figure><img src="../.gitbook/assets/mcp-assistant-u04-20261212-en.png" alt="Settings Assistant · Where is the Rule Execution Log for custom validation rules?" width="375"><figcaption><p>Settings Assistant · Where is the Rule Execution Log for custom validation rules?</p></figcaption></figure>

### 04 · Senior consultant · investigate a purchase order mismatch <a href="#chat-4" id="chat-4"></a>

> Where can I check quantity and unit price tolerances for purchase order matching? Do not change them.

Open the document type settings. Compare quantity and unit price tolerances with the document. Check the unit of measure before adjusting any limits.

<figure><img src="../.gitbook/assets/mcp-assistant-s11-20261212-en.png" alt="Settings Assistant · Where can I check quantity and unit price tolerances for purchase order matching?" width="375"><figcaption><p>Settings Assistant · Where can I check quantity and unit price tolerances for purchase order matching?</p></figcaption></figure>

### 05 · Organisation admin · change QR code extraction <a href="#chat-5" id="chat-5"></a>

> Please propose turning off QR Code Extraction (QR\_CODE\_EXTRACTION). Show the change for confirmation.

Ask the assistant to show what would change if you switched off QR code extraction. The technical name in the example is optional. **Open setting** takes you to the page. **Apply** opens the preview.

<figure><img src="../.gitbook/assets/mcp-assistant-a02-20261212-en.png" alt="Organisation admin · change QR code extraction" width="375"><figcaption><p>Organisation admin · change QR code extraction</p></figcaption></figure>

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-en.png" alt="QR code extraction preview for the whole organisation" width="375"><figcaption><p>QR code extraction preview for the whole organisation</p></figcaption></figure>

Check the organisation and the direction **On → Off**. **Cancel** leaves the value unchanged, as in this example. Select **Confirm** only after you have checked and approved the proposed change. Read the value again. If **Undo** is available, check the time remaining.

## Import and search <a href="#set-1" id="set-1"></a>

[Customer](README.md#role-1)

| № | Study question | Guide |
| --- | --- | --- |
| 6 | How do I upload a single invoice? | [Manual Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) |
| 7 | Which filter hides the document? | [Filtering Documents](../end-user-and-partner-section/end-user-section/dashboard/filtering-documents.md) |
| 8 | How do I search by invoice number? | [Global Quick Search](../end-user-and-partner-section/end-user-section/global-quick-search.md) |
| 9 | What does this status mean? | [Document Status](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) |
| 10 | Where can I see the last processing step? | [Document Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) |

**Expected result** · One document with one ID and an identifiable status.

## Document review <a href="#set-2" id="set-2"></a>

[Customer](README.md#role-1)

| № | Study question | Guide |
| --- | --- | --- |
| 11 | Which header fields differ from the original? | [Header Field Check: Where the Data Comes From](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) |
| 12 | What is blocking validation? | [Automatic Checks on the Validation Screen](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) |
| 13 | Why is text missing from the OCR result? | [Missing Text in OCR Extraction](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md) |
| 14 | How were the table rows detected? | [Explain extraction and troubleshoot](../end-user-and-partner-section/end-user-section/ai-table/explain-extraction.md) |
| 15 | How do I check a misplaced column? | [Columns and corrections](../end-user-and-partner-section/end-user-section/ai-table/columns-and-corrections.md) |

**Expected result** · Fields and lines match the source.

## Fields and rules <a href="#set-3" id="set-3"></a>

[Junior consultant](README.md#role-2)

| № | Study question | Guide |
| --- | --- | --- |
| 16 | Is the document type active? | [Activation](../administration-and-setup/settings/global-settings/document-types/activation.md) |
| 17 | Where do I add a field? | [Adding and Editing Fields](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) |
| 18 | Which master record supplies this value? | [Master Data Settings](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) |
| 19 | How do I make the invoice number mandatory? | [Custom Validation Rules](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) |
| 20 | When should the rule apply? | [Rule Conditions (Applies when)](../administration-and-setup/settings/global-settings/document-types/rule-conditions-applies-when.md) |

**Expected result** · The rule applies only to the intended case.

## Connections and access <a href="#set-4" id="set-4"></a>

[Organisation admin](README.md#role-4)

| № | Study question | Guide |
| --- | --- | --- |
| 21 | Which emails are imported? | [Import](../administration-and-setup/settings/document-processing/import/README.md) |
| 22 | Where do I check the FTP folder? | [Import](../administration-and-setup/settings/document-processing/import/README.md) |
| 23 | Which group can see invoices? | [Access Control](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) |
| 24 | Why can I read but not approve? | [Troubleshooting Access Control & Permissions Issues](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/troubleshooting.md) |
| 25 | Why is the light bulb missing? | [Settings Assistant](../administration-and-setup/settings/settings-assistant/README.md) |

**Expected result** · You can distinguish a missing permission from an empty result.

## Approval and workflow <a href="#set-5" id="set-5"></a>

[Junior consultant](README.md#role-2)

| № | Study question | Guide |
| --- | --- | --- |
| 26 | What happens at exactly EUR 1,000? | [Advanced case study: invoice routing](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md) |
| 27 | Who gives the second approval? | [Configure and test invoice approvals](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) |
| 28 | How do I test a missing total? | [Workflow training kit](../administration-and-setup/workflow/workflow-learning-path/workflow-training-kit.md) |
| 29 | Who has already decided? | [Approval History](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| 30 | When does the workflow start? | [Workflow](../administration-and-setup/workflow/README.md) |

**Expected result** · Threshold and approver match the expected path.

## Troubleshooting <a href="#set-6" id="set-6"></a>

[Senior consultant](README.md#role-3)

| № | Study question | Guide |
| --- | --- | --- |
| 31 | Which rule flagged the field? | [Rule Execution Logs](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) |
| 32 | Which method extracted this value? | [Which Extraction Path Was Used?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) |
| 33 | Why are rows missing on page two? | [Table Extraction Troubleshoot](../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md) |
| 34 | When is a match reliable? | [Setting Validation and Match Score](../administration-and-setup/settings/global-settings/document-types/fields/setting-validation-and-match-score.md) |
| 35 | Why does the dashboard show different documents? | [Troubleshooting](../end-user-and-partner-section/end-user-section/dashboard/troubleshooting.md) |

**Expected result** · A control document confirms the first unexpected step.

## Infor and export <a href="#set-7" id="set-7"></a>

[Senior consultant](README.md#role-3)

| № | Study question | Guide |
| --- | --- | --- |
| 36 | Why did M3 reject the invoice? | [M3 API Export Diagnostic Guide](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) |
| 37 | How do I verify the LN configuration? | [LN Configuration](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md) |
| 38 | Did the document reach IDM? | [Exporting to IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md) |
| 39 | Which connection is missing? | [LN and CSD Integration Checklist](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) |
| 40 | Which target field receives the invoice number? | [Document Export Mapping](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md) |

**Expected result** · The external ID or the exact rejection is recorded.

## Test run <a href="#set-8" id="set-8"></a>

[Partner](README.md#role-5)

| № | Study question | Guide |
| --- | --- | --- |
| 41 | Which template fits my test? | [Templates](../administration-and-setup/setup/testing/testing-module/templates.md) |
| 42 | How do I add a second sample file? | [Inputs](../administration-and-setup/setup/testing/testing-module/inputs.md) |
| 43 | How do I start the test in the correct tab? | [Start a Test](../administration-and-setup/setup/testing/testing-module/start-a-test.md) |
| 44 | Which step failed first? | [Logs and History](../administration-and-setup/setup/testing/testing-module/logs.md) |
| 45 | How do I resume after reloading? | [Reload and Resume](../administration-and-setup/setup/testing/testing-module/reload-and-resume.md) |

**Expected result** · Template, input, version and result belong to the same run.

## Operations and handover <a href="#set-9" id="set-9"></a>

[Organisation admin](README.md#role-4)

| № | Study question | Guide |
| --- | --- | --- |
| 46 | Which organisation is active? | [Company Information](../administration-and-setup/settings/global-settings/company-information/README.md) |
| 47 | How do I review a proposed change? | [Settings Assistant: What the Chat Can Do](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) |
| 48 | How do I enable group permissions? | [Activating Permissions](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/activating-permissions.md) |
| 49 | How do I document customer acceptance? | [Invoice Automation Testing with DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) |
| 50 | How do I report a missing guide? | [Create a ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md) |

**Expected result** · The owner, permission and outstanding issue are documented.

No results? Include the search term, page, language and expected result in a support ticket. Remove customer data and credentials from screenshots. [Create a ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)

[What do you want to do in DocBits?](README.md) · [Your first invoice in 15 minutes](first-invoice.md)
