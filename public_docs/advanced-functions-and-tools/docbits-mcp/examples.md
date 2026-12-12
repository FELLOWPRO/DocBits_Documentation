# Examples

Once DocBits MCP is connected (see [Setup & Configuration](setup-and-configuration.md)), you talk to your assistant in plain language — it picks the right DocBits tools for you. Below are realistic things customers do, with the kind of prompt you'd type and the tools the assistant uses behind the scenes.

{% hint style="info" %}
These work the same in Claude Code, Gemini CLI, and Codex — the prompts are natural language, not commands.
{% endhint %}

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

> *"The line-item table on this delivery note is missing two rows, re-extract it with AI, hide the *Charges* column, and keep that for this supplier."*

Uses `extract_table_ai` to re-run the AI table on the document, `apply_ai_table_formatting` to hide the column, and `save_table_training_rules` to store the result for the supplier; the next delivery note from them is extracted the same way. `get_extracted_tables` shows the final table. Useful for documents where the rule-based extraction missed rows.

## Analytics & reporting

> *"Give me an executive summary for this month: volume trend, touchless rate, and top 5 document types."*

Uses `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Great for a quick management update without opening the dashboard.

## E-invoicing (eDocs)

> *"Which electronic invoice formats are enabled for us, and does this ZUGFeRD file extract correctly?"*

Uses `list_electronic_document_types` + `test_electronic_document`, then `verify_electronic_documents` to confirm the extracted fields.

## Master data & supplier enrichment

> *"Add a new vendor (name, VAT, IBAN) to master data, then re-run supplier lookup on document 84500."*

Uses `upsert_vendor_master_data` + `trigger_supplier_lookup`.

## Configuration changes

> *"Enable QR-code extraction for our organization and confirm the preference is set."*

Uses `set_preference` (which clears the cache automatically) + `get_preference` to confirm.

> *"List our document types and show the field settings for 'Invoice'."*

Uses `list_document_types` + `get_field_settings`.

## Check settings and troubleshoot with MCP

Use the tools listed by your connection. Availability depends on your release, permissions and enabled modules. The screenshots show where to check the results in DocBits. Ask for a separate confirmation before each change, including an undo.

The chat examples below come from the Settings Assistant in a test organisation. Ask the question in Settings. Check the first relevant link and compare the result with your own configuration. Answers may vary. These examples show navigation, not a record of MCP calls.

### Which document types would change?

> Show the current settings for credit notes and preview any changes. Wait for my approval.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-en.png" alt="Settings Assistant · Where do I find the field settings for credit notes?" width="375"><figcaption><p>Settings Assistant · Where do I find the field settings for credit notes?</p></figcaption></figure>

![Document types with separate switches for activation and extraction](../../.gitbook/assets/doctypes-activation-20261207.png)

Check the correct row and switch. If the current value changes, request a fresh preview.

| Task|MCP tools |
| --- | --- |
| Find the setting|`find_setting` returns matching settings. `run_config_checks` checks the configuration. `search_docs` searches public help. |
| Change one value|`apply_setting` only previews the value. After approval, `confirm_setting_change` saves it. `undo_setting_change` restores the previous value. |
| Change several related settings|Check the scope with `preview_settings_action`. Confirm with `confirm_settings_action` and use `undo_settings_action` for an authorised undo. |

### Why are imports missing?

> Compare email and FTP failures without revealing connection details or changing anything.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-en.png" alt="Settings Assistant · Where do I check failed FTP imports and retry intervals?" width="375"><figcaption><p>Settings Assistant · Where do I check failed FTP imports and retry intervals?</p></figcaption></figure>

![FTP import options for file selection and retries](../../.gitbook/assets/import-ftp-wizard-options-20261207.png)

Check the file pattern and retry interval here. The connection summary omits paths and file patterns.

| Task|MCP tools |
| --- | --- |
| Check sources|`read_import_email` lists mailboxes. `read_import_ftp` shows FTP status and failed attempts. Compare both with the last successful import. |

### Why was a field flagged?

> Show the stored evidence for this invoice. Check one rule without saving a change.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-en.png" alt="Settings Assistant · Where is the Rule Execution Log for custom validation rules?" width="375"><figcaption><p>Settings Assistant · Where is the Rule Execution Log for custom validation rules?</p></figcaption></figure>

![Rule execution log with filters for document and result](../../.gitbook/assets/rule-execution-logs-page-20261207.png)

In NOVA, use the document ID to find the run. An active rule alone does not prove that it ran.

| Task|MCP tools |
| --- | --- |
| Inspect the evidence|`list_validation_rules` lists rules for the document type. `explain_document_rules` explains the stored results. |
| Test one rule|Pass `document_id` and either `rule_id` or `rule` to `test_validation_rule`. Use `list_improvement_requests` to review proposed improvements separately. |

### Why did a purchase order fail to match?

> Check whether the order arrived and show recurring differences for this supplier. Leave tolerances unchanged.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-en.png" alt="Settings Assistant · Where can I check quantity and unit price tolerances for purchase order matching?" width="375"><figcaption><p>Settings Assistant · Where can I check quantity and unit price tolerances for purchase order matching?</p></figcaption></figure>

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
- **Ask for a preview before exporting** — `get_export_preview` lets you confirm the ERP payload before `validate_and_export` sends it.
- **Permissions apply** — the assistant can only do what your DocBits user or API key is allowed to do. Approvals and exports respect your role and ACLs.
- **Production care** — the MCP acts on real data. On customer/production environments, prefer read/preview actions and confirm before approving, exporting, or deleting.
