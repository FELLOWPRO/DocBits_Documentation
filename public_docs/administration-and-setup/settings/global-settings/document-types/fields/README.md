# Fields

The **Field Settings** page of a document type lists every field DocBits extracts or stores for that type. Here you decide which fields validation needs, and how much recognition confidence each one requires. Open the page from the card of the document type: **Settings → Document Processing → Document Types**, then **Fields** on the card.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207.png" alt="Field Settings page of the Invoice document type: OCR and Match Score sliders and the Restore defaults button at the top, then the Invoice details group with one row per field and the columns Required, Read Only, Hidden, Force Validation, Counts As Correction, Use AI, OCR, Match Score and Formula"><figcaption><p>The <strong>Field Settings</strong> page of the Invoice document type. The switches and thresholds in a row apply to that one field.</p></figcaption></figure>

## Overview

Each field can be adjusted to optimize the accuracy and efficiency of data capture and validation. A change on this page applies to the document type only; other document types keep their own field settings. For when and why to change field settings, see [Purpose and Use](purpose-and-use.md).

## What the page controls

* **Recognition settings**: the **OCR** and **MATCH SCORE** sliders at the top write their value into the **OCR** and **MATCH SCORE** cells of **all** field rows of the document type at once (the sliders show the highest value found in the rows). You can then change the value of single fields in their own row.
* **Restore defaults** (red button): resets **all** field settings of this document type, not only the sliders: Required, Read Only, Hidden, Force Validation, the thresholds, changed display names, Use AI and Counts as correction. Fields and groups you created yourself are kept. It takes effect immediately, without a confirmation and without **Save Settings**, so use it only when you intend to discard all changes of the document type.
* **Field groups**: the fields are grouped by area of the document, such as *Invoice details*, *Payment details* and *Purchase order*. **Create field** in a group header adds a field to that group. **Create new group** asks for a **Name** (no spaces) and a **Title** and creates the group immediately. A group you created can be deleted with the trash icon in its header; default groups are locked.
* **Search by Name**: filters the list while you type; it matches the display name, the technical name and the group title.
* **Save Settings**: writes the changes made in the field rows (switches, thresholds, display names). Creating a field or a group is saved immediately and does not need it; **Restore defaults** is applied immediately as well.
* **Master Data Settings**: opens the lookup master data of the document type.

## The columns of a field row

* **Fields**: an input field with the name users see (the display name), with the technical name of the field in small print. You can edit the display name directly in the row and save it with **Save Settings**. The technical name and the data type cannot be changed.
* **REQUIRED**: the document cannot finish validation while the field is empty.
* **Read Only**: the value is shown but cannot be edited during validation.
* **Hidden**: the field is not displayed in the interface. Switching it on also switches **Required** and **FORCE VALIDATION** off for the row and locks both checkboxes.
* **FORCE VALIDATION**: the value must pass the validation rules of the field before the document can be validated.
* **COUNTS AS CORRECTION**: when switched off, a change of this field's value is not counted as a manual correction in the touchless rate. Leave it on for normal fields.
* **Use AI**: whether the AI extraction fills the field. **Default** keeps the built-in behaviour of the field, **Yes** and **No** force the behaviour for this field. The end of each option (**requested** / **not requested**) says what the extraction currently does with the field.
* **OCR** and **MATCH SCORE**: thresholds for this one field. Rows always carry a value (50 unless changed); there is no "empty means use the slider" behaviour.
* The icons at the end of the row: the trash icon deletes a field you created (default fields are locked; you confirm **Are you sure?**), another icon opens **Update translation key** for the field label, and the info icon shows a tooltip.

The checkbox in the header of the **REQUIRED**, **Read Only**, **Hidden** and **FORCE VALIDATION** columns switches that column on or off for every field of the document type at once. If a few settings cannot be applied, a message asks you to review the rows.

## Editing a field

There is no edit dialog for an existing field. Change the display name in the **Fields** cell of the row, change the switches and thresholds in the same row, and click **Save Settings**. The name and the data type of an existing field cannot be changed; to get another name or type, create a new field.

To move fields to another group, tick them in the first column and choose **Reassign Field Group** from the menu in the table header, then pick the target group.

<figure><img src="../../../../../.gitbook/assets/fields-use-ai-dropdown-20261207.png" alt="Field Settings with the Use AI dropdown of the Invoice number row open, listing Default requested, Yes requested and No not requested"><figcaption><p>The <strong>Use AI</strong> dropdown of a field row offers <strong>Default</strong>, <strong>Yes</strong> and <strong>No</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-translation-key-20261207.png" alt="Update translation key dialog for the field invoice_id with Field Name, Title and Translation Key and the buttons Back and Update"><figcaption><p>The translate icon at the end of a row opens <strong>Update translation key</strong>.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-reassign-group-20261207.png" alt="Reassign Fields Group dialog with a Select Group dropdown and the buttons Back and Save"><figcaption><p><strong>Reassign Field Group</strong> moves the ticked fields to another group.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/field-create-group-20261207.png" alt="Document type details dialog for a new field group with Name, Title, Cancel and Save"><figcaption><p><strong>Create new group</strong> asks for a name without spaces and a title.</p></figcaption></figure>

## Document types with sub types

Opened for a sub type, the page shows a second tab named after the parent document type and ending in **Fields (ReadOnly)**, which lists the fields inherited from the parent document type for reference; they are changed on the parent document type.

{% hint style="info" %}
Adding a field, including a field that carries a charge, is described step by step on [New Fields with Charges](new-fields-with-charges.md). The dialog itself is covered on [Adding and Editing Fields](adding-and-editing-fields.md).
{% endhint %}

## Recommendations

* Mark only fields as **Required** that you really need downstream, for example for the export. Every required field blocks validation while it is empty.
* Use **Force Validation** for critical values only, such as amounts. Each forced field adds a manual check for every document.
* Keep the OCR and MATCH SCORE values at 50 until you see a pattern of unnecessary or missed warnings, then change the thresholds in the rows of the affected fields only. Moving a slider overwrites the value of every field row.
* Test every change with a few real documents of the document type before you rely on it. In a customer environment, make the change in a test organization first.
* If something does not behave as expected, see [Troubleshooting](troubleshooting-2.md).
