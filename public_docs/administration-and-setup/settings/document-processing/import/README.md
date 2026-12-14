# Import

## Overview

Use **Import** to set up how documents reach DocBits automatically, without manual upload: from an FTP/SFTP server, from a connected mailbox, or by email to the incoming DocBits address. You need an administrator account to create a connection. Check the current organization and environment before entering connection details.

| If your documents... | Use |
| --- | --- |
| are placed as files on an FTP, FTPS or SFTP server | [FTP Import](#ftp-import) |
| arrive in a mailbox you own (IMAP or Microsoft 365) | [Email Import](#email-import) |
| can simply be sent to a DocBits address | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-overview-20261207.png" alt="Import settings page with the View import flow button, the FTP Import card and the Email Import card, each with New and an import log button"><figcaption><p>The Import page: the <strong>FTP Import</strong> and <strong>Email Import</strong> cards, each with <strong>New</strong> and a log button, and <strong>View import flow</strong> at the top right. Server and mailbox names are replaced by example values.</p></figcaption></figure>

## How to Access

1. Navigate to **Settings** → **Document Processing** → **Import**.
2. Expand the required section. **FTP Import** and **Email Import** each have their own **New** button. The **Inbound Emails** section is only shown when the Inbound Emails option is enabled for your organization (see [Inbound Emails](#inbound-emails)).

## View import flow

The **View import flow** button at the top right opens **Settings** → **System & Administration** → **Infrastructure** on the **Import channels** tab. It gives a read-only overview of your configured FTP folders and email inboxes, including whether each is active. The **Edit** button there brings you back to this page. See [Infrastructure](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/import-ftp-list-20261207.png" alt="FTP Import card with the New and Import Log buttons and the columns Type, Server URL, Username, Port, Sub-Organizations, Primary Directory and Actions"><figcaption><p>The <strong>FTP Import</strong> card: <strong>New</strong> starts the wizard, the log button next to it opens the import log. Server and user are example values.</p></figcaption></figure>

### Requirements

* An FTP, FTPS, or SFTP server reachable by the import service.
* The server address, protocol, port, username, and password supplied by your administrator.
* An import directory and, if archiving is required, an approved archive directory.

### Add new connection

Click **New** in **FTP Import**. The connection is created in a three-step wizard (**Server Configuration**, **Options**, **Config**). Use **Next** and **Back** to move between steps; **Save** is only available in the last step. Required fields are marked with an asterisk. **Cancel** or the close icon leaves the wizard without saving.

**Step 1: Server Configuration**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-server-20261207.png" alt="Step 1 Server Configuration of the FTP wizard with Type SFTP, Port 22, Server name, Username and Password and the Connection Tip"><figcaption><p>Step 1: <strong>Server Configuration</strong>. Example values; the wizard has not been saved.</p></figcaption></figure>

* **Type**: the transfer protocol (**FTP**, **FTPS** or **SFTP**). Default: **SFTP**. Choose the protocol your server provider requires. Plain FTP sends data unencrypted, so use SFTP or FTPS whenever the server supports it.
* **Port**: default **22** (the standard SFTP port). Change it when your server uses another port, for example the usual FTP port 21 or FTPS port 990. The wizard shows a **Connection Tip** with this guidance.
* **Server name**: host name or address of the server.
* **Username** and **Password**: the login of the technical account on the server. Use a dedicated account that can only see the import folder.
* **Ignore certificate** (only for **FTP** and **FTPS**): skips the check of the server's security certificate. Default: off. Turn it on only for a server with a self-signed certificate that you trust; it removes protection against a spoofed server.

**Step 2: Options**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-options-20261207.png" alt="Step 2 Options of the FTP wizard with Primary Directory, Import Directory, Include Subfolder Files, Archive after Import, Delete after Import, Document Type, file name patterns and connection retry"><figcaption><p>Step 2: <strong>Options</strong> with the import directories, the two exclusive <strong>After Import</strong> switches and the retry settings.</p></figcaption></figure>

* **Primary Directory**: the base directory on the server.
* **Import Directory**: the folder that DocBits reads. The list of folders is loaded from the server, so it is only available once the connection has been saved. Save the connection, then open **Edit** to select the folder.
* **Include Subfolder Files**: also reads files in subfolders. Default: off.
* **After Import** decides what happens to a file once it was imported. The two options exclude each other:
  * **Archive after Import** moves the file to an **Archive directory** that you select. Recommended, because you can always check the original. With **Include Subfolder Files** on, the archive directory must not be inside the import folder; otherwise the wizard shows an error.
  * **Delete after Import** removes the file from the server and shows a warning. Use it only when the source system keeps its own copy, because the file cannot be recovered from the server afterwards.
  * If neither is on, files stay where they are.
* **Document Type**: the document type assigned to imported files.
* **File name matching patterns**: limits which file names are imported. Leave it empty to consider all files.
* **Retry interval (min)** and **Retry duration (hours)**: how often DocBits retries a failing connection and for how long. Defaults: **60** minutes and **48** hours. Allowed values: 5 to 1440 minutes and 1 to 168 hours. When the retry duration has passed without success, DocBits deactivates the connection automatically and shows a notice with the last connection error when you open it again.
* **Notification emails (comma-separated)**: addresses that are notified about connection problems, for example the automatic deactivation. Invalid addresses are rejected on save.

**Step 3: Config**

<figure><img src="../../../../.gitbook/assets/import-ftp-wizard-config-20261207.png" alt="Step 3 Config of the FTP wizard with Sub-Organizations, the hidden API key with eye icon and Copy, Back and Save"><figcaption><p>Step 3: <strong>Config</strong> with the sub-organization and the existing API key (hidden).</p></figcaption></figure>

* **Sub-Organizations**: assigns imported documents to a sub-organization.
* **API Key**: the existing app-subscription key of your organization. The eye icon shows or hides it; **Copy** copies it to the clipboard. These controls do not create a new key. Keep it confidential; do not include it in screenshots or support messages.
* For an already saved connection, step 3 also offers **Test connection** (checks the login now) and **Import** (starts an import immediately; use it deliberately).

Click **Save** to create the connection. In the saved row's **Actions** menu, choose **Activate** when imports are authorized to run.

### FTP Import Log

The log button next to **New** in **FTP Import** opens the **Import Log** for all FTP connections. It lists each file with its status (**Completed**, **Failed** or in progress), the step it reached, file name, source and destination path, the connection (configuration) it belongs to, the time it was created and the error, if any. Use the status filter and the search field to narrow the list. Check the error column before retrying an import.

<figure><img src="../../../../.gitbook/assets/import-ftp-log-20261207.png" alt="Import Log dialog of FTP Import with the filters All, Completed and Failed and the columns Status, Step, Document Name, Source Path, Destination Path, Configuration, Created and Error"><figcaption><p>The FTP <strong>Import Log</strong> with the filters <strong>All</strong>, <strong>Completed</strong> and <strong>Failed</strong>. Folder names are replaced by example paths.</p></figcaption></figure>

### Actions for FTP

The saved connection's **Actions** menu provides:

* **Test connection**: contact the configured server to check the connection.
* **Connection Logs**: inspect connection attempts and errors.
* **Import Log**: show the imported files of this connection.
* **Activate/Deactivate**: enable or stop automatic processing for this connection.
* **Edit**: change its configuration.
* **Delete**: remove the connection.

Testing, activation, editing, and deletion affect a real connection. Verify the selected row and organization before using them.

## Email Import

A connected mailbox is separate from the incoming DocBits email address described under [Inbound Emails](#inbound-emails). Choose the method that fits your process.

The list shows, per connection, the username, email address, shared email address, protocol, encryption, sub-organizations, folder, document routing, who last changed it (**Updated By**) and when (**Last Modified On**). The intro text links to more information on the DocBits website.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207.png" alt="Email Import card with New, the import log button and the columns from Username to Last Modified On"><figcaption><p>The <strong>Email Import</strong> card with <strong>New</strong>, the log button and the connection list including <strong>Updated By</strong> and <strong>Last Modified On</strong>. Mailbox names, addresses and user names are replaced by example values.</p></figcaption></figure>

{% hint style="warning" %}
**Note**: Only documents with the following file types will be imported.
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**How attachments are recognised**

In addition to the file extensions listed above, DocBits also identifies a document by its **actual file content** (file signature), not only by the content type declared by the sending mail system. This matters for **forwarded** mails: intermediate mail servers/gateways frequently re-label an attachment with a generic type (`application/octet-stream`) instead of, for example, `application/pdf` or `application/xml`. DocBits still recognises and imports such attachments correctly.

* **Forwarded `.eml`** messages and Outlook **`winmail.dat`** (TNEF) attachments are unpacked and the documents inside them are imported.
* **XML encoding:** When an XML invoice is re-labelled with a generic type (`application/octet-stream`), DocBits recognises it by its `<?xml` declaration, tolerating a leading **UTF-8** or **UTF-16** (LE/BE) byte-order mark (BOM) — currently only these BOM encodings are auto-detected from content. An attachment that keeps a `.xml` filename is imported regardless of its encoding.
* **Ignored:** inline images that ride along in a mail (signature logos / embedded graphics — PNG, JPG, GIF, BMP) are skipped silently and are **not** counted as failed imports.

If an attachment cannot be imported and the option **“Reply to this email if import can not be done”** is enabled for the inbound address, the configured reply address is notified.
{% endhint %}

### Add new IMAP connection

1. Click **New** in **Email Import** and select **IMAP** under **Protocol**.
2. In **Email Server Setup**, enter the server name, port, encryption (**SSL** or **TLS**), username, email address, and password. Use the values required by your mail provider; port 993 is the usual IMAP-over-SSL port but must match your provider.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="IMAP Email Server Setup with protocol, server, port, encryption, account credentials and Next"><figcaption><p>Complete the required server and account fields before Next. The password area is obscured; no mailbox credentials have been submitted in this example.</p></figcaption></figure>

The copy icon beside **Password** copies the entered password to the clipboard. **Cancel** or the close icon leaves this new connection wizard without saving it.

3. Click **Next** to open **Options**. Choose whether to **Merge attached documents** or **Block duplicate filename import**. **Email Notification** enables a confirmation email after import; enable it only when that behavior is intended.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="IMAP Options step showing merge attachments, duplicate filename filtering, email notification, Back and Next"><figcaption><p>Options separates import behavior from email notification. Both checkboxes and the notification switch are off in this unsaved example.</p></figcaption></figure>

4. Click **Next** to open **Config**. Select the required **Sub-Organizations**, review the existing **API Key**, set the recipient for import errors, and check **Document Routing**. Expand **Advanced Settings** only when the process needs additional options.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="IMAP Config step with organization, obscured API key, error notifications, document routing, Advanced Settings and Save"><figcaption><p>Config brings together organization assignment, the existing key, error notifications and routing. The key is obscured and Save has not been used.</p></figcaption></figure>

In **Config**, the eye icon shows or hides the existing **API Key**, and **Copy** copies it to the clipboard. Neither control generates a new key.

5. Click **Save** when the configuration is ready. Then use **Activate** in the saved connection's **Actions** menu to start automatic processing.

For a saved IMAP connection, **Edit** provides folder and post-import handling options. Select the source folder and the destination folder for moved emails only after the connection has been created and the available folders can be loaded.

### Actions for IMAP

The saved connection's **Actions** menu provides **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit**, and **Delete**. Connection testing contacts the configured mailbox; activation enables processing. Review logs before retrying a failed import.

### Add new OAuth Office365 connection

1. Click **New** in **Email Import** and select **OAuth Office365** under **Protocol**. For an administrator-managed tenant application, select **OAuth Office365 - Tenant** and follow [O365 Tenant](o365-tenant.md).
2. Review **Document Routing** before authentication.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="OAuth Office365 setup showing Document Routing and the Authenticate button before Microsoft authentication"><figcaption><p>Select the route before Authenticate. This view is before sign-in; no Microsoft authentication has been started.</p></figcaption></figure>

3. Click **Authenticate** when the mailbox connection is authorized. Complete the Microsoft device-code sign-in using the code shown by DocBits, then return and select **Finish Authentication**.
4. After authentication, review the organization, folder, shared-mailbox, move-folder, and error-notification options offered for the connection. Use **Next** to continue to **Config** when it becomes available, then save the intended settings.
5. Activate the saved connection when automatic imports should run. **Import**, where offered for a saved connection, starts an actual import; use it deliberately.

### Actions for OAuth Office365

The saved connection's **Actions** menu provides **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit**, and **Delete**. Deactivation stops automatic processing; deletion removes the configuration.

### Import Log

Use the log icon at the top right of **Email Import** to review imports across the configured mailbox connections. Use a saved row's **Import Log** action for that connection. Inspect the subject, sender, status, and available error details before deciding whether to retry.

## Inbound Emails

Inbound Emails is the simplest way to receive documents: every organization has its own DocBits receiving address, and senders can send documents to it. No mailbox login is needed. This is separate from the mailbox connections above.

The **Inbound Emails** section is only shown when the Inbound Emails option is switched on for your organization. An administrator can enable it in the organization's module settings (**Document Integration**); if you do not see the section, ask your administrator or DocBits support.

<figure><img src="../../../../.gitbook/assets/import-inbound-emails-20261207.png" alt="Inbound Emails card with the receiving address and the sender list"><figcaption><p>The <strong>Inbound Emails</strong> card. The address and sender values are examples; nothing was saved.</p></figcaption></figure>

**Main address**: one read-only card shows the inbound address of the current organization and environment, a copy button and the time of the last email. Mail sent to the main address follows the selected routing mode. Use exactly the address shown here.

### Routing to Sub-Orgs based on Sender address

Email sent to the main address follows one of two modes:

* **Accept all senders** (default): DocBits imports the email into the main organization. This is the behavior before this change.
* **Route by sender**: DocBits sends email from a listed sender to the sub-organization that lists it, and rejects email from all other senders.

The sender list is in the sub-organization table. A sender address can be assigned to only one sub-organization. If the sender is already assigned to another sub-organization, DocBits does not save the configuration and shows **Sender address is already assigned to another sub-organization.**

When **Accept all senders** is selected, DocBits keeps the sender mappings. The sender cell is inactive and shows **Sender routing off**. The mappings are active again when **Route by sender** is selected.

### Routing to Sub-Orgs based on Recipient address

The table lists all sub-organizations of the organization. Each row shows the sub-organization, its inbound address, the senders routed to it from the main address and the time of the last email. A row without email shows **No e-mails yet**.

* Use the search field to find a sub-organization or an email address.
* **Copy all addresses** copies the address of every sub-organization. The copy button in a row copies one address.
* DocBits makes the sub-organization address from the sub-organization id and the same inbound domain as the main address. No manual registration is necessary.
* Email sent to a sub-organization address is imported into that sub-organization from any sender. DocBits does not consult the sender list for this email.
* Routing uses the address that the email was delivered to (the envelope recipient), not the visible **To** or **Cc** header.
* When the inbound import switch of the organization is off, DocBits does not import email sent to a sub-organization address.

### Other settings

* **Receiver**: switch on to enter a receiver address for this organization. The address field must not be empty when the switch is on.
* **Notify sender** and **Notify sender on receipt**: switches for automatic messages to the sender (the second one on receipt of the mail). Both are off by default in a new setup; turn them on only when senders should receive automatic mails.
* **Notify error recipients**: when switched on, enter the addresses that are informed about failed imports.
* **Save** stores the configuration. Adding a row or changing a switch alone does not save it. **Logs** opens the inbound email log.

### Inbound email log

In the log, **Errors** shows only failed messages, **Inbound** and **Outbound** select the message direction, and the search field narrows the list. Expand a row with its chevron to see each attachment with its status, the created document and the reason for a failure. The copy icon beside the trace ID copies that ID for troubleshooting. **Original email**, when available for an inbound row, downloads the selected original message as an `.eml` file; it does not retry the import.

The **Routing method** column shows how DocBits routed the email. It shows **Recipient address** when the sub-organization came from the recipient address, **Sender address** when the sub-organization came from a sender mapping, or **Main organization** when DocBits imported the email into the main organization. The column also shows the method on failed and rejected rows. A dash shows when DocBits has no value for the row, for example for rows that are older than the column.

<figure><img src="../../../../.gitbook/assets/import-inbound-log-errors-20261207.png" alt="Inbound email Import Log filtered with Errors, showing failed rows with their reason and failed file names"><figcaption><p>The inbound <strong>Import Log</strong> with the <strong>Errors</strong> filter: each failed row shows the reason and the failed file names.</p></figcaption></figure>

## Video tutorial: Email Inbox and Error Troubleshooting

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/en.mp4" %}
Email Inbox and Error Troubleshooting
{% endembed %}

[Watch with subtitles and chapter navigation](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/en.html)

The video shows the incoming DocBits address (separate from a connected mailbox). Key points:

* Check the displayed receiving address. It belongs to exactly this organization and environment; use the address shown there.
* Restrict the inbox to approved senders, save, and reopen the setting to confirm the sender list was kept.
* In the log, check subject, sender and attachment, then open the created document and compare file name, invoice number, supplier and amount. A successful import says nothing about approval or an ERP booking.
* For a rejected message, search the inbound log with the error filter. The details name the cause (for example an unapproved sender). Check the sender list and, for technical errors, pass the trace ID and the error message on to support instead of triggering the import repeatedly.

**Which emails are imported?** · [Connections and access](../../../../practice/50-cases.md#set-4) · Where do I check the FTP folder? [Customer · invoices are missing](../../../../practice/50-cases.md#chat-1)
