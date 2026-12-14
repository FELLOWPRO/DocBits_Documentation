---
hidden: true
noIndex: true
---

# Email

DocBits can import documents from email in two ways. Both are configured under **Settings → Import** (Document Processing).

## Method 1 — Email Import (connect a mailbox)

Connect an email account and DocBits automatically imports documents as new emails arrive. On the Import page, open the **Email Import** section and click **+ New**.

<figure><img src="../../../../.gitbook/assets/email_import_section.png" alt="Email Import section"><figcaption>Email Import — connect a mailbox for automatic document import</figcaption></figure>

Then choose the protocol for your mailbox:

* **IMAP** — see [IMAP](imap.md)
* **OAuth (Office 365)** — see [OAuth Office365](oauth-office365.md)

## Method 2 — Inbound Emails (forward to DocBits)

Forward — or send — emails directly to your organisation's unique inbound address and DocBits imports the attachments automatically. No mailbox connection is required. Open the **Inbound Emails** section on the Import page.

<figure><img src="../../../../.gitbook/assets/inbound_emails_section.png" alt="Inbound Emails section"><figcaption>Inbound Emails — forward documents to your DocBits address</figcaption></figure>

**Main address** — one read-only card shows your organisation's unique inbound address, a copy button and the time of the last email. Forward your documents to this address. Mail sent to the main address follows the selected routing mode.

### Routing to Sub-Orgs based on Sender address

Select one of two modes for email sent to the main address:

* **Accept all senders** (default) — DocBits imports the email into the main organisation. This is the behaviour before this change.
* **Route by sender** — DocBits imports email from a listed sender into the sub-organisation that lists it. DocBits rejects email from all other senders.

A sender address can be assigned to only one sub-organisation. If the sender is already assigned to another sub-organisation, DocBits does not save the change and shows **Sender address is already assigned to another sub-organisation.**

When **Accept all senders** is selected, DocBits keeps the sender mappings. The sender cell of each sub-organisation is inactive and shows **Sender routing off**. The mappings become active again when you select **Route by sender**.

### Routing to Sub-Orgs based on Recipient address

The table lists all sub-organisations. Each row shows the sub-organisation, its own inbound address, the senders that route to it from the main address and the time of the last email. A row without email shows **No e-mails yet**.

* Use the search field to find a sub-organisation or an email address.
* **Copy all addresses** copies all sub-organisation addresses. The copy button in a row copies one address.
* DocBits makes each sub-organisation address from the sub-organisation id and the same inbound domain as the main address. No manual registration is necessary.
* Email sent to a sub-organisation address is imported into that sub-organisation from any sender. DocBits does not use the sender list for this email.
* Routing uses the address that the email was delivered to (the envelope recipient), not the visible **To** or **Cc** header.

### Other settings

* **Reply to this email if import can not be done** — sends an automatic reply to the sender when the import fails.
* **Notify sender when import fails** — notifies the sender if their email could not be imported.
* **Logs** — open the inbound email processing log. The **Routing method** column shows **Recipient address**, **Sender address** or **Main organization**. A dash shows when DocBits has no value for the row. Click **Save** to apply your changes.

## Supported document attachments

Both email import methods accept these document attachments:

| Format | File extensions | Typical use |
| --- | --- | --- |
| PDF | `.pdf` | Invoices and other PDF documents |
| TIFF | `.tif`, `.tiff` | Scanned documents |
| XML | `.xml` | Structured electronic documents |
| EDI / purchase order data | `.edi`, `.purchaseorder` | Electronic data interchange and purchase orders |

If a forwarding service labels a PDF, TIFF, or XML file as a generic attachment, DocBits can identify it from the file content or a known file extension. Forwarded `.eml` messages can also contain supported documents; DocBits extracts those inner attachments before import.

Images such as PNG, JPG, GIF, and BMP are not imported as documents. Inline signature images and logos in forwarded email are skipped. Office files such as Word, Excel, and PowerPoint are not supported by these email import methods.

For forwarded emails, check **Logs** under **Inbound Emails** if a document is missing. When **Notify sender when import fails** is enabled, the sender receives an explanation and a link to this page. For a connected mailbox, use the [IMAP](imap.md) or [OAuth (Office 365)](oauth-office365.md) setup guide.
