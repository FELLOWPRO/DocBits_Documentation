# Supplier General Settings

<figure><img src="../../../.gitbook/assets/supplier_general_settings_dbdc838.png" alt="Supplier General Settings page with all six sections"><figcaption><p>Supplier General Settings page. From top to bottom: General (additional invitation fields, Status, Vendor ID Grouping), Upload Logo, Policy and Privacy Statement, and Supplier Registration Reference Documents.</p></figcaption></figure>

### Overview

The **Supplier General Settings** page configures how the supplier portal looks and behaves for your suppliers. Open it from **Settings → Supplier Settings → Supplier General Settings**. It is available to administrators. It contains six sections:

* **General** — three modules that shape the supplier onboarding workflow:
  * **Supplier Portal Additional Invitation Fields**: add extra fields to the supplier registration form.
  * **Status**: define the workflow statuses a supplier can pass through and who may approve each one.
  * **Vendor ID Grouping**: group several vendor IDs so they are treated as one supplier.
* **Upload Logo** — the company logo shown in the supplier portal and in invitation emails.
* **Policy and Privacy Statement** — your policy and privacy statement for the supplier portal, shown as a PDF.
* **Supplier Registration Reference Documents** — reference documents suppliers can view during registration.

The sections are only meaningful once the **Supplier Portal** module is enabled; see [Supplier Portal](../../setup/supplier-portal/README.md) for how to activate it.

### Supplier Portal Additional Invitation Fields

By default, suppliers register with the standard fields of the supplier layout. This section lets you additionally request fields from your supplier master data (for example **VAT ID**, **Website**, **IBAN**, or **Contact Person**) during registration.

1. Switch the **Supplier Portal Additional Invitation Fields** toggle on.
2. In the **Fields** drop-down that appears, select one or more fields. The list contains the fields defined for the supplier master data type; if it is empty, the supplier master data fields have not been set up in your organisation yet.
3. The selection is saved automatically. Invited suppliers now see the selected fields in the registration form.

### Status

The **Status** section defines the workflow a supplier registration moves through. The left panel lists all statuses in order; the right panel configures the status you select. For how activation, invitation, registration and approval states differ, see [Supplier Portal — Understand access and status](../../setup/supplier-portal/README.md#understand-access-and-status).

* **Reorder statuses**: drag a status by the handle on its left. The new order is saved automatically.
* **Select a status**: click a status in the list to load it into the **Configure Status** panel. Built-in statuses are locked: their name and approval settings cannot be changed, and they cannot be deleted.
* **Status Name**: type a name to create a new custom status (when none is selected), or rename the selected custom status.
* **Approval Status**: turn on **Mark this as a status that requires approval** if a supplier may only leave this status after an explicit approval. The status then carries an *Approval* badge in the list.
* **Who Can Approve**: once a status requires approval, choose which roles may approve it — **Admin User**, the **Referrer** (the user who invited the supplier), the **Assignee**, and any number of **User Groups**.
* **M3 Export Status**: for a status that requires approval, turn on **M3 Export Status** to make approving a supplier from that status create or update the supplier in Infor M3. Only one status can be the export status: turning it on for another status clears it from the previous one automatically. If no status is marked, approving a supplier does not export it to M3.
* **Badge Color**: pick a colour for the status. The supplier list, the supplier details and the supplier portal show the status with that colour.
* **Save Changes** stores the selected status; **Reset** clears the form.
* **Delete a custom status**: click the trash icon next to it and confirm. Built-in statuses cannot be deleted.

### Vendor ID Grouping

Use **Vendor ID Grouping** when the same supplier appears in your system under several vendor IDs (for example after a merger or across plants). All IDs in one group are treated as a single supplier in the supplier portal.

1. In the input field, enter the vendor IDs separated by commas (for example `1001, 1002`).
2. Click **Create new group**. Each group needs at least two IDs; otherwise a warning is shown and no group is created.
3. Each group appears as a row of ID chips labelled **GROUP 1**, **GROUP 2**, and so on. Changes are saved automatically.
4. **Edit a group**: click its row, adjust the comma-separated list, then click **Save** (or **Cancel** to discard).
5. **Delete a group**: click the trash icon at the end of the row.

### Upload Logo

The logo identifies your company in the supplier portal and in invitation e-mails, so suppliers recognize that the portal is yours.

1. In the **Upload Logo** section, select the file field and choose an image file from your computer.
2. A preview of the image is shown next to the field.
3. Select **Save** to apply the logo. If you select **Save** without choosing an image, DocBits asks you to upload an image first.

Use an image with a transparent or white background that is readable at a small size, and check the result in the supplier portal after saving. The page does not state a required image size or file size; if a logo is rejected or looks wrong, try a smaller file in a common image format such as PNG or JPEG.

### Policy and Privacy Statement

This section shows the policy and privacy statement that belongs to your supplier portal, so that suppliers can see how their data is handled. The document is displayed as a PDF preview. If no statement has been uploaded yet, the section says so.

1. In the **Policy and Privacy Statement** section, upload the document.
2. Check the preview that is displayed.

Have the document reviewed by your legal department before you upload it, and keep it up to date when your policies change.

### Supplier Registration Reference Documents

This section holds documents that support suppliers during registration — for example a VAT registration form or a trade license template. Uploaded documents are listed in a table with the columns **Name** and **File Type**.

* **Upload**: click **Upload**, then choose the file. It appears in the table once the upload finished.
* **Preview**: click the eye icon next to a document name to open the document in a preview window.
* **Copy link**: use the copy action in the **Actions** column to copy a link to the document to the clipboard, for example to add it to your own instructions.
* **Delete**: use the delete action in the **Actions** column and confirm the prompt.
