# DocBits MCP

Your job title does not grant access. The settings assistant must be enabled and you need access to Settings. In a document, the validation assistant explains blocking fields. MCP uses the rights of the connected account.

[Examples](examples.md) · [50 practical cases by task](../../practice/50-cases.md) · [Settings Assistant](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v2/en.mp4" %}

DocBits exposes a **Model Context Protocol (MCP)** server that lets AI assistants work with your documents, extraction, search, analytics, and configuration — directly from a chat or coding session. Any MCP-compatible client can connect: **Claude Code**, **Claude Desktop**, **Google Gemini CLI**, **OpenAI Codex**, or any custom integration.

The server is mounted on the DocBits API at `/v3/mcp` and is scoped to your organization — every call runs with the permissions of the user (or API key) that connected.

{% hint style="info" %}
**Endpoint — use your region (EU or US):**

* Production (EU) — `https://eu.api.docbits.com/v3/mcp`
* Production (US) — `https://us.api.docbits.com/v3/mcp`

Use [Quick Connect](quick-connect.md) for copy-and-paste commands per environment (Sandbox and Production, EU and US). See [Setup & Configuration](setup-and-configuration.md) for API key login and how the OAuth sign-in works.
{% endhint %}

## What Can You Do?

With DocBits MCP an assistant can, on your behalf:

* **Find and read documents** — list, search (full-text and fielded), open a document, read its status, logs, page images, and export preview
* **Work on extracted data** — read extracted fields and tables, correct field values, extract tables with AI, validate, approve, and export to your ERP
* **Query the dashboard** — run dashboard queries in natural language and inspect search capabilities
* **Pull analytics** — executive summaries, success rates, volume trends, top document types, and pending-task detail
* **Handle e-invoices (eDocs)** — list electronic-document types, test and verify e-documents, manage custom extraction attributes
* **Read and change configuration** — organization preferences, document types, field settings, users, and cache
* **Check health** — API and Celery health, current user, and API info

## Tools Overview

DocBits MCP groups well over a hundred tools into the categories below (the exact number grows with every release; your assistant lists the current set). Most mirror existing DocBits REST endpoints, see the [API Reference](https://api.docbits.com/docs) for request/response detail. An assistant picks the right tool automatically from your request; the tables are a map of what is available.

**Effect** shows whether a tool only reads data (*Read*) or can change something (*Write*). Write tools change documents, settings or rules of your organization, or start processing. **Key parameters** lists the most important parameters; `*` marks a required one.

### Documents & Processing

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `list_documents` | List documents for the organization (filterable) | Read | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | Open a document by ID or filename | Read<br>Read | `doc_id`\*<br>`name`\* |
| `upload_document` | Upload a new document for processing | Write | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | Current pipeline status of a document | Read | `doc_id`\* |
| `get_document_logs` | Processing log entries for a document | Read | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | Page through the organization's service logs | Read | `page` |
| `restart_document` | Re-run the processing pipeline | Write | `doc_id`\* |
| `delete_document` | Delete a document | Write | `doc_id`\* |
| `get_pending_documents_count` | How many documents await validation | Read | – |

### Extraction & Validation

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | Read extracted header fields | Read<br>Read | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | Open a document the way the validation screen does; fetch the next one in the queue | Read<br>Read | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | Page image for visual checks | Read | `doc_id`\*, `page` |
| `update_document_fields` | Correct or set field values | Write | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | Run field validation rules | Write | `doc_id`\* |
| `approve_document` | Approve a validated document | Write | `doc_id`\*, `notes` |
| `validate_and_export` | Validate then export to the ERP | Write | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | Summary of the header fields and matched lines before the export; not the file sent to the ERP | Read | `doc_id`\* |

### Table Extraction

Everything the validation screen and the table-column settings can do with line-item tables. Configuration tools change the organization's document types; extraction and correction tools work on one document; rule tools store what DocBits learned for a recognized layout.

#### Configuration

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `list_tables` | All line-item tables of the organization, including the inherited default tables | Read | – |
| `get_table_config` | Columns of a document type, with the Required / Read Only / Hidden / Use AI flags | Read | `doc_type`\* |
| `create_table` | Add a second line-item table to a document type | Write | `doc_type_name`\*, `table_name`\* |
| `delete_table` | Remove a line-item table and its columns from a document type; default tables cannot be deleted | Write | `table_id`\* |
| `add_table_column` | Add a column to a table | Write | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | Remove a column from a table | Write | `column_id`\* |
| `set_ai_table_config` | Switch table extraction and AI table extraction on or off for the organization and set the vision mode (`off`, `vision`, `hybrid`, `auto`) | Write | `enabled`, `use_vision`, `vision_mode` |

#### Extraction

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `extract_table_ai` | Run the AI table extraction on a document (text or vision) | Write | `doc_id`\*, `table_name` |
| `extract_table_only` | Extract the table without touching the header fields (rules or AI) | Write | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | Rule-based extraction from coordinates you pass, the first step of a table training through the API | Write | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | Read extracted line-item tables | Read | `doc_id`\*, `table_name` |

#### Correction

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | Show what a formatting change would do to an AI table, without saving the document or a rule | Read | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | Reformat an AI table: add AI instructions, remap or hide columns | Write | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | Apply a user's correction to an AI table or a rule-based table | Write | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | Change which extracted column feeds which configured column; for rule-based tables only | Write | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### Rules

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `list_table_rules` | All saved table rules that apply to a document | Read | `doc_id`\* |
| `save_table_rules` | Store the coordinate rules from `extract_table_nonai` for the recognized layout | Write | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | Store the final, corrected table as a rule, so the next document of this layout is extracted the same way | Write | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | Remove the saved rules of the document's layout; the next document with this layout falls back to the AI | Write | `doc_id`\* |

#### Report

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `get_table_extraction_report` | How the table of one document, or the tables of one supplier, were extracted (rules, AI, model), with a preview | Read | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | Suppliers you can run the report for | Read | `limit`, `include_configuration` |
| `explain_table_extraction` | Explain how the AI table of a document got its values: configuration, run, column mapping and recommendations | Read | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | Extract one document of a supplier with the tiers Full, Fast and Nexus and compare the tables; nothing is saved, the AI calls are billable | Read | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### Search & Dashboard

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | Full-text and filename search | Read<br>Read | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | Natural-language dashboard query | Read | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | Show how a query was interpreted | Read | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | Which search features the org has enabled | Read | – |
| `diagnose_document_search` | Why a document does or does not show up for a given search, classical vs. full-text, side by side | Read | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | Whether a document is present in the document, text and vector indices, and when each was written | Read | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | Read the columns shown on the document dashboard | Read | `dashboard_type`, `doc_type` |

### Touchless Intelligence

Why documents need human involvement and what to change so that fewer do. Every tool here is read-only except `touchless_apply_change`, which writes exactly one previewed setting change.

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `touchless_get_summary` | Touchless scorecard for the organization: how many documents went through untouched, by period and segment | Read | `period`, `doc_type` |
| `touchless_list_segments` | Values you can segment the numbers by (supplier, document type, …) | Read | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | Suppliers ranked by how much manual work they cause | Read | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | Why one supplier's documents stop for a human | Read | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | One recurring issue and the documents it affected | Read | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | Full touchless history of one document | Read | `doc_id`\* |
| `touchless_explain_pipeline` | Where in the pipeline a document or a cluster stopped | Read | exactly one of `doc_id`, `issue_signature`; `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | Why PO matching succeeded or failed, with the rule set and tolerance maths | Read<br>Read | exactly one of `doc_id`, `issue_signature`; `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | What to change, not just what went wrong | Read | `supplier_key`, `window` |
| `touchless_list_change_proposals` | Setting changes that would raise the touchless rate, with the expected lift | Read | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | Dry-run one proposal: nothing is written | Read | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | Apply one previewed proposal to the organization | Write | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | What an applied change turned out to be worth | Read | `change_id`\*, `window` |

The full loop from finding a problem to checking an applied change is described under [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md).

### Analytics & BI

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `get_executive_summary` | High-level KPIs for the organization | Read | `period` |
| `get_success_rates` | Touchless / straight-through rates | Read | `period` |
| `get_volume_trends` | Document volume over time | Read | `period`, `step` |
| `get_top_document_types` | Most frequent document types | Read | `period` |
| `get_pending_tasks_detail` | Detail of outstanding work | Read | `max_age_hours` |

### Electronic Documents (e-invoices)

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `list_electronic_document_types` | Supported e-invoice formats (ZUGFeRD, XRechnung, Factur-X, UBL, …) | Read | – |
| `test_electronic_document` | Classify and extract a sample e-document | Read | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | Verify e-document extraction | Write<br>Read | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | Manage custom extraction attributes | Read<br>Write | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### Master Data

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `get_supplier_invoice` | Read the persisted supplier-invoice (BOD) data by invoice, supplier or document | Read | exactly one of `invoice_id`, `supplier_id`, `document_id` |

### Configuration, Admin & Health

| Tool | Description | Effect | Key parameters |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | Read and change org preferences | Read<br>Read<br>Write | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | Inspect the document-type and field setup | Read<br>Read | –<br>`doc_type`\*, `profile` |
| `list_users` | List organization users | Read | – |
| `clear_org_cache` | Clear cached configuration | Write | – |
| `check_api_health`<br>`check_celery_health` | Service health | Read<br>Read | –<br>– |
| `get_current_user`<br>`get_api_info` | Identity and API metadata | Read<br>Read | –<br>– |

The keys for document extraction are listed under [Preference keys](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#preference-keys).

## Next steps

* [**Setup & Configuration**](setup-and-configuration.md) — connect Claude Code, Gemini CLI, or Codex (with login or API key)
* [**Examples**](examples.md) — real things customers ask the assistant to do
* [**Electronic Documents (eDocs)**](edocs-mcp/) — deep dive on the eDoc tools: inspect/test e-invoice processing and manage custom extraction/preview rules (same endpoint, same login)
* [**Workflows & Cards (DocFlow)**](docflow-mcp/) — manage advanced workflows and partner cards

{% hint style="info" %}
**One MCP for everything.** The eDoc tools and the **Workflows & Cards (DocFlow)** tools run on the **same** `api.docbits.com/v3/mcp` endpoint with the same DocBits login. DocFlow tools appear there with the prefix `docflow_` (for example `docflow_list_workflows`); the DocFlow page documents them under their bare names. Connecting to the DocFlow host directly is still possible but no longer necessary.
{% endhint %}

[Configure DocBits with Claude or Codex](configuration-with-claude-or-codex.md): connection, copyable prompts, previews, versioned changes, checks and rollback.
