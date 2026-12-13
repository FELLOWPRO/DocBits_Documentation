# Your first invoice in 15 minutes

Use a test environment with automatic approvals, sending and production exports disabled. Without upload permission you can review the file and recorded results offline.

## 0–3 min · Workflow training kit

Download the training kit and open the sample invoice. Check its number and currency. This is a fictitious invoice. Do not pay it.

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [Workflow training kit](../administration-and-setup/workflow/workflow-learning-path/workflow-training-kit.md)

[Customer · invoices are missing](50-cases.md#chat-1)

## 3–6 min · Manual Import

Import the PDF once into the test organisation. Record the document ID. If processing takes longer than expected, review the history and search by number before considering a second upload.

[Manual Import](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [Document Status](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [Document Flow](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[Junior consultant · set up credit notes](50-cases.md#chat-2)

## 6–10 min · Validation Screen

Compare both lines with the original. For a discrepancy, check the OCR text, field mapping and validation rule in that order.

| Lines | Net | Tax | Total |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[Header Field Check: Where the Data Comes From](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [Automatic Checks on the Validation Screen](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [Missing Text in OCR Extraction](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[Senior consultant · trace a rule](50-cases.md#chat-3)

## 10–15 min · Advanced case study: invoice routing

Read the saved test responses. The kit routes amounts over EUR 1,000 for review, including the sample invoice. Simulated actions do not establish that approval or posting in the ERP occurred.

[Organisation admin · change QR code extraction](50-cases.md#chat-5)

[Advanced case study: invoice routing](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md) · [Configure and test invoice approvals](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [Approval History](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## Acceptance tests

Validate the structure before testing the business logic. Each JSON case varies the input independently. Run the supplied script to check all seven saved results.

| JSON | EUR | Expected result |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[Workflow training kit](../administration-and-setup/workflow/workflow-learning-path/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

Short video · [Validate a workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/en/ccfc1fa61109a56c/index.html?v=short-workflow-validate) · [Captions](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/en.vtt)

* `00:00` · Validate checks how the workflow is built
* `00:16` · Click a message to find the card
* `00:27` · No messages: the workflow is valid
* `00:33` · Validate first, then test

## Check the destination after approval

**M3** · Compare company, invoice number, amount and transaction response. [M3 API Export Diagnostic Guide](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · Check the tax and line mappings and the external number. [LN Configuration](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · Search the archive by document type and key. Finding a document does not establish that it was posted. [Exporting to IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[LN and CSD Integration Checklist](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [Document Export Mapping](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

Next step · [50 practical cases by task](50-cases.md) · [What do you want to do in DocBits?](README.md)
