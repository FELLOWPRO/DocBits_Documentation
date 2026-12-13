# VESTA December Release V2612 (Planned)

> **Sandbox from 8 December 2026. Production rollout scheduled for Wednesday, 16 December 2026.**

This preview reflects the sandbox as of 11 December. Availability depends on the final release, enabled modules and user permissions.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/en.mp4" %}

## New features

V2612 introduces two OCR versions in DocBits, **Nexus** and **Nexus Classic**.

### Approval delegation

**Preview · V2612 availability pending**

You can choose a deputy to approve documents on your behalf during a set period, including the last day of your absence. If someone is unexpectedly unavailable, a team lead can arrange immediate cover. Documents stay assigned to the original approver. The approval history records who acted on whose behalf.

[Set up approval delegation and manage team cover](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### Company Brain

Ask questions across your organisation’s documents and open the source passages to check the answers. For example, compare a product specification with supplier certificates to find out which certificate expires next and which one has no expiry date.

Administrators can enable Company Brain under **Settings → Modules → Document Integration**. Teams can organise documents into knowledge bases, share sources and use agents for recurring questions.

Where enabled, the knowledge graph connects a supplier, an item and its certificates. A team can group these documents in one knowledge base and give an agent the same sources for recurring checks. Administrators choose which models and functions the organisation can use. Web App 11.55.6 includes Company Brain UI package 0.10.23. The service list does not report a separate Company Brain server version.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [Set up a knowledge base](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [Chat with sources](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### Order Intake

Order Intake turns a customer’s email or pasted text into a sales order for review. DocBits matches each line to the item master. If a customer orders “two filters” without an item number, you can compare the suggestions and select the right filter before approving the order. For orders received by email, you can also ask the customer for clarification.

Your organisation needs an **AI Workforce** subscription. An administrator grants access to staff and sets up an active export for **Sales Order (Order Intake)**. PDF orders are outside the current scope.

QA confirmed one export to **Infor M3** in the sandbox. Processing pasted orders can still stall. The fix awaits sandbox verification, and other ERP destinations remain unconfirmed.

[Order Intake](../../end-user-and-partner-section/end-user-section/order-intake.md) · [How to activate](../../end-user-and-partner-section/end-user-section/order-intake.md#how-to-activate) · [Check a new order](../../end-user-and-partner-section/end-user-section/order-intake.md#check-a-new-order) · [Set up the ERP export (administrators)](../../end-user-and-partner-section/end-user-section/order-intake.md#set-up-the-erp-export-administrators)

### From a Touchless Intelligence report to the documents

Select a reason for manual intervention, narrow the period and document type, then open **Documents**. The side panel keeps the reason, affected area, count and filters visible. Search by supplier to see whether the same problem affects several documents. Where a suggested change is available, the detail view shows the problem and a preview. Applying an edited selection is still under test.

[Use the dashboard](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [Change Proposals and Reports](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### Workflows, requests for information and exports

* **Find a workflow.** Search the log by document ID and open it in a separate window to keep the dashboard in view. A note on a workflow card gives colleagues context at the relevant step. Saving a note and reopening it still needs verification. [Workflow Logs](../../administration-and-setup/workflow/workflow-logs.md)
* **Restart selected workflows.** Select one or more documents in the dashboard and choose which running workflows to restart. QA verified the selection dialog. Execution, permissions and the resulting log are pending final checks.
* **Request missing information.** With *Pending Input*, a reviewer can answer a question while the document remains read-only. The document then returns to the team. QA exercised this path in the sandbox. Email delivery, reminders and expiry remain open. [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **Retry a failed export destination.** If the archive accepts a document but the ERP rejects it, the intended retry targets the ERP alone. The candidate builds contain this change. An end-to-end check with a partial failure is still pending.

### Purchase orders and e-invoices

* **Check purchase order lines.** View the PDF and order data side by side and scroll each independently. On narrow screens the PDF sits above the data. A document-type setting can limit the selection to matchable lines, with an option to show all. QA checked the default selection. The enabled filter still needs a complete run. [Purchase Order Dashboard](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **Trace a value.** The header-field history can show when extraction, a rule, a script or master data supplied a value. Some source sequences are still under review. Scripts can read the original electronic invoice content, including information absent from the rendered document. Selecting this field in the rule editors is still under review.

## Partners and consulting

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v3/en.mp4" %}

**How much time could you free up for customers?** Ask Company Brain a question in everyday language to find the relevant passage in an uploaded customer guide. Use DocBits chat to check settings and MCP to compare target fields and prepare open questions for handover. The customer checks receipt in the ERP and approves changes.

> This estimate assumes a recurring setup, an existing Infor connection, a verified field profile and a prepared template. A time study is still pending.

| Manual | With chat | With MCP |
| ---: | ---: | ---: |
| 240 min | 175 min | 159 min |

In this example, the estimated time for field mapping falls from 60 to 32 minutes. The total already includes this saving.

Ten full setups with MCP could save 13.5 hours a month before preparation and rework.

[**Testing module**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · Run and review a saved test repeatedly in DocBits or through a connected MCP agent. Reusing the steps can save more time than shown here. Juniors can ask in plain language without memorizing menus or field names.

The Infor example requires the relevant features and permissions. To run tests via MCP, an organization admin enables external starts under **Settings → Testing → Inputs** and keeps the tab open.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [Settings Assistant](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## Improvements

The layout editor supports undo, redo and preview. Dashboard exports store amounts as numbers and dates as Excel dates so you can calculate and sort directly.

* **Layouts and settings.** Open an existing layout from the overview without creating a new one. The settings assistant can show who deactivated a setting and when, if the history contains those details.
* **eDocs and email accounts.** Electronic document formats are grouped by country, with previews for XML, JSON and PDF. For an OAuth email account, the edit view exposes the client secret for replacement. QA checked the screen. An import after credential rotation is still pending.
* **Live Testing.** Import a JSON test template into the signed-in browser or start a run through MCP. After deleting, undoing or reordering recorded steps, the displayed step numbers match the run log. [Templates](../../administration-and-setup/setup/testing/testing-module/templates.md)

## Performance

The app requests subscription details once per session and loads balances only when needed. Saving a document clears the relevant cache entries and avoids processing extracted values twice.

In a sandbox benchmark with a synthetic 10.02 MB document, the data preparation step took **54.8% less time**. The time saved for the entire document depends on its size, the rules and system load.

* **App startup.** In two new sandbox sessions, each session made one subscription request. Eight measured requests took 50–118 ms, averaging 77.9 ms. Opening the usage view loads the balance separately.
* **Saving a large document.** Preparation fell from 84.6–93.7 ms to 36.9–41.0 ms in the benchmark above. QA also observed 762 sandbox saves without a data-cleaning error. Four API instances showed targeted cache eviction after a save.
* **Parallel work.** The API groups lookups for master-data aliases and field validation rules. Scaling now accounts for the backlog of normal-priority tasks. Search index repair continues past the first batch and skips organisations with vector search disabled. Production response times can be measured after rollout.

## Bug fixes

* CII invoices now include price-level surcharges in line charges and the header total for charges.
* The barcode and QR code splitting setting persists after a reload. Scrolling through the assignee filter no longer moves the list back to the top.
* Reimporting a large purchase order preserves its lines. A workflow that reaches the nesting limit now shows the reason it stopped.

* **Extraction and matching.** A temporary database timeout when loading the extraction structure triggers a retry. A quantity tolerance supplied as text no longer leaves a document stuck during export. In staging, the same purchase order with 7,000 lines was imported twice with its lines preserved.
* **Dashboard and suppliers.** A direct workflow-log link opens even when its document is outside the visible dashboard results. The supplier creation dialog opens when a previously configured custom field has since been removed. Task views use the local day/month order.
* **Reporting and export.** Touchless diagnostic rates use the full server counts. A blocked duplicate export shows an explanation in the case tested. The dashboard batch export releases its lock before its time limit. QA observed 472 runs in eight hours without a timeout on an earlier sandbox build.

## Release in numbers

* **1,804 release-related pull requests** from 17 November to 11 December, 18:05 CET. The 16 service histories account for 1,751 and the new Company Brain package for 53. All 17 repositories together recorded 4,679 merges over the period, including work outside these builds.
* **15,392 test definitions added and 2,528 removed**, a net gain of 12,864 across the 16 service repositories. Separately, QA identified 1,855 newly documented test case IDs and 9,097 steps with a result in 594 distinct reports.
* **At least 486,712 automated sandbox executions** returned a result across the EU and US environments. Of these, 480,502 passed and 6,210 failed. Another 7,701 were skipped. These figures include repeat runs across builds. Of the executions with results, 49,561 could be matched to the same source revision or file tree as a listed candidate.

Final checks include second-level approval permissions, retrying a partially successful export, OCR processing and Company Brain activation and source access across organisations.

## Production and sandbox versions on 11 December

Both environments reported 15/15 services loaded. Ideas also reports a version, with no health indicator. For Auth Bridge, the two source trees differ only in version and deployment markers. The 53 Company Brain PRs are counted separately from the table.

| Component | Production | Sandbox candidate | Release PRs |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[Release notes](README.md) · [VESTA November Release V2611](vesta-hotfix-18-november-2026.md)
