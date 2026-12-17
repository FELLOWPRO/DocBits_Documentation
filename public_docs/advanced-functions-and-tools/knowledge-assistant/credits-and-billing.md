# Credits and billing

Company Brain uses credits when documents are imported into a knowledge base. This page explains how the credits are counted.

## What is counted

Each imported document uses credits by its pages:

* **1 page = 1.00 credit.**
* A document uses at least 1 credit, even when it has fewer pages or DocBits cannot read a page count.
* DocBits takes the page count from the document. If the document carries none, it uses the number of pages that went through text recognition, and otherwise it counts 1 page.
* Each imported document is counted once. A repeated report of the same import is ignored.

If a document needed text recognition (a scan or a photo), the import is booked under its own usage method, **RAG import with OCR**. Today both methods count the same, 1.00 credit per page.

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## What is not counted here

This page covers the import of documents. Asking a question in Chat, running an agent or an automation is not part of this counting. <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## Message budget in the chat

The chat shows a monthly message budget next to the send button: a small ring and the number of messages left in the month. Hovering over or focusing the ring shows the label, for example **5 messages left.**

* When no message is left, the chat reads **Monthly allowance used up.** and names the date the budget resets. The send button stays disabled until the budget resets.
* When 10 or fewer messages remain, administrators see a notice with **Change limit** (or **Raise limit to N messages**) and **Later**; when nothing is left, the second button reads **Wait until next month**.
* While the booking of the month's budget is still open, the label adds **Monthly budget renewal pending.**
* A limit of 100 free messages a month is named as such in the label.

Only administrators open the packages dialog from the ring; other users see the number and, once the budget is used up, read **Contact your administrator if needed.**

<!-- Beleg: DocBits_Web AssistantComposer.vue (Commit 494ea133521d64ec833de7de8304482127a38305): assistant-chat__usage mit data-test assistant-messages-left, Labels aus usageLabel/resetText (assistant_monthly_used_up, assistant_monthly_contact_admin, assistant_monthly_change_limit, assistant_monthly_raise_limit, assistant_monthly_wait_next_month, assistant_monthly_later), 100 kostenlose Nachrichten pro Monat, pendingRenewal. -->

## Sub-organizations

The import is booked for the organization and, when the knowledge base belongs to a sub-organization, for that sub-organization.

## Example

A knowledge base receives a 12-page contract (digital PDF), a 3-page scanned letter and a 1-page photo of a delivery note.

| Document | Pages | Method | Credits |
| --- | --- | --- | --- |
| Contract | 12 | Import | 12.00 |
| Scanned letter | 3 | Import with OCR | 3.00 |
| Photo | 1 | Import with OCR | 1.00 |

The three imports use 16.00 credits.

## Keep the consumption low

* Upload only documents that belong in the knowledge base. A knowledge base description that says what does not belong helps your colleagues.
* A document that is uploaded again is rejected and does not use credits again.
* The knowledge graph and other optional functions make additional model calls while documents are read. See [Knowledge graph](knowledge-graph.md).

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
