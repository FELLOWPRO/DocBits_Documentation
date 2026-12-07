# Adding a new Column

Add a column when a value has to be captured per line item that the default columns do not cover, such as a cost centre, a project number or an internal article number.

## Before you start

* Decide which **table** the column belongs to. Most document types have one table (for example `INVOICE_TABLE`). If the list is empty, click **Create new table** first; the dialog asks only for a table name.
* Decide the **type**: **Amount** for money, **Number** for quantities, **Date**, **BOOLEAN** for yes/no, **STRING** for everything else. The dropdown shows exactly these labels. The type cannot be changed after saving.
* Check whether a **default column** with the same meaning already exists but is hidden. Hidden columns are listed with the *Hidden* flag set, so unhide them instead of creating a duplicate.

## Steps

1. Open **Settings → Document Processing → Document Types**, then click the **Tables** link in the footer of the document type's card. The page is titled *Table columns* and is available to administrators only.
2. Click **Add new table column**.

<figure><img src="../../../../../.gitbook/assets/table-columns-add-dialog-20261207.png" alt="Add new table column dialog with Title, Is column required, Select column type and Select Table and the buttons Cancel and Proceed"><figcaption><p>Add new table column</p></figcaption></figure>

3. Fill in the dialog:

| Field | What to enter |
|---|---|
| **Title** | Label the user sees on the validation screen, for example `Cost Centre`. Use only letters and numbers (the dialog hint says *Only use Words and numbers*). Spaces become underscores; umlauts and hyphens are rejected. DocBits derives the technical *Column name* from it in upper case (`COST_CENTRE`). |
| **Is column required?** | Tick when the document must not be approved while the column is empty in any row. |
| **Select column type** | See the type list above. |
| **Select Table** | The table that gets the column. Preselected when the document type has one or two tables. |

4. Click **Proceed**. A confirmation dialog reminds you that the new column applies to **all future documents of every supplier**, not only to the document you have open.

<figure><img src="../../../../../.gitbook/assets/mef178-column-create-confirm.png" alt="Confirmation dialog: Create a new table column? Cancel and Create column buttons"><figcaption><p>Confirm before the column is created for every supplier.</p></figcaption></figure>

5. After creating the column, review its settings in the list. Read Only and Hidden are initially off. Use AI starts at Default; a custom column normally is not requested under that default. Choose Yes if structured AI extraction should request it.

## After adding

* The column is **empty on existing documents**. It is filled on documents uploaded or restarted after the change.
* For suppliers with **trained rules**, open one of their documents in table training and map the new column, or the column stays empty for that supplier. See [Defining tables and columns](../../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).
* For structured AI extraction, set the custom column's Use AI choice to Yes and check the preview. Merely creating a column does not request it. Check saved supplier mappings and instructions, reprocess a test document and verify the result.
* Add the column to the **export mapping** if the ERP should receive it, see [Export](../../../document-processing/export/).

## Messages

| Message | Meaning |
|---|---|
| *Column name already exists* | A column with this technical name is already in the table, possibly a hidden default column. Choose a different title, or unset *Hidden* on the existing column. |
| *Another column with this name already exists.* | The server found a column with this name when saving. Choose a different title. |
| *Column name already exists – Please activate it in Table Column settings* | A general message shown when creating the column fails. If the name is not taken, check the title and the type and try again; if it keeps failing, contact support. |
| *No table exists. Please create table before creating columns.* | The document type has no table yet: click **Create new table** first. |

For how the AI uses the columns, see [Structured Output for Tables](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
