# Adding and Editing Fields

Add a field when a document type needs a value that DocBits does not extract by default, for example a customer-specific reference or a charge. A new field appears in the field list of the document type, where you set its properties.

## Add a field

1. Open **Settings → Document Processing → Document Types** and select **Fields** on the card of the document type.
2. In the group the field belongs to (for example *Invoice details*), click **Create field**. The **Document field details** dialog opens.
3. Fill in the dialog:

<figure><img src="../../../../../.gitbook/assets/field_basic_configuration_form-20261207.png" alt="Document field details dialog with Name, Title and Select field type" width="375"><figcaption><p>The Document field details dialog.</p></figcaption></figure>

| Entry | Meaning |
| --- | --- |
| **Name** | Technical name of the field. It must be unique, must not contain spaces and must not start with a number or special character. **It cannot be changed after the field is created.** |
| **Title** | The name users see in the interface. |
| **Select field type** | The data type, for example String, Number, Amount, Date, Boolean, Currency, Dropdown, LOV, Barcode, User dropdown or Group dropdown. **It cannot be changed after the field is created.** |
| **Select List of Values** | Only for the type **Dropdown**: the list that provides the choices. |
| **Barcode** and **Bar code pattern** | Only for the type **Barcode**: the barcode type and the pattern to read. |
| **Enable charges element** | Optional. Maps the field to a costing element so the amount is passed on as a charge. See [New Fields with Charges](new-fields-with-charges.md). |

4. Click **Save**, then **Save Settings** on the page. **Back** closes the dialog without creating the field.

## Set the properties of a field

The properties of a field, such as **Required**, **Read Only**, **Hidden**, **Force Validation**, **Use AI** and the **OCR** and **Match Score** thresholds, are not part of the dialog. You set them in the row of the field in the field list. See [Configuring Field Properties](configuring-field-properties-1.md) and [Setting Validation and Match Score](setting-validation-and-match-score.md).

## Edit a field

Click the name of a field in the list to open its **Document field details**. The name and the data type of an existing field cannot be changed. If a field has the wrong name or type, create a new field and stop using the old one. Changes to the row controls apply only after **Save Settings**. More about the field list, groups and search is in [Fields](README.md).
