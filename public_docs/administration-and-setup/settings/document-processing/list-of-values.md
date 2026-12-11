# List Of Values

## Overview

A list of values supplies predefined choices for a field, such as invoice types or currencies. Each entry has a stored **Value** and can have **Synonyms** and translated **Labels**. Use lists when configuring dropdowns in [Fields](../global-settings/document-types/fields/) and field validation.

Lists and entries can be scoped to a sub-organization. Translations control the label displayed for a language; the underlying value stays the same.

Change a list when your master data changes, for example when a new invoice type is introduced. Fields and validation rules that refer to a list read its entries, so check where a list is used before you rename or delete its entries.

## How to access

Open **Settings → Document Processing** (sidebar group **Document Processing**), expand **Lookup Master Data** and select **List of Values**.

Use **Search lists** in the left panel to find a list, then select its name. Its entries appear on the right. A number beside the list name shows its loaded entry count. The folder-with-star icon identifies a system-defined list.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1.png" alt="Initial List of Values view with Search lists and New, before a list is selected; configured list names are hidden"><figcaption><p>Find and select a list in the left panel to open its entries. Configured list names are hidden in this overview.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/list-of-values-toolbar-20261207.png" alt="Invoice Type selected in the left panel; the toolbar shows Sort by Value with A-Z and Z-A, Import CSV and Add Row above the table with Value, Sub-Organization, Synonyms, Language and Label"><figcaption><p>Selecting a list opens its entry table. The toolbar offers sorting, <strong>Import CSV</strong> and <strong>Add Row</strong>.</p></figcaption></figure>

### The entry table

The toolbar above the table offers **Sort by: Value** with **A-Z** and **Z-A**, **Import CSV** and **Add Row**. The table has the columns **Value**, **Sub-Organization**, **Synonyms**, **Language** and **Label**, plus an **Actions** menu per row.

- Select the **Value**, **Sub-Organization** or **Synonyms** header to sort by that column.
- Drag a column header to change the column order. The order is remembered in your browser only, so it does not change for other users.
- Use the checkbox in a row, or the header checkbox to select all rows. With rows selected, a copy control for **Duplicate** appears above the table.

## How to Add or Delete a List

### Create a New List of Values

1. Select **New** above the list names in the left panel.
2. Enter a **Name**. The name may only contain letters and underscores and must be unique; an existing name is rejected with "Already exists".
3. Optionally select **Sub-Organizations** to scope the list. Leave it empty if the list should be available to the whole organization.
4. Select **Save** to create it. Close the dialog with **X** to leave without creating a list.

<figure><img src="../../../.gitbook/assets/dbdc-200-new-list-en-20261030.png" alt="Blank Create New List dialog with Name, Sub-Organizations, the close control and Save"><figcaption><p>New opens this dialog. Name identifies the list; Sub-Organizations limits its scope. Save creates the list.</p></figcaption></figure>

### How to Delete a List

For a list created by your organization, open the three-dot menu beside its name and select **Delete**. A confirmation dialog asks whether to remove it. Confirm only the intended list. System-defined lists have no delete menu.

## How to Add, Edit, or Remove Values from an Existing List

### Manually Add Values

1. Select the list in the left panel.
2. Select **Add Row** above its table. The **Create values** form opens below the table.
3. Enter the stored **Value** and, if needed, its **Sub-Organization**.
4. Optionally add **Synonyms**. Press **Enter** after each one so it becomes a chip.
5. Under **Translations**, select a **Language** and enter a nonempty **Label**. A new entry needs at least one completed translation.
6. Select **Save** to store the entry, or **Cancel** to close the form without saving it.

<figure><img src="../../../.gitbook/assets/dbdc-200-add-row-en-20261030.png" alt="Blank Create values form opened by Add Row, showing Value, Sub-Organization, Synonyms, Language, Label, Add Translation, Cancel and Save"><figcaption><p>Add Row opens the entry form below the table. Enter the value and at least one language label before saving; Cancel leaves the form without storing an entry.</p></figcaption></figure>

### Edit Existing Values

Select a row to open its **Edit Value** form below the table, or use **Edit** in the row's **Actions** menu. Update the editable fields and select **Save Changes**. **Cancel** or the close **X** in the form header discards the unsaved edit. Selecting the same row again closes the form. Protected fields remain read-only; the stored Value can also be locked once translations exist.

The row menu also offers **Duplicate**. To duplicate several entries, select their checkboxes and use the copy control above the table. Duplication creates additional entries.

### Delete Values

For an entry created by your organization, the row's **Actions** menu includes **Delete**. **Delete** removes the entry immediately. There is no confirmation dialog and no undo, so choose it only for an entry you intend to remove. (Deleting a whole list, in contrast, asks for confirmation.) System-defined entries do not offer this action.

## Import Values from CSV

Use **Import CSV** to add or update many entries in the selected list at once, instead of entering them one by one with **Add Row**. Use it for the initial load of a large master data list or for regular bulk updates from another system.

1. Select the list in the left panel and select **Import CSV** in the toolbar. The dialog **Import values from CSV** opens for that list.

<figure><img src="../../../.gitbook/assets/list-of-values-import-csv-20261207.png" alt="Import values from CSV dialog with the sample CSV links, File, Delimiter, Sub-Organization and Language of the label column, Close and Import CSV"><figcaption><p>The <strong>Import values from CSV</strong> dialog for the selected list. No file has been chosen, so <strong>Import CSV</strong> is still disabled.</p></figcaption></figure>
2. If you need a template, download **Sample CSV: one language** or **Sample CSV: multiple languages** in the dialog.
3. Choose the **File** (a `.csv` file).
4. Set the **Delimiter**. The default is `;`; `,` is also available. Choose the one your file actually uses, otherwise the header is not recognized.
5. Optionally select a **Sub-Organization** (shown only if your organization has sub-organizations) to assign the imported entries to it.
6. For an old single-language file with a `label` column, set **Language of the label column**. The default is English; it is not needed for files with one column per language.
7. Select **Import CSV**. The button stays disabled until a file is chosen. **Close** leaves the dialog without importing.

**File format**

- The first line names the columns. Names are not case-sensitive and the order does not matter.
- `value` is required. Add at least one language column using the language codes `en-us`, `de`, `fr`, `es-es`, `it`, `nl` or `zh`. A `synonyms` column is optional.
- `sub_organization` is optional: the sub-organization the entry belongs to, given as its **name** (not case-sensitive) or as its **UUID**, as shown under **Settings → Organization & Access → Sub-Organizations**. An empty cell, or a file without the column, uses the sub-organization selected in the import dialog; without a selection the entry belongs to the whole organization. A value that matches no sub-organization of your organization, or a name that two of them share, rejects the whole file.
- Only filled cells are written. An empty cell, or a language column that is missing from the file, leaves the existing label in that language unchanged, so a one-language file never removes labels in other languages.
- Entries that already exist in the list are updated instead of duplicated; the same value must not appear twice in one file.
- A value can have at most 100 characters and a label at most 255 characters.

After the import the dialog reports how many values and labels were created and updated. If the file is rejected, the dialog lists the affected rows with the reason, for example a missing `value` column, an unsupported language column or a duplicate value, and nothing from the file is stored. Fix the rows and import again.

## Add Translations to Your Values

In the entry form, choose **Language** and enter its **Label**. The available languages are English, German, French, Spanish, Italian, Dutch and Chinese. Select **Add Translation** for another language and label. Complete or remove additional empty translation rows before saving. When a removable translation row is present, its trash control removes that translation from the form; save the form to store the change.

## System-Defined Lists and Rows

System lists are marked with a folder-with-star icon and cannot be deleted. They can contain additional entries created by your organization.

System-defined entries and inherited translations have protected fields. Use the editable controls for your organization's own entries and translations. The absence of a Delete action identifies a protected entry; a system list can contain both protected and organization-created entries.

## Video tutorial: Master data and lists of values

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/en.mp4" %}
Master data sources, lists of values and master data settings in DocBits
{% endembed %}

The video shows the master data sources, the lists of values and the master data settings of a document type.
