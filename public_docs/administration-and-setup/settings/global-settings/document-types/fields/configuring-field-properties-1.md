# Configuring Field Properties

Open **Settings → Document Processing → Document Types** and select **Fields** on the card of the document type. The images show Invoice fields in the English interface; technical identifiers such as `invoice_id` remain unchanged. A change applies to this document type only.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207.png" alt="Field Settings of the Invoice document type with the columns Required, Read Only, Hidden, Force Validation, Counts As Correction, Use AI, OCR and Match Score"><figcaption><p>The field settings: Required, Read Only, Hidden, Force Validation and the other controls are columns of the field row.</p></figcaption></figure>

## Find a field and change its properties

1. In **Search by Name**, enter the field name or label. This filters the list; it does not change the field.
2. Find the field row. For example, **Invoice number** has the technical name `invoice_id`.
3. Adjust the controls in that row, then select **Save Settings**. The same save button is available above and below the table.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207.png" alt="Field Settings filtered by invoice_id: only the Invoice number row is left, with Use AI, OCR and Match Score visible"><figcaption><p>Field settings filtered by invoice_id, with OCR and Match Score visible.</p></figcaption></figure>

| Control | What to use it for |
| --- | --- |
| **Required** | Mark information that must be present for validation. Check the document's validation result after changing this setting. |
| **Read Only** | Show a field without allowing users to edit its value. It does not lock the other checkboxes of the row. |
| **Hidden** | Keep the field out of the normal document view. Switching it on also switches **Required** and **Force Validation** off and locks both checkboxes. |
| **Force Validation** | Requires an explicit check of the field. It does not create a comparison rule or regular expression; configure custom validation rules separately. |
| **Counts as correction** | When switched off, a change of this field's value is not counted as a manual correction in the touchless rate. |
| **Use AI** | **Default** keeps the built-in behaviour of the field, **Yes** requests AI extraction for this field and **No** switches it off, so the field is not filled by the AI. The row displays whether extraction is requested. |
| **OCR** | Enter the field's OCR confidence threshold. This is a number, not an on/off switch or a language setting. A new row starts at 50. |
| **Match Score** | Enter the field's matching threshold. This is a number, not an on/off switch. A new row starts at 50. |

The **OCR** and **Match Score** sliders under **Recognition Settings** write their value into every row of the field list, replacing any per-field value. The checkboxes directly below the column titles apply **Required**, **Read Only**, **Hidden**, or **Force Validation** across the list. Review the affected rows before selecting **Save Settings**.

{% hint style="warning" %}
**Restore Defaults** resets all field settings of the document type (Required, Read Only, Hidden, Force Validation, thresholds, display names, Use AI and Counts as correction) immediately, without a confirmation and without **Save Settings**. Fields and groups you created are kept. Use it only when you intend to replace all your changes.
{% endhint %}

## Combining properties

**Hidden** and **Required** exclude each other: switching **Hidden** on switches **Required** and **Force Validation** off for the row. **Read Only** can be combined with **Required**; make sure such a field is filled by the extraction or a script, otherwise users cannot complete the document.

## Other controls in this view

- **Create new group** and **Create field** add a group or a field. See [Adding and Editing Fields](adding-and-editing-fields.md).
- **Master Data Settings** opens the [master data configuration](master-data-settings.md).
- The leftmost checkboxes select fields. The adjacent menu offers **Reassign Field Group** for selected fields.
- The **info** icon shows field information. The trash icon deletes a field you created after a confirmation and is locked for standard fields. The translation icon opens **Update translation key** for the field label.
- For a sub type, the page has a second tab named after the parent document type and ending in **Fields (ReadOnly)**, which shows the fields of the parent document type.

For more on validation and matching, see [Setting Validation and Match Score](setting-validation-and-match-score.md).
