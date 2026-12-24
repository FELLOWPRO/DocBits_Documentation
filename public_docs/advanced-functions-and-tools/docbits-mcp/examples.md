# Examples

Once DocBits MCP is connected (see [Setup & Configuration](setup-and-configuration.md)), you talk to your assistant in plain language — it picks the right DocBits tools for you. Below are realistic things customers do, with the kind of prompt you'd type and the tools the assistant uses behind the scenes.

{% hint style="info" %}
These work the same in Claude Code, Gemini CLI, and Codex — the prompts are natural language, not commands.
{% endhint %}

## Get help in DocBits chat

In DocBits, open **Settings** and click the **light bulb**. Ask a short question on the relevant page and press **Enter**. You do not need a tool name. These examples show navigation in a test organisation. The images cannot establish which MCP tools ran.

Your role guides the question. To use the chat, you need access to Settings and the assistant must be enabled. Only organisation admins can confirm supported changes. If you lack access, send the question to your admin. The validation assistant inside a document explains blocking fields and cannot change settings.

### Customer · invoices are missing

> Where do I check failed FTP imports and retry intervals? No connection details or changes, please.

Open **Import** and ask about FTP failures. Select **Open setting** and check the connection and last import. Zero authentication failures alone cannot tell you whether the import succeeded.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-en.png" alt="Settings Assistant · Where do I check failed FTP imports and retry intervals?" width="375"><figcaption><p>Settings Assistant · Where do I check failed FTP imports and retry intervals?</p></figcaption></figure>

### Junior consultant · set up credit notes

> Where do I find the field settings for credit notes? Show the link without making changes.

Under **Document Types**, ask where the credit note fields are. Open the **Fields** card and look for the field group you need before adding a new field.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-en.png" alt="Settings Assistant · Where do I find the field settings for credit notes?" width="375"><figcaption><p>Settings Assistant · Where do I find the field settings for credit notes?</p></figcaption></figure>

### Senior consultant · trace a rule

> Where is the Rule Execution Log for custom validation rules? Show the link only. Do not change anything.

Open the log mentioned in the answer and look up the run by document ID. Identify the rule that flagged the field before considering a change.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-en.png" alt="Settings Assistant · Where is the Rule Execution Log for custom validation rules?" width="375"><figcaption><p>Settings Assistant · Where is the Rule Execution Log for custom validation rules?</p></figcaption></figure>

### Senior consultant · investigate a purchase order mismatch

> Where can I check quantity and unit price tolerances for purchase order matching? Do not change them.

Open the document type settings. Compare quantity and unit price tolerances with the document. Check the unit of measure before adjusting any limits.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-en.png" alt="Settings Assistant · Where can I check quantity and unit price tolerances for purchase order matching?" width="375"><figcaption><p>Settings Assistant · Where can I check quantity and unit price tolerances for purchase order matching?</p></figcaption></figure>

### Organisation admin · change QR code extraction

> Please propose turning off QR Code Extraction (QR_CODE_EXTRACTION). Show the change for confirmation.

Ask the assistant to show what would change if you switched off QR code extraction. The technical name in the example is optional. **Open setting** takes you to the page. **Apply** opens the preview.

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-en.png" alt="Organisation admin · change QR code extraction" width="375"><figcaption><p>Organisation admin · change QR code extraction</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-en.png" alt="QR code extraction preview for the whole organisation" width="375"><figcaption><p>QR code extraction preview for the whole organisation</p></figcaption></figure>

Check the organisation and the direction **On → Off**. **Cancel** leaves the value unchanged, as in this example. Select **Confirm** only after you have checked and approved the proposed change. Read the value again. If **Undo** is available, check the time remaining.

## Watch the video examples

See [DocBits MCP in practice](video-examples/README.md): everyday work, administration, workflow planning, and Infor insights with charts and morning briefings.

## Triage the work queue

> *"How many documents are waiting for validation, and what types are they?"*

Uses `get_pending_documents_count`, `get_pending_tasks_detail`, `get_top_document_types`. The assistant summarizes the backlog and can drill into any document.

> *"Show me the invoices that errored today and tell me why."*

Uses `search_documents` / `query_document_dashboard` + `get_document_logs` to find errored documents and explain the failure from the logs.

## Find and inspect a document

> *"Open invoice INV-2026-00231 and show the extracted fields and the line items."*

Uses `get_document_by_name`, `get_extracted_fields`, `get_extracted_tables`. The assistant returns the header data and the table, and can fetch the page image with `get_page_image` if you want to see the source.

> *"Search all documents from vendor 'ACME GmbH' last month over €10,000."*

Uses `search_documents` / `query_document_dashboard` with fielded filters.

## Correct and approve

> *"On document 84213, set the PO number to 4500098123 and the due date to 2026-07-15, then validate it."*

Uses `update_document_fields` then `validate_document`. The assistant reports any validation errors so you can fix them.

> *"Validate and export document 84213 to the ERP, but show me the export preview first."*

Uses `get_export_preview`, then `validate_and_export` once you confirm.

## Fix a table extraction

> *"The line-item table on this delivery note is missing two rows, re-extract it with AI, hide the *Charges* column, and keep that for the next delivery notes with this layout."*

Uses `extract_table_ai` to re-run the AI table on the document, `apply_ai_table_formatting` to hide the column, and `save_table_training_rules` to store the result for the recognized layout; the next delivery note with this layout is extracted the same way. `get_extracted_tables` shows the final table. Useful for documents where the rule-based extraction missed rows.

## Analytics & reporting

> *"Give me an executive summary for this month: volume trend, touchless rate, and top 5 document types."*

Uses `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Great for a quick management update without opening the dashboard.

## E-invoicing (eDocs)

> *"Which electronic invoice formats are enabled for us, and does this ZUGFeRD file extract correctly?"*

Uses `list_electronic_document_types` + `test_electronic_document`, then `verify_electronic_documents` to confirm the extracted fields.

## Configuration changes

> *"Enable QR-code extraction for our organization and confirm the preference is set."*

Uses `set_preference` (which clears the cache automatically) + `get_preference` to confirm. The keys for document extraction are listed under [Preference keys](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#preference-keys).

> *"List our document types and show the field settings for 'Invoice'."*

Uses `list_document_types` + `get_field_settings`.

## Check settings and troubleshoot with MCP

Use the tools listed by your connection. Availability depends on your release, permissions and enabled modules. The screenshots show where to check the results in DocBits. Ask for a separate confirmation before each change, including an undo.

### Which document types would change?

> Show the current settings for credit notes and preview any changes. Wait for my approval.

![Document types with separate switches for activation and extraction](../../.gitbook/assets/doctypes-activation-20261207.png)

Check the correct row and switch. If the current value changes, request a fresh preview.

| Task|MCP tools |
| --- | --- |
| Find the setting|`find_setting` returns matching settings. `run_config_checks` checks the configuration. `search_docs` searches public help. |
| Change one value|`apply_setting` only previews the value. After approval, `confirm_setting_change` saves it. `undo_setting_change` restores the previous value. |
| Change several related settings|Check the scope with `preview_settings_action`. Confirm with `confirm_settings_action` and use `undo_settings_action` for an authorised undo. |

### Why are imports missing?

> Compare email and FTP failures without revealing connection details or changing anything.

![FTP import options for file selection and retries](../../.gitbook/assets/import-ftp-wizard-options-20261207.png)

Check the file pattern and retry interval here. The connection summary omits paths and file patterns.

| Task|MCP tools |
| --- | --- |
| Check sources|`read_import_email` lists mailboxes. `read_import_ftp` shows FTP status and failed attempts. Compare both with the last successful import. |

### Why was a field flagged?

> Show the stored evidence for this invoice. Check one rule without saving a change.

![Rule execution log with filters for document and result](../../.gitbook/assets/rule-execution-logs-page-20261207.png)

In NOVA, use the document ID to find the run. An active rule alone does not prove that it ran.

| Task|MCP tools |
| --- | --- |
| Inspect the evidence|`list_validation_rules` lists rules for the document type. `explain_document_rules` explains the stored results. |
| Test one rule|Pass `document_id` and either `rule_id` or `rule` to `test_validation_rule`. Use `list_improvement_requests` to review proposed improvements separately. |

### Why did a purchase order fail to match?

> Check whether the order arrived and show recurring differences for this supplier. Leave tolerances unchanged.

![Purchase order settings for quantity and unit price tolerances](../../.gitbook/assets/doc-type-settings-po-card-20261207.png)

Check the unit of measure before considering a higher tolerance.

| Task|MCP tools |
| --- | --- |
| Check the import|`get_po_sync_status` looks up the exact order number. `read_po_matching` shows the current matching settings. |
| Find patterns|`touchless_get_po_match_patterns` uses `supplier_key` to analyse failed automatic matches that users resolved manually in the last 90 days. |

## Health & diagnostics

> *"Is the DocBits API and the processing worker healthy right now? Who am I connected as?"*

Uses `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Tips

- **Be specific about the document** — an ID or exact filename is fastest; otherwise the assistant will search first.
- **Ask for a preview before exporting** — `get_export_preview` shows a summary of the header fields and matched lines before `validate_and_export` starts the export. It is not the file that is sent to the ERP.
- **Permissions apply** — the assistant can only do what your DocBits user or API key is allowed to do. Approvals and exports respect your role and ACLs.
- **Production care** — the MCP acts on real data. On customer/production environments, prefer read/preview actions and confirm before approving, exporting, or deleting.
