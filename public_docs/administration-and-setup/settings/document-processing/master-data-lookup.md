---
description: Browse, search, import and maintain the master data DocBits uses to validate documents, and control how long closed purchase orders are kept.
---

# Lookup Master Data

**Lookup Master Data** is the place where you see and maintain the reference data DocBits compares extracted document values with: suppliers, purchase orders, goods receipts and your own lists. Accurate master data is what makes PO matching, supplier validation and field auto-completion reliable. Open it from **Settings → Document Processing → Lookup Master Data** (sidebar group **Document Processing**). The page is available to administrators only.

<figure><img src="../../../.gitbook/assets/master-data-overview-20261207.png" alt="Lookup Master Data page with the groups BOD Input data, ERP API Data, Imported and DocBits Master Data on the left and the Supplier table with search, Actions and pagination on the right"><figcaption><p>The <strong>Lookup Master Data</strong> page: the four data groups on the left (<strong>BOD Input data</strong> expanded) and the selected table on the right.</p></figcaption></figure>

Related pages in the same menu: [List Of Values](list-of-values.md) and [Rule Manager](rule-manager/README.md).

## Data sources

The left panel groups your master data into four categories. Each group contains one table per master-data type.

| Source | What it contains | What you can do |
|--------|------------------|-----------------|
| **BOD Input data** | Data received from your ERP as BOD messages: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery and Receive Delivery Lines. | Browse and search. The content is filled by the BOD import, see [Import Master Data](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **ERP API Data** | Data from your own API endpoints ([Custom Master Data](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | The gear icon appears only when the **Custom Master Data** module is active (**Settings → Document Processing → Module → Document Integration**). It opens the **Custom Master Data** dialog with **Create Template** and **Create Endpoint**. |
| **Imported** | Tables you upload yourself as CSV files. | Click **+** to open the **Upload CSV** dialog (see below). |
| **DocBits Master Data** | Master data maintained inside DocBits, for example Supplier_item_number_mapping_2 and Customer_item_alias. | Browse and search. |

## Data table

Selecting a table opens it on the right. Tabs can be closed and rearranged by drag and drop.

* **Search by column** and **Search String** — pick a column (the list contains every column of the table) and enter the text to look for. Use this to find the exact column names of a table.
* **Column headers** — sort with the arrows; the column menu offers further options.
* **Pagination** — first, previous, next and last page controls.
* **Actions** — menu with four entries:
  * **Download as CSV** — exports the table.
  * **Update alias** — choose a table (**Select Table**) and enter an **Alias**, a display name for it, so that users recognise the table.
  * **Hide Empty Columns** — hides columns that contain no values, which makes wide tables easier to read.
  * **Update custom column label** — gives the generic columns (for example Custom Field 1 / `custom_field_1`) a meaningful heading. This changes only the label shown, not the data.

<figure><img src="../../../.gitbook/assets/master-data-actions-menu-20261207.png" alt="Actions menu of a master data table with Download as CSV, Update alias, Hide Empty Columns and Update custom column label"><figcaption><p>The <strong>Actions</strong> menu of a table.</p></figcaption></figure>

## Upload a CSV file

Use **+** next to **Imported** to load your own table.

<figure><img src="../../../.gitbook/assets/master-data-upload-csv-20261207.png" alt="Upload CSV dialog with Data Type, File, Delimiter, On Conflict, Replace All and Auto Generate Id"><figcaption><p>The <strong>Upload CSV</strong> dialog with its defaults: delimiter <code>;</code> and <strong>On Conflict</strong> REPLACE.</p></figcaption></figure>

| Field | Meaning | Default |
|-------|---------|---------|
| **Data Type** | The table the data is loaded into. | – |
| **File** | The CSV file to upload. | – |
| **Delimiter** | Character that separates the columns in the file (`;` or `,`). Choose the one your file uses, otherwise the columns are not split correctly. | `;` |
| **On Conflict** | What happens when a row with the same ID already exists. **REPLACE** overwrites the existing row; **IGNORE** keeps the existing row and only adds new ones. | REPLACE |
| **Replace All** | Deletes the existing data of the table before the upload, so that the table afterwards contains exactly the file content. Use it for full refreshes only; the old data cannot be restored. | Off |
| **Auto Generate Id** | Lets DocBits create the row IDs instead of reading them from the file. | Off |

## Settings

Click **Settings** (gear icon) at the bottom-left of the data-sources panel. There is no Save button: every change is saved immediately.

<figure><img src="../../../.gitbook/assets/master-data-settings-20261207.png" alt="Settings tab with the Supplier BOD switch and the Purchase Order Deletion Assistant with the open Delete Purchase Order After list"><figcaption><p>The <strong>Settings</strong> tab with the <strong>Delete Purchase Order After</strong> list open. Nothing was selected.</p></figcaption></figure>

### Supplier BOD

**Allow Multiple Supplier Accounts Sync** — controls what happens when a supplier BOD contains several `<FinancialParty>` elements (typically because the supplier has several IBANs or bank accounts).

* **Enabled**: all `<FinancialParty>` entries are saved, so several financial attributes can be stored for the supplier.
* **Disabled** (default): only the last `<FinancialParty>` element is saved; earlier ones (for example additional IBANs) are ignored.

The setting applies to BODs imported after the change. Enable it only if you validate against several bank accounts per supplier.

### Purchase Order Deletion Assistant

**Delete Purchase Order After** — keeps your purchase-order data small by removing old, closed purchase orders automatically.

* **Options**: 3 months, 6 months, 1, 2, 3, 4 or 5 years (shown as 90D and 180D for the first two in some versions).
* **Default**: 6 months. This also applies to organizations that never changed the setting.
* **What is deleted**: purchase orders (and their lines) with the status *closed*, once the last change to the order is older than the selected period. Open orders are never deleted.
* **When**: the check runs automatically every 12 hours.
* **Effect**: the deletion is permanent; deleted orders cannot be restored and are no longer available for PO matching.

{% hint style="warning" %}
Choose a period that is longer than the time in which invoices for an order can still arrive. If an invoice arrives after its closed order was deleted, DocBits cannot match it to the order.
{% endhint %}

## Video tutorials

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/en.mp4" %}
Master data sources, lists of values and master data settings in DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
Lookup Master Data video tutorial
{% endembed %}
