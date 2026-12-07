# Configuring Field Properties

Open **Settings → Document Processing → Document Types** and select **Fields** on the card of the document type. The images show Invoice fields in the English interface; technical identifiers such as `invoice_id` remain unchanged. A change applies to this document type only.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-overview.png" alt="English field settings for required, read-only, hidden and force-validation properties."><figcaption><p>English field settings for required, read-only, hidden and force-validation properties.</p></figcaption></figure>

## Find a field and change its properties

1. In **Search by Name**, enter the field name or label. This filters the list; it does not change the field.
2. Find the field row. For example, **Invoice number** has the technical name `invoice_id`.
3. Adjust the controls in that row, then select **Save Settings**. The same save button is available above and below the table.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-filtered.png" alt="Field settings filtered by invoice_id, with OCR and Match Score visible."><figcaption><p>Field settings filtered by invoice_id, with OCR and Match Score visible.</p></figcaption></figure>

| Control | What to use it for |
| --- | --- |
| **Required** | Mark information that must be present for validation. Check the document's validation result after changing this setting. |
| **Read Only** | Show a field without allowing users to edit its value. |
| **Hidden** | Keep the field out of the normal document view. |
| **Force Validation** | Requires an explicit check of the field. It does not create a comparison rule or regular expression; configure custom validation rules separately. |
| **Use AI** | **Default** follows the setting of your organisation, **Yes** requests AI extraction for this field and **No** switches it off, so the field is not filled by the AI. The row displays whether extraction is requested. |
| **OCR** | Enter the field's OCR confidence threshold. This is a number, not an on/off switch or a language setting. |
| **Match Score** | Enter the field's matching threshold. This is a number, not an on/off switch. |

The **OCR** and **Match Score** sliders under **Recognition Settings** apply values across the field list. The checkboxes directly below the column titles apply **Required**, **Read Only**, **Hidden**, or **Force Validation** across the list. Review the affected rows before selecting **Save Settings**. **Restore Defaults** resets the field configuration; use it only when you intend to replace your changes.

## Combining properties

A field that is **Required** must contain a value even if it is **Hidden** or **Read Only**. Make sure such a field is filled by the extraction, a formula or a script, otherwise users cannot complete the document. Hidden and read-only fields are not checked for **Force Validation** or the OCR and Match Score thresholds.

## Other controls in this view

- **Create new group** and **Create field** add a group or a field. See [Adding and Editing Fields](adding-and-editing-fields.md).
- **Master Data Settings** opens the [master data configuration](master-data-settings.md).
- The leftmost checkboxes select fields. The adjacent menu offers **Reassign Field Group** for selected fields.
- The **FORMULA** plus button opens the formula editor for that field. The **info** icon shows field information. The delete icon is unavailable for standard fields.

For more on validation and matching, see [Setting Validation and Match Score](setting-validation-and-match-score.md).
