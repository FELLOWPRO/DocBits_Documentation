# Settings Assistant: What the Chat Can Do

The chat of the [Settings Assistant](README.md) answers questions about your settings, warns you when an import stops working, and, with your confirmation, changes a setting for you. It saves you from searching the Settings menu when you know **what** you want but not **where** the setting is, or when you wonder **why** something does not happen.

{% hint style="warning" %}
The assistant can change settings of your live organisation, including switching document types off and deleting a field or an import connection. It never changes anything on its own: you always see a preview and confirm first. Read the preview carefully, especially the **current → proposed** values. See [Changing settings safely](#changing-settings-safely).
{% endhint %}

## What it can do

| You want to… | Example | What you get |
|---|---|---|
| Find a setting | "Where do I find the email import settings?" | The path (for example Settings / Import) and an **Open setting** button that jumps to the setting and highlights it |
| Understand a setting | "How do I enable barcode detection?" | A short explanation of each matching setting: when to switch it on, when to leave it off |
| Check your configuration | "Why isn't PO matching active?" | The current value of each related setting in your organisation (**Current: On** or **Current: Off**) and which one blocks you |
| Spot a broken import | A red card at the top of the panel | Which mailbox or FTP connection fails, how often, and a likely reason |
| Change a setting safely | **Switch off** on a failing mailbox in a finding card | A preview of the change. Nothing is saved until you confirm. |
| Learn a page | **Watch video explanation** | A short video for the page you are on (selected pages only) |

## Ask questions

Type a question in the field at the bottom ("Ask a question about your settings…") and press **Enter**. The assistant shows what it is doing ("Reading configuration…", "Searching documentation…", "Writing answer…"), and you can stop it at any time with **Stop**.

When you open the panel on a settings page, it greets you for **that page** and offers three questions that fit it. Click a question and it is sent immediately. During a conversation, the chip **Help with this page** stays at the bottom and asks "What can I configure on this page?".

| Page | Example questions |
|---|---|
| Company Information | "How do I change our company address?", "Where do I upload our logo?", "Which domains are registered for our organization?" |
| Import | "Is email import active for us?", "Which email address do we send documents to?", "How do I set up an FTP or SFTP import?" |
| Classify & Extract | "Which AI model is used for extraction?", "Is splitting documents on barcodes active for us?", "Can I use a different AI model for one supplier?" |
| Users | "How do I invite a new user?", "How do I make a user an administrator?", "How do I deactivate a user?" |
| Settings overview | "How do I enable barcode detection?", "Why isn't PO matching active?", "Where do I find the email import settings?" |

### Choose an expert

The button beside the question field shows **Automatic** until you pick an expert. Click it to open **Choose an expert**:

| Expert | Covers |
|---|---|
| Automatic | Based on your question |
| DocBits Table Expert | Rows, columns and training |
| PO-Matching | Purchase orders and receipts |
| Export | Errors, mapping and Infor IDM |
| Touchless & readiness | Reduce manual steps |
| Rules & scripts | Design and test validation |
| Document types & fields | Recognition, layout and required fields |

Pick an expert when you already know the area you are asking about; with **Automatic** the assistant decides from your question. While an expert is selected and the conversation is empty, the panel offers one suggested question for that expert. The expert stays selected for the questions you send until you switch back to **Automatic** or start a new conversation. While an answer is running, the selector is unavailable.

### Example: find a setting

You ask **"How do I change our company address?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address.png" alt="The assistant answers with the path to the company address and an Open setting button"><figcaption><p>The answer names the place; the card gives the exact path and an <strong>Open setting</strong> button.</p></figcaption></figure>

Click **Open setting**: DocBits opens the page, scrolls to the setting and highlights it for a few seconds.

### Example: understand a setting that has several names

You ask **"How do I enable barcode detection?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode.png" alt="The assistant explains the three barcode settings and when to enable each"><figcaption><p>When a word fits several settings, the assistant lists each one with <strong>Enable when</strong> and <strong>Leave off when</strong>.</p></figcaption></figure>

"Barcode detection" can mean three different settings, so the assistant asks _Did you mean: QR Code Extraction, Barcode Assignment, or Split Document on Barcode?_ and explains each:

* **QR Code Extraction**: reads supported barcodes and QR codes automatically during processing. Enable it when your documents carry useful codes.
* **Barcode Assignment**: lets a reviewer assign decoded barcode values to fields by hand during validation. It needs extraction to detect the code first and does not make processing touchless.
* **Split Document on Barcode**: splits one uploaded file into separate documents at separator pages. Use it only when the separator codes are reliable.

### Example: find out why something does not happen

You ask **"Why isn't PO matching active?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching.png" alt="The assistant shows the current value of each PO matching setting"><figcaption><p>For a "why" question the assistant reads your configuration and shows each setting with its <strong>Current</strong> value.</p></figcaption></figure>

In this example PO Matching is **On** for all four document types, and the setting **Auto export if PO matched 100%** is **Off**, so automatic matching and export do not run. Each card shows **Current: On / Off** and an **Open setting** button, so you can fix it right away. For the matching rules and tolerances, see [Purchase Order Matching Rules](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md). To see why documents of a supplier do not match, open [Touchless Intelligence: PO Matching Diagnosis](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Example: custom validation rules

On **Settings → Document Types → Custom Validation Rules** the panel suggests questions for that page, such as **Which validation rules exist for this document type?** and **What happens when a validation rule fails?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules.png" alt="The Custom Validation Rules page with the rule list in the middle and the Settings Assistant with three suggested questions on the right"><figcaption><p>The <strong>Custom Validation Rules</strong> page with the assistant on the right.</p></figcaption></figure>

Use the assistant here to find the right setting and to learn what a rule does. To create or change a rule, work on the page itself: see [Custom Validation Rules](../global-settings/document-types/custom-validation-rules.md) and [Duplicate a Custom Validation Rule](../global-settings/document-types/duplicate-a-custom-validation-rule.md). Do not confuse **Custom Validation Rules** (rules for the fields of a document type) with **E-Invoice Validation** (the check of XRechnung, ZUGFeRD and Factur-X files).

### Links and screenshots in answers

* Answers can contain **View documentation** links. They only point to docs.docbits.com and open in a new tab. They appear when the documentation search is available for your environment.
* Answers can show **screenshots** from the documentation. Click a thumbnail to enlarge it.
* **Copy answer** (the small copy icon next to an answer) copies the text.

If a question is outside the settings area, or the assistant finds nothing about it in the DocBits information it has, it says so (_I can't find anything about … in the DocBits information available here_) and links to the closest page. It does not guess.

## Findings: the assistant warns you

When something in your setup has stopped working, a **red card** appears at the top of the panel. You do not have to ask. The assistant checks again whenever you open the panel and whenever you return to the browser tab.

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded.png" alt="An expanded finding card showing one mailbox that is switched off after three failed attempts"><figcaption><p>An expanded finding: the mailbox, its state (<strong>Switched off</strong>), the number of failed attempts and the reason.</p></figcaption></figure>

There are currently two checks:

| Check | Card title | What it counts |
|---|---|---|
| Email import | "Email import: 1 mailbox affected" | Mailboxes with failed sign-ins |
| FTP import | "FTP import: 2 connections affected" | Connections with failed connection or sign-in attempts |

Each card has three buttons:

* **Show errors** (then **Hide**) lists up to ten affected mailboxes or connections with the state (**Switched off** or **Retrying**), the number of failed attempts and the reason.
* **Open import settings** opens **Settings → Import**.
* **Help me fix this** starts a chat in which the assistant walks you through the reason.

The summary line tells you how serious it is: _Switched off: nothing is being imported from here._ means that nothing arrives; _Still being retried, but imports are probably failing._ means DocBits keeps trying but the sign-in does not work; a mix of both is shown as, for example, _1 switched off, 2 still being retried._

### Reasons you may see

| Reason shown | What to do |
|---|---|
| Sign-in blocked by policy (for example basic authentication disabled, or an app password/MFA is required) | Ask your mail administrator for an app password or switch the mailbox to modern authentication |
| Sign-in rejected (check username and password) | The password changed. Enter the new one in the import settings |
| Mailbox or path not found | The mailbox was renamed or deleted. Check the address or folder |
| Server not reachable | Check the server name and your firewall |
| Timeout while connecting | The server is slow or blocked. Try again later |
| Certificate or TLS connection failed | Check the encryption setting and the server certificate |
| Reason could not be determined | Open the import settings and test the connection |

### Switch off or delete a failing connection

On an expanded row you can use **Switch off** (shown only while the connection is on) or **Delete**. Both ask for confirmation first. After **Switch off**, a result line with an **Undo** button appears. **Delete is permanent**: _It is removed permanently and cannot be undone_, and the result line has no **Undo**. If someone else changed the mailbox in the meantime, you see _This mailbox was changed in the meantime. Please check it and try again._ and nothing is changed.

## Changing settings safely

The assistant never changes anything on its own. Every change follows the same steps:

1. **Preview**: you see the setting, its scope (**Organization**) and the **current → proposed** value. Nothing is saved yet.
2. **Your confirmation**: you click **Confirm** (or **Yes**). Only an organisation administrator can do this.
3. **Result line**: the chat shows **Changed: (setting) → (value)**.
4. **Undo**: where a change can be undone, a button with a countdown (for example "14 min left") lets you take it back within 15 minutes. The change is also recorded in the log.

If the value changed since you opened the dialog, you see _This setting changed since you opened this dialog. Preview it again._ and nothing is applied.

**Example (illustrative).** A recommendation card for **Auto export if PO matched 100%** shows an **Apply** button next to **Open setting**. You click **Apply**; the dialog **Apply this change?** shows _Current: Off → Proposed: On_; you click **Confirm**; **Setting updated.** appears with an **Undo** button. Cards without an **Apply** button are for navigation only: use **Open setting** and change the value yourself.

### What the assistant can change

| Change | Example request (illustrative) |
|---|---|
| A single organisation setting (**Apply** on a recommendation) | "Switch on automatic PO match and export" |
| Document types on or off | "Deactivate document type Delivery Note" |
| Rename an access group | "Rename the group Buyers to Purchasing" |
| Search mode of a lookup field (Auto or Manual) | "Search suppliers manually instead of automatically" |
| Delete a field | "Delete the field Cost Center" |
| Create an inactive validation rule from a catalogue | Open **Custom Validation Rules** and describe the check |
| Create an inactive transformation rule | "Create a rule that removes dashes from the supplier VAT number" |
| Switch off or delete an import connection | Use the buttons in the finding card |

Switching off a document type, deleting a field and deleting an import connection affect live processing. Check the preview twice. Deleting an import connection cannot be undone, and for the other changes do not assume that **Undo** is offered.

### Rule drafts

If you ask for a **transformation rule**, the assistant shows a **Rule preview** first: the rule name and a plain sentence ("Remove dashes from the supplier VAT number"), the target (header field, column of a table, rows of a table, document attribute) and a test on sample documents, for example **Applies to 4 of 5 samples** (the numbers are an example), with each document marked **Applies**, **Does not apply** or **Applies, no change**.

With **Create rule** you save it. The rule is created **inactive**: you activate it yourself after checking it. You can undo the creation for 15 minutes; after that, delete the rule in the rule list.

## Step-by-step guides

For larger tasks, the assistant guides you step by step:

* [Rescue failed exports](rescue-failed-exports.md): `/export`
* [Go live step by step](go-live-step-by-step.md): `/golive`
* [Improve a supplier](improve-a-supplier.md): `/suppliers`
* [Bring settings to another organisation](bring-settings-to-another-organisation.md): `/transport`
* [Why can't I see or change a document?](ask-for-document-access.md): for all users, in the dashboard and in the document

## Video explanations

On selected pages (currently **Layouts**, **Users** and **Sub-Organizations**) the assistant offers **Watch video explanation**. The video plays in the panel, has captions and a transcript (**Show transcript**), and uses your language when a version exists.

## Limits and messages

A question can have up to 4000 characters, a conversation keeps the last 50 turns in your browser, and at most 10 rules per hour can be created through the assistant.

| Message | Meaning |
|---|---|
| Too many requests. Please wait a moment. | You sent many questions quickly. **Retry** becomes active after a short wait. |
| Available to administrators only. | Your account is not an organisation administrator. |
| The assistant is temporarily unavailable. | Try again in a few minutes. |
| The assistant is taking too long to respond. | The answer did not start in time. Click **Retry**. |
| Something went wrong. Please try again. | A general error. The **Error ID** can be copied for support. |
| The assistant is being set up | The feature is not yet available in your environment. |
| You've switched organizations — this response no longer applies here. | You changed organisation while an answer or a change was open. |

## Tips

* Ask for **one thing at a time**. "Where is the email import and is it on?" works better as two questions.
* Say **what you want to achieve**, not the name of a setting. "I want invoices to be exported without anyone looking at them" finds the right settings.
* Not sure? Use **Open setting** and look at the page.

## Related pages

* [Settings Assistant](README.md)
* [Analytics Dashboard](../../analytics-dashboard/README.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**How do I review a proposed change?** · [Operations and handover](../../../practice/50-cases.md#set-9) · [Organisation admin · change QR code extraction](../../../practice/50-cases.md#chat-5)
