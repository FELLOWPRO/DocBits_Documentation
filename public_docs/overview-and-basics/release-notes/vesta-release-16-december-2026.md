# VESTA December Release V2612 (Planned)

> **Sandbox from 8 December 2026. Production rollout scheduled for Wednesday, 16 December 2026.**

This preview reflects the sandbox as of 11 December. Availability depends on the final release, enabled modules and user permissions.

## New features

### Company Brain

Ask questions across your organisation’s documents and open the source passages to check the answers. For example, compare a product specification with supplier certificates to find out which certificate expires next and which one has no expiry date.

Administrators can enable Company Brain under **Settings → Modules → Document Integration**. Teams can organise documents into knowledge bases, share sources and use agents for recurring questions.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md)

* **Touchless Intelligence.** See why a document needed manual intervention. Filter by supplier, period or document type and open the affected documents in a side panel.
* **Workflows.** Search logs by document ID, open them in a separate window and attach notes to workflow cards.
* **Purchase orders and e-invoices.** Compare a PDF with the purchase order data side by side. Rules and scripts can also check the original electronic invoice content.

## Improvements

The layout editor supports undo, redo and preview. Dashboard exports store amounts as numbers and dates as Excel dates so you can calculate and sort directly.

## Performance

The app requests subscription details once per session and loads balances only when needed. Saving a document clears the relevant cache entries and avoids processing extracted values twice.

In a sandbox benchmark with a synthetic 10.02 MB document, the data preparation step took **54.8% less time**. The time saved for the entire document depends on its size, the rules and system load.

## Bug fixes

* CII invoices now include price-level surcharges in line charges and the header total for charges.
* The barcode and QR code splitting setting persists after a reload. Scrolling through the assignee filter no longer moves the list back to the top.
* Reimporting a large purchase order preserves its lines. A workflow that reaches the nesting limit now shows the reason it stopped.

## Release in numbers

From 17 November to 11 December, the version histories covered 1,804 pull requests, including 53 from the Company Brain package. The 16 service repositories gained 12,864 test definitions net. QA recorded 1,855 new test case IDs and at least 486,712 automated sandbox test executions, including repeat runs across builds.

[Release notes](README.md) · [VESTA November Release V2611](vesta-hotfix-18-november-2026.md)
