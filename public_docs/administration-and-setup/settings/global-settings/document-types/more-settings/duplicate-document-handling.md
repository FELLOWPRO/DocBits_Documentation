# Duplicate Detection

## Detect duplicates and make an informed decision

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-02-dubletten-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-02-dubletten-en-light-20261029.png" alt="Detect duplicates and make an informed decision"></picture><figcaption><p>Detect duplicates and make an informed decision</p></figcaption></figure>

Duplicate Detection protects you from paying or booking the same document twice, for example when a supplier sends an invoice by e-mail and again by post. DocBits compares the fields you choose against other documents of the same document type within a time window and flags matches. A flagged document is not archived or blocked automatically: a user compares the documents and decides. Blocking the export of duplicates is a separate switch.

## Open the settings

1. Open **Settings → Document Processing → Document Types**.
2. On the card of the document type you want to configure, select the **gear icon** to open **More Settings**.
3. Expand **Duplicate Detection**.

<figure><img src="../../../../../.gitbook/assets/dbdc156-duplicate-settings-off-en.png" alt="Invoice More Settings with the Duplicate Detection section open and the detection options switched off"><figcaption><p>The Invoice settings show four separate switches. The field and interval selectors appear when detection is enabled.</p></figcaption></figure>

## Choose what counts as a duplicate

1. Turn on **Duplicate Document Detection**. The **Duplicate Detection Fields** and **Duplicate Detection Interval** selectors appear.
2. Select the fields that must match. For an invoice, you might choose **Supplier ID** and **Invoice number**. Choose fields that identify the same document in your own process. Too few fields (for example only **Supplier ID**) flag many genuine documents as duplicates; too many fields (for example including the date) let real duplicates pass when one value is read differently.
3. Choose an interval: **1 Month**, **3 Months (Recommended)**, **6 Months**, or **1 Year**. A longer interval checks a wider date range and may take longer to load.

DocBits saves each change immediately. For invoices, the field and interval menus stay visible while either Duplicate Document Detection or Duplicate Invoice Detection is on. To hide the menus, turn both options off.

<figure><img src="../../../../../.gitbook/assets/s150-duplicatedocument_3.png" alt="English duplicate-document detection settings."><figcaption><p>English duplicate-document detection settings.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/s150-duplicatedocument_4.png" alt="Fields available for duplicate-document detection."><figcaption><p>Fields available for duplicate-document detection.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc156-duplicate-interval-options-en.png" alt="Duplicate Detection Interval menu with one month, three months, six months, and one year"><figcaption><p>Three months is marked as the recommended interval in the menu.</p></figcaption></figure>

## Additional switches for invoices

For **Invoice**, the section also offers three separate switches, each marked **Recommended**. They are not shown for other document types. Enable only the behavior your invoice process needs.

| Switch | What happens | When to use it |
| --- | --- | --- |
| **Duplicate Invoice Detection** | For invoices that are still in progress (ready for validation, waiting for approval or waiting for export), related invoices of the same supplier are looked up and made available for comparison. | When users should see earlier invoices of the same supplier while they check a new one. |
| **Block Duplicate Document Export** | A document that is marked as a duplicate cannot be exported. Only the later document is blocked, not the earlier one. The export fails with the message that the document is marked as a duplicate and the organization settings do not allow exporting duplicates. | When a double posting in the ERP would be costly. Users then have to resolve the duplicate (for example archive it) before export, so a wrongly flagged document is held back until someone decides. |
| **Ignore Tax Free Line** (on by default) | Tax-free invoice lines are left out when the tax lines for the export are built. | When your ERP expects tax lines only for taxed amounts. Check a test export, because a missing tax line changes what is posted. |

## Review a flagged document

When DocBits finds a match, the document's row on the **Dashboard** shows a duplicate icon. Select the icon to compare the matching records in the side panel. The icon appears only when a match exists.

When you open a flagged document, the duplicate warning offers **View Duplicate**, **Proceed Anyway**, and, if the document has not already been archived, **Archive**. Review the matching records before choosing an action. See [the Dashboard guide](../../dashboard/README.md) for the document list.


When reviewing suspected duplicates, compare invoice number, supplier, date and amount. Use the duplicate warning and matching document details to decide what requires correction.
