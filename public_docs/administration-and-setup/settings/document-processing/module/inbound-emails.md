# Inbound Emails

## From incoming email to a document ready for review

<figure><picture><source srcset="../../../../.gitbook/assets/intro-process-01-email-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../.gitbook/assets/intro-process-01-email-en-light-20261029.png" alt="From incoming email to a document ready for review"></picture><figcaption><p>From incoming email to a document ready for review</p></figcaption></figure>

The illustration shows two ways in: a connected mailbox and forwarding to a DocBits import address. Supported document attachments are imported. Check sender restrictions, organization and routing, then verify the actual import. Sending an email does not prove that its documents were imported successfully.


### Overview

DocBits can pick up documents straight from email — no manual upload needed. There are **two ways** to bring email documents in, both managed under **Settings → Document Processing → Import**:

| Method | How it works | Best for |
|--------|--------------|----------|
| **Email Import account** | DocBits connects to a mailbox you own (**IMAP**, **OAuth Office365**, or **OAuth Office365 – Tenant**) and imports the documents it finds. | A dedicated mailbox that already receives your documents (e.g. `invoices@yourcompany.com`). |
| **Forward Emails (Inbound Emails)** | DocBits gives you a unique address; anyone you authorise can **forward** documents to it. | Ad‑hoc forwarding from many senders without sharing mailbox credentials. |

You can use either method on its own or both together.

### Method 1 — Connect a mailbox (Email Import)

Go to **Settings → Document Processing → Import** and open the **Email Import** section. Click **New** to add a mailbox connection.

<figure><img src="../../../../.gitbook/assets/inbound_emails_email_import_entry.png" alt="Email Import section with the New button"><figcaption><p>In the Email Import section, click <strong>New</strong> to connect a mailbox.</p></figcaption></figure>

The setup wizard opens. The first field, **Protocol**, decides how DocBits connects — choose **IMAP**, **OAuth Office365**, or **OAuth Office365 – Tenant**.

<figure><img src="../../../../.gitbook/assets/s150-inbound_emails_protocol_select.png" alt="Protocol selection in the English inbound-email wizard."><figcaption><p>Protocol selection in the English inbound-email wizard.</p></figcaption></figure>

#### IMAP

For a standard mailbox, choose **IMAP** and fill in the server details and account credentials:

* **Server name** and **Port** (default `993`) of your mail server.
* **Encryption** — `SSL`, `TLS` or `None`.
* **Username**, **E‑Mail** and **Password** of the mailbox.

<figure><img src="../../../../.gitbook/assets/inbound_emails_imap.png" alt="IMAP connection form with server, port, encryption and credentials"><figcaption><p>The IMAP form: mail server connection plus the mailbox credentials.</p></figcaption></figure>

#### OAuth Office365

For a single Microsoft 365 user mailbox, choose **OAuth Office365**. Instead of a password, you authorise DocBits through Microsoft: pick the **Document Routing** target, then click **Authenticate** and complete the Microsoft sign‑in.

<figure><img src="../../../../.gitbook/assets/inbound_emails_o365.png" alt="OAuth Office365 form with Document Routing and an Authenticate button"><figcaption><p>OAuth Office365 connects through Microsoft sign‑in — no password is stored in DocBits.</p></figcaption></figure>

#### OAuth Office365 – Tenant

To connect at the tenant (organisation) level via an Azure app registration, choose **OAuth Office365 – Tenant** and enter the Azure credentials: **Tenant ID**, **Client App ID** and **Client App Value** (client secret). Use **Test connection** to verify, then **Save**.

<figure><img src="../../../../.gitbook/assets/inbound_emails_o365_tenant.png" alt="Azure Tenant Configuration with Tenant ID, Client App ID and Client App Value"><figcaption><p>OAuth Office365 – Tenant uses an Azure app registration (Tenant ID, Client App ID, client secret).</p></figcaption></figure>

{% hint style="info" %}
**Document Routing** decides where the imported documents go — **DocBits** (the standard dashboard) or **AI Workforce**. After connecting, the wizard’s next steps let you choose which mailbox **folder** to import from, an optional **shared mailbox**, and whether to **move** processed emails to another folder.
{% endhint %}

### Method 2 — Forward emails to DocBits (Inbound Emails)

This method needs the **Inbound Emails** switch to be turned on first. Go to **Settings → Document Processing → Module → Document Integration**, open the **Document Type** card, find **Inbound Emails** and enable the toggle. The switch saves immediately.

<figure><img src="../../../../.gitbook/assets/modules-inbound-emails-row-20261207.png" alt="The Inbound Emails switch in the Document Type card of Settings → Module → Document Integration, switched on."><figcaption><p>Enable <strong>Inbound Emails</strong> under Settings → Document Processing → Module → Document Integration.</p></figcaption></figure>

Once enabled, an **Inbound Emails** section appears under **Settings → Document Processing → Import**. It gives you everything needed to receive forwarded documents.

<figure><img src="../../../../.gitbook/assets/inbound_emails_forward.png" alt="Inbound Emails section with the import address and the sender list"><figcaption><p>The Inbound Emails section. The address and sender values are examples.</p></figcaption></figure>

**Main address**: one read-only card shows the inbound address of the organization and environment. Use the copy button to copy the address. The card also shows the time of the last email.

Mail sent to the main address follows the selected routing mode. The default mode is **Accept all senders**. This mode is the behavior before this change.

#### Routing to Sub-Orgs based on Sender address

The **E-mails sent to the main address** control has two modes:

* **Accept all senders**: DocBits imports mail sent to the main address into the main organization.
* **Route by sender**: DocBits sends mail from a listed sender to the sub-organization that lists it. DocBits rejects mail from all other senders.

Use the sender cell of a row in the sub-organization table to add a sender to that sub-organization. A sender address can belong to only one sub-organization. If you add a sender that is already assigned to another sub-organization, DocBits does not save the change and shows this message: **Sender address is already assigned to another sub-organization.**

When you select **Accept all senders**, DocBits keeps the sender mappings. The sender cell is inactive and shows **Sender routing off**. The mappings become active again when you select **Route by sender**.

#### Routing to Sub-Orgs based on Recipient address

The sub-organization table lists all sub-organizations. Each row shows:

* the sub-organization.
* the inbound address of the sub-organization.
* the senders routed to it from the main address.
* the time of the last email. A row with no mail shows **No e-mails yet**.

Use the search field to find a sub-organization or an email address. **Copy all addresses** copies the addresses of all sub-organizations. The copy button in a row copies one address.

DocBits makes the sub-organization address from the sub-organization id and the inbound domain of the main address. You do not register the address manually.

Mail sent to a sub-organization address is imported into that sub-organization from any sender. DocBits does not use the sender list for this mail.

Routing uses the address that the email was delivered to. It does not use the visible **To** or **Cc** header.

#### Other settings

* **Reply to this email if import can not be done** — when enabled, enter an address that receives a notification whenever an import attempt fails, so problems don’t go unnoticed.

Click **Save** to apply your changes.

#### Import Log

The Import Log has a **Routing method** column. It shows how DocBits routed the mail:

* **Recipient address**: DocBits used the recipient address to select a sub-organization.
* **Sender address**: DocBits used a sender mapping to select a sub-organization.
* **Main organization**: DocBits imported the mail into the main organization without a sub-organization.
* **–**: DocBits has no value for the row, for example for rows that are older than the column.

The column also shows the method on failed and rejected rows. Use it to find out why a mail arrived in a sub-organization.

{% hint style="info" %}
**Which attachments are imported?** DocBits imports the supported document attachments — see [Import → Email Import](../import/README.md#email-import) for the full list of file types — and unpacks forwarded `.eml` messages and Outlook `winmail.dat` (TNEF) attachments to import the documents inside. Detection is also based on the **actual file content**, so attachments that a forwarding mail server re‑labels with a generic type (`application/octet-stream`) are still imported correctly. Inline images (signature logos / embedded graphics) are ignored.
{% endhint %}

### When to use which

* **Use an Email Import account** when documents already land in a dedicated mailbox and you want DocBits to fetch them on its own — IMAP for generic mail servers, OAuth Office365 for Microsoft 365.
* **Use Forward Emails** when people should forward documents on demand, or when you don’t want to share mailbox credentials with DocBits.
* **Combine both** if some documents arrive in a fixed mailbox while others are forwarded ad‑hoc.

{% hint style="info" %}
The routing mode for the main address (Method 2) and the **Document Routing** target (Method 1) are the two most common ways to keep an inbound pipeline clean — only the documents you expect, sent where you want them.

With **Accept all senders**, the main address accepts documents from any sender who knows it. Select **Route by sender** if the main address could be shared outside your organization. A sub-organization address always accepts documents from any sender who knows it. Also enable the failure reply so that failed imports are noticed.
{% endhint %}
