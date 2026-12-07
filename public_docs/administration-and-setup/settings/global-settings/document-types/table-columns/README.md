# Table columns

Table columns define which columns the line-item table of a document type has: what DocBits extracts into each column, what the user sees on the validation screen, and what is sent to the ERP on export.

**Where:** Settings → Document Processing → Document Types → card of the document type → **Tables** link (the page is titled *Table columns*). Only administrators can open it. This page configures the columns of the line-item table, not the columns of the dashboard.

<figure><img src="../../../../../.gitbook/assets/table-columns-use-ai-20261207.png" alt="The Table columns list of the Invoice document type with the Use AI dropdown of a column open, offering Default, Yes and No"><figcaption><p>The Table columns list. The Use AI dropdown of a column offers Default, Yes and No.</p></figcaption></figure>

## What you see

Each row is one column of one table. The list shows:

| Column | Meaning |
|---|---|
| **Column name** | Technical name, generated from the title (upper case, underscores). Used in scripts, export mappings and the API. Cannot be changed later. |
| **Title** | Label shown on the validation screen. Click the title to edit it in place, or use the translate icon in the *Actions* column (*Update translation key*). |
| **Column Type** | Amount, STRING, Date, Number or BOOLEAN. Determines validation and formatting. |
| **Table name** | The table the column belongs to, for example `INVOICE_TABLE`. |
| **Is Required** | The document cannot be approved while this column is empty in any row. |
| **Read Only** | Users see the value but cannot edit it. |
| **Hidden** | The column is neither shown nor exported. Used to switch off default columns you do not need. |
| **Use AI** | Three-state AI selection: Default inherits the document-type AI default, Yes explicitly requests the column, and No excludes it from the base schema. This is separate from Required, Read Only and Hidden. See [Use AI: Default, Yes or No](editing-and-deleting-columns.md#use-ai-default-yes-or-no). |
| **Actions** | Translate icon: open the *Update translation key* dialog. Info icon: where the shown label comes from (your translation, the default, the key). Three-dot menu: *Delete*, only for columns your organization created; default columns can only be hidden. |

Above the list, a **search field** filters the rows (it searches all cells). The columns of the list can be reordered by drag and drop; this order is stored only in your browser. Two buttons:

* **Create new table**: a second line-item table for the document type (for example a charges table next to the item table). The dialog asks for a *Table name*: it is stored in upper case, may contain letters, numbers, hyphen and underscore (no spaces) and must be unique.
* **Add new table column**: opens the dialog described in [Adding a new column](adding-a-new-column.md).

## Default columns and your own columns

Every document type ships with a set of default columns (for invoices: item number, description, quantity, unit price, total amount, tax, …). They belong to DocBits, not to your organization, so they cannot be deleted, hide them instead. Columns you add yourself belong to your organization and can be deleted.

{% hint style="info" %}
**Changes apply to new documents only.** A column you add, hide or delete appears on documents that are uploaded or restarted after the change. Documents already on the dashboard keep their table as it was extracted. Restart a document to pick up the new configuration.
{% endhint %}

## Related pages

* [Purpose and use](purpose-and-use.md): where table columns show up
* [Adding a new column](adding-a-new-column.md)
* [Editing and deleting columns](editing-and-deleting-columns.md)
* [Best practices](best-practices-2.md)
* [Troubleshooting](troubleshooting-1.md)
* [Structured Output for Tables](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md): how the AI uses the columns
* [Training Line Fields / Table Training](../../../../setup/document-training/training-line-fields-table-training/README.md): teach DocBits where a supplier's table is
* [AI Table](../../../../../end-user-and-partner-section/end-user-section/ai-table/README.md): what the user sees on the validation screen
